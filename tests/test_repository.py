"""Verificações offline do repositório; não avaliam decisões do agente nem o comportamento do MCP."""

import json
import re
import tempfile
import tomllib
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "outsystems-architecture", "outsystems-core", "outsystems-developer", "outsystems-enduser",
    "outsystems-foundation", "outsystems-frontend", "outsystems-security", "outsystems-sql-dba",
    "outsystems-troubleshooting",
}


def read_metadata(text):
    """Lê o YAML, rejeitando chaves duplicadas e metadados de descoberta inválidos."""
    match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', text, re.S)
    if not match:
        raise ValueError('Missing or unclosed frontmatter')

    class UniqueLoader(yaml.SafeLoader):
        pass

    def unique_mapping(loader, node):
        result = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node)
            if not isinstance(key, str) or key in result:
                raise ValueError('Non-string or duplicate YAML key')
            result[key] = loader.construct_object(value_node)
        return result

    UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
                                 unique_mapping)
    try:
        data = yaml.load(match.group(1), Loader=UniqueLoader)
    except yaml.YAMLError as error:
        raise ValueError(str(error)) from error
    if not isinstance(data, dict):
        raise ValueError('Frontmatter must be a mapping')
    for field in ('name', 'description'):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f'{field} must be a nonempty string')
    if len(data['name']) > 64 or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', data['name']):
        raise ValueError('Invalid skill name')
    if len(data['description']) > 1024:
        raise ValueError('Description exceeds 1024 characters')
    return data


def prose(text):
    """Ignora blocos de código; suporta as formas de Markdown usadas aqui."""
    return re.sub(r'^(`{3,}|~{3,})[^\n]*\n.*?^\1\s*$', '', text, flags=re.M | re.S)


def anchors(text):
    counts, result = {}, set()
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', prose(text), re.M):
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        count = counts.get(slug, 0)
        result.add(f'{slug}-{count}' if count else slug)
        counts[slug] = count + 1
    return result


def link_errors(root, source):
    """Verifica destinos de links localmente; nunca acessa URLs externas."""
    text = re.sub(r'(`+).*?\1', '', prose(source.read_text(encoding='utf-8')))
    destinations = re.findall(r'\]\(<?([^\s)>]+)>?(?:\s+"[^"]*")?\)', text)
    destinations += re.findall(r'^\s*\[[^\]]+\]:\s*<?([^\s>]+)>?', text, re.M)
    errors = []
    for destination in destinations:
        parts = urlsplit(destination)
        if parts.scheme or parts.netloc:
            continue
        target = (source.parent / unquote(parts.path)).resolve() if parts.path else source.resolve()
        label = f'{source.relative_to(root)}: {destination}'
        if not target.is_relative_to(root.resolve()):
            errors.append(f'{label}: outside package')
        elif not target.exists():
            errors.append(f'{label}: missing target')
        elif parts.fragment and target.suffix == '.md' and unquote(parts.fragment) not in anchors(target.read_text(encoding='utf-8')):
            errors.append(f'{label}: missing anchor')
    return errors


class ValidatorTests(unittest.TestCase):
    def test_reads_real_yaml_strings(self):
        data = read_metadata('---\nname: demo\ndescription: >-\n  Review flows\n  with evidence.\n---\n# Demo\n')
        self.assertEqual(data, {"name": "demo", "description": "Review flows with evidence."})

    def test_rejects_invalid_metadata(self):
        invalid = [
            '# No frontmatter\n',
            '---\nname: demo\n',
            '---\n[unterminated\n---\n',
            '---\n- list\n---\n',
            '---\nname: demo\n---\n',
            '---\nname: demo\nname: another\ndescription: test\n---\n',
            '---\nname: Demo_Name\ndescription: test\n---\n',
            '---\nname: demo\ndescription: true\n---\n',
            '---\nname: demo\ndescription: ""\n---\n',
        ]
        for text in invalid:
            with self.subTest(text=text), self.assertRaises(ValueError):
                read_metadata(text)

    def test_accepts_relative_links_and_ignores_code_and_external_links(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'target.md').write_text('# Target\n\n## Usage\n', encoding='utf-8')
            source = root / 'README.md'
            source.write_text('[ok](target.md#usage) [web](https://example.invalid/)\n'
                              '```text\n[placeholder](missing.md)\n```\n'
                              '`[sample](not-a-link.md)`\n', encoding='utf-8')
            self.assertEqual(link_errors(root, source), [])

    def test_reports_missing_file_and_anchor(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'target.md').write_text('# Target\n', encoding='utf-8')
            source = root / 'README.md'
            source.write_text('[file](missing.md)\n[anchor](target.md#absent)\n', encoding='utf-8')
            errors = link_errors(root, source)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any('missing.md' in error for error in errors))
            self.assertTrue(any('absent' in error for error in errors))

    def test_reports_escape_from_package(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'SKILL.md'
            source.write_text('[outside](../README.md)\n', encoding='utf-8')
            self.assertTrue(link_errors(root, source))

    def test_checks_reference_links_and_encoded_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'my guide.md').write_text('# Guide\n', encoding='utf-8')
            source = root / 'README.md'
            source.write_text('[guide][g]\n\n[g]: my%20guide.md#guide\n', encoding='utf-8')
            self.assertEqual(link_errors(root, source), [])
            source.write_text('[guide][g]\n\n[g]: missing.md\n', encoding='utf-8')
            self.assertTrue(link_errors(root, source))


class RepositoryTests(unittest.TestCase):
    def test_named_skills_are_discoverable(self):
        directories = {p.name for p in (ROOT / 'skills').iterdir() if p.is_dir()}
        self.assertEqual(directories, SKILLS)
        for name in sorted(SKILLS):
            with self.subTest(skill=name):
                path = ROOT / 'skills' / name / 'SKILL.md'
                metadata = read_metadata(path.read_text(encoding='utf-8'))
                self.assertEqual(metadata.get('name'), name)

    def test_relative_documentation_links_resolve(self):
        errors = []
        for path in self.markdown_files():
            errors.extend(link_errors(ROOT, path))
        self.assertEqual(errors, [])

    def test_skill_links_stay_inside_skills_folder(self):
        """As skills são instaladas juntas: um link pode ir de uma skill a outra, nunca para fora de skills/."""
        root = ROOT / 'skills'
        errors = []
        for path in root.rglob('*.md'):
            errors.extend(link_errors(root, path))
        self.assertEqual(errors, [])

    def test_mcp_configs_point_to_servicestudio(self):
        """Cada arquivo pronto usa o servidor servicestudio e a chave de URL do seu agente."""
        default_url = 'http://127.0.0.1:41820/mcp'
        json_configs = {
            # arquivo: (chave dos servidores, chave da URL)
            '.mcp.json': ('mcpServers', 'url'),
            '.vscode/mcp.json': ('servers', 'url'),
            '.cursor/mcp.json': ('mcpServers', 'url'),
            '.kiro/settings/mcp.json': ('mcpServers', 'url'),
            'mcp/copilot-cli.mcp-config.json': ('mcpServers', 'url'),
            'mcp/antigravity.mcp_config.json': ('mcpServers', 'serverUrl'),
        }
        for name, (servers_key, url_key) in json_configs.items():
            with self.subTest(config=name):
                data = json.loads((ROOT / name).read_text(encoding='utf-8'))
                servers = data[servers_key]
                self.assertEqual(set(servers), {'servicestudio'})
                self.assertEqual(servers['servicestudio'].get(url_key), default_url)
                if url_key == 'serverUrl':
                    self.assertNotIn('url', servers['servicestudio'])
        with self.subTest(config='mcp/codex.config.toml'):
            data = tomllib.loads((ROOT / 'mcp/codex.config.toml').read_text(encoding='utf-8'))
            self.assertEqual(set(data['mcp_servers']), {'servicestudio'})
            self.assertEqual(data['mcp_servers']['servicestudio']['url'], default_url)

    def test_mcp_reading_rules_from_official(self):
        """Regras de conexão e leitura, num lugar só: token, formato, versões, tempo esgotado e skill oficial."""
        flat = self.flat('skills/outsystems-developer/references/mcp-leitura.md')
        for phrase in [
            'createSessionToken', '**uma única vez**', 'Reaproveite o mesmo token', 'omlRefreshReferences',
            'getRoleExceptions', '"input"', 'MCP error -32001', 'Request timed out', '11.55.91',
            'Nunca chame nem procure uma ferramenta que o servidor não anuncia', 'isReference: true',
            'uma leitura MCP por vez', '-32602', 'LastModifiedBy', 'lastChangedBy', 'getReferrers',
            'nunca que nada usa o elemento', 'Nunca use PowerShell', 'Se a skill oficial não estiver instalada',
            'https://github.com/OutSystems/outsystems11-mcp', 'nunca use outro endereço nem invente um',
            'do projeto e fora do repositório', 'mostre o erro real', 'pergunte tudo no início',
        ]:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)

    def test_port_and_environment_rules(self):
        """A porta muda com outro Service Studio aberto: o ambiente vem do MCP, nunca do número da porta."""
        flat = self.flat('skills/outsystems-developer/references/mcp-leitura.md')
        for phrase in [
            '## Porta e ambiente', 'a porta não identifica o ambiente', 'ENVIRONMENT_REQUIRED',
            'Nunca escolha por ele', 'Nunca adivinhe nem teste portas', 'http://127.0.0.1:<PORTA>/mcp',
            'Não crie outro servidor', 'Failed to reconnect to servicestudio', 'peça um token novo, uma única vez',
        ]:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        edicao = self.flat('skills/outsystems-developer/references/mcp-edicao.md')
        for phrase in ['**Confirme o ambiente.**', '**Produção nunca.**', '`prd`, `prod`, `producao`',
                       'Spec antes de editar, quando o desenvolvedor pedir', 'depois do "ok" dele',
                       'pergunte sempre ao desenvolvedor', '### Porte da mudança e revisão']:
            with self.subTest(arquivo='mcp-edicao.md', phrase=phrase):
                self.assertIn(phrase, edicao)
        self.assertIn('### Porta e ambiente', self.flat('docs/service-studio-mcp.md'))

    def test_mcp_editing_rules(self):
        """Edição: sessão, C# do contrato 6, Site Property pergunta ao dev, escrita pela metade, publicar só com pedido."""
        flat = self.flat('skills/outsystems-developer/references/mcp-edicao.md')
        for phrase in [
            'startOmlEditSession', 'contrato 6', 'restrictionErrors', '`foreach` como único laço',
            'contrato 3', 'Is secret', 'Service Center',
            'Não crie, altere, apague nem marque `Site Property` por conta própria',
            'pergunte ao desenvolvedor como ele quer resolver e explique o porquê',
            'An OML edit session is already started', 'Nunca descarte', 'layout-de-fluxo.md', 'PROBE:GATE=OK',
            'padroes-code-quality.md', 'Publique só com autorização explícita',
        ]:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)

    def test_every_specialist_points_to_shared_rules(self):
        """Cada especialista lê as regras comuns da outsystems-developer em vez de copiá-las."""
        refs = '../outsystems-developer/references/'
        for name in sorted(SKILLS - {'outsystems-developer'}):
            text = (ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8')
            for target in ('contexto-e-entrega.md', 'mcp-leitura.md', 'mcp-edicao.md'):
                with self.subTest(skill=name, target=target):
                    self.assertIn(refs + target, text)
            with self.subTest(skill=name, rule='sem cópia do MCP'):
                self.assertNotIn('createSessionToken', text)
            with self.subTest(skill=name, rule='saída para a developer'):
                self.assertIn('passe para a `outsystems-developer`', text)

    def test_developer_is_lean_and_routes_to_references(self):
        skill = self.flat('skills/outsystems-developer/SKILL.md')
        for target in ('contexto-e-entrega.md', 'mcp-leitura.md', 'mcp-edicao.md', 'layout-de-fluxo.md',
                       'padroes-code-quality.md', 'prints-e-delegacao.md', 'bdd.md',
                       'varios-modulos.md'):
            with self.subTest(target=target):
                self.assertIn('references/' + target, skill)
        for name in sorted(SKILLS - {'outsystems-developer'}):
            with self.subTest(especialista=name):
                self.assertIn(f'`{name}` |', skill)
        self.assertNotIn('createSessionToken', skill)

    def test_flow_layout_and_comment_rules(self):
        """Layout de fluxo: passada por último, handler antes da cadeia, conferência, comentários e reorganização."""
        flat = self.flat('skills/outsystems-developer/references/layout-de-fluxo.md')
        for phrase in [
            'em cima do Start', 'última escrita antes do merge', 'Primeiro posicione o handler',
            'Reorganizar um fluxo bagunçado', 'só muda posições', 'Comentários nas actions',
            'Nenhuma linha passa de 50 caracteres', 'mais de 20 | 10', 'à esquerda da coluna principal',
            'explicando os ramos no próprio comentário da decisão', 'LAYOUT-CHECK failed',
            'as ligações mudaram', 'PROBE:GATE=', ';sobreposicoes=', 'GATE=BLOQUEADO', 'var modo = "criado"',
            'nenhuma escrita depois dele', 'handlerNaFaixaPrincipal', 'screen.ScreenActions',
            'IExceptionHandlerNode', 'cruzamentos=', 'comentariosMinimo', 'string Quebrar',
            'CreateConnector(alvo)', 'Sem nome de agente, "via MCP"',
        ]:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        self.assertIn('Fluxo bagunçado: pedir para reorganizar', self.flat('docs/usage.md'))

    def test_fixed_value_site_property_and_max_records_ask_the_developer(self):
        """Decisões do dono: Max. Records e Site Property são perguntas ao desenvolvedor, com o porquê."""
        cq = self.flat('skills/outsystems-developer/references/padroes-code-quality.md')
        for phrase in ['Regra do valor fixo (número mágico)', 'exceto `0` e `1`',
                       'pergunte ao desenvolvedor como limitar a consulta',
                       'não crie nem altere a propriedade: pergunte ao desenvolvedor como ele quer resolver',
                       'mesmo fora do escopo da tarefa', 'elemento Public só com confirmação do desenvolvedor']:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, cq)
        self.assertNotIn('Marcar `Is Secret = Yes` em toda', cq)
        sql = self.flat('skills/outsystems-sql-dba/SKILL.md')
        self.assertIn('pergunte ao desenvolvedor como limitar a consulta', sql)
        self.assertIn('regra-do-valor-fixo-número-mágico', sql)

    def test_frontend_keeps_scope_theme_and_style_guide_rules(self):
        """Front-end: só Reactive, tema descoberto antes de estilizar, Style Guide perguntado sem citar empresas."""
        root = ROOT / 'skills/outsystems-frontend'
        skill = re.sub(r'\s+', ' ', (root / 'SKILL.md').read_text(encoding='utf-8'))
        for phrase in ['Só `Reactive` e `ReactiveLibrary` estão no escopo', 'Classic ou novo tema (3.0)',
                       'não cite nomes de empresas, clientes ou marcas', 'mesmo fluxo da `outsystems-developer`',
                       'CSS novo vai no Style Sheet do tema do módulo']:
            with self.subTest(arquivo='SKILL.md', phrase=phrase):
                self.assertIn(phrase, skill)
        theme = re.sub(r'\s+', ' ', (root / 'references/tema-classic-e-novo.md').read_text(encoding='utf-8'))
        for phrase in ["getPropertyValue('--shadow-m')", 'Vocabulário que funciona nos dois temas',
                       '`--token-*` sempre com valor reserva', '`--color-neutral-0` não é branco']:
            with self.subTest(arquivo='tema-classic-e-novo.md', phrase=phrase):
                self.assertIn(phrase, theme)
        css = re.sub(r'\s+', ' ', (root / 'references/css-tema-e-acessibilidade.md').read_text(encoding='utf-8'))
        for phrase in ['`main-content`, `sidebar`', '.app-tema-inicio { }', '`.layout.blank`', 'WCAG AA']:
            with self.subTest(arquivo='css-tema-e-acessibilidade.md', phrase=phrase):
                self.assertIn(phrase, css)

    def test_architecture_warns_about_moving_modules_with_data(self):
        skill = (ROOT / 'skills/outsystems-architecture/SKILL.md').read_text(encoding='utf-8')
        ref = (ROOT / 'skills/outsystems-architecture/references/mover-modulo-com-dados.md').read_text(encoding='utf-8')
        core = (ROOT / 'skills/outsystems-core/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('references/mover-modulo-com-dados.md', skill)
        for text in ('Move to', 'Clone', 'recortar e colar', 'rollback', 'Comunidade', 'Parceiro'):
            self.assertIn(text, ref)
        self.assertIn('tabelas novas e vazias', core)
        layers = (ROOT / 'skills/outsystems-architecture/references/camadas-e-odc.md').read_text(encoding='utf-8')
        self.assertIn('Regras de camada (C1–C9)', layers)
        self.assertNotRegex(layers, r'\| A[1-9] \|')

    def test_agents_md_routes_every_skill_and_stays_short(self):
        """O AGENTS.md é o único arquivo sempre ativo: escolhe a skill e aponta para as regras, sem copiá-las."""
        text = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        for name in sorted(SKILLS):
            with self.subTest(skill=name):
                self.assertIn(f'`{name}`', text)
        flat = re.sub(r'\s+', ' ', text)
        for phrase in ['somente pelas ferramentas MCP', 'mcp-leitura.md', 'mcp-edicao.md',
                       'skills/<nome>/SKILL.md', 'CONTRIBUTING.md', 'Nunca publique']:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        self.assertLess(len(text.splitlines()), 60)
        self.assertEqual((ROOT / 'CLAUDE.md').read_text(encoding='utf-8').strip(), '@AGENTS.md')
        self.assertIn('AGENTS.md', (ROOT / '.github/copilot-instructions.md').read_text(encoding='utf-8'))

    def test_install_doc_covers_agents(self):
        flat = self.flat('docs/agents.md')
        for phrase in ['Instalar em outro projeto', 'servicestudio-mcp-oml', 'serverUrl', '@AGENTS.md',
                       'DeepSeek Harness (dsh)', '- insert:', 'mcp__servicestudio__createSessionToken',
                       'git pull --ff-only']:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)
        readme = self.flat('README.md')
        self.assertIn('Instalar em outro projeto', readme)
        self.assertIn('http://127.0.0.1:41820/mcp', readme)

    def test_no_long_paragraph_is_repeated(self):
        """Cada regra num lugar só: nenhum parágrafo longo aparece em dois arquivos ou duas vezes no mesmo."""
        seen = {}
        repeated = []
        for path in self.markdown_files():
            for paragraph in re.split(r'\n\s*\n', path.read_text(encoding='utf-8')):
                flat = re.sub(r'\s+', ' ', paragraph).strip()
                # A tabela "Antes de começar" das especialistas é só ponteiro e pode se repetir.
                if len(flat) < 160 or '../outsystems-developer/references/' in flat:
                    continue
                if flat in seen:
                    repeated.append(f'{path.relative_to(ROOT)} = {seen[flat]}: {flat[:70]}')
                else:
                    seen[flat] = path.relative_to(ROOT)
        self.assertEqual(repeated, [])

    def test_claude_settings_enable_servicestudio(self):
        data = json.loads((ROOT / '.claude/settings.json').read_text(encoding='utf-8'))
        self.assertIn('servicestudio', data.get('enabledMcpjsonServers', []))

    @staticmethod
    def flat(relative):
        return re.sub(r'\s+', ' ', (ROOT / relative).read_text(encoding='utf-8'))

    @staticmethod
    def markdown_files():
        return [*ROOT.glob('*.md'), *(ROOT / '.github').rglob('*.md'), *(ROOT / 'docs').rglob('*.md'),
                *(ROOT / 'examples').rglob('*.md'), *(ROOT / 'skills').rglob('*.md')]


if __name__ == '__main__':
    unittest.main()
