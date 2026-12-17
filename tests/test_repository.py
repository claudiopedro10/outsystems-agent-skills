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

    def test_each_skill_can_be_copied_independently(self):
        errors = []
        for name in sorted(SKILLS):
            root = ROOT / 'skills' / name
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

    def test_skills_keep_session_rules_from_official(self):
        """Regras do oficial que evitam token repetido, chamada sem token e loop no tempo esgotado."""
        required = [
            'createSessionToken',
            '**uma única vez**',
            'Reaproveite o mesmo token',
            'omlRefreshReferences',
            'getRoleExceptions',
            '"input"',
            'MCP error -32001',
            'Request timed out',
            'An OML edit session is already started',
            'Nunca descarte',
        ]
        for name in sorted(SKILLS):
            text = (ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8')
            flat = re.sub(r'\s+', ' ', text)
            for phrase in required:
                with self.subTest(skill=name, phrase=phrase):
                    self.assertIn(phrase, flat)

    def test_skills_keep_audit_and_secret_rules_from_official(self):
        """Regras do contrato 3: quem alterou via runQuery e propriedades de site secretas."""
        required = ['LastModifiedBy', 'lastChangedBy', 'Is secret', 'Service Center', 'contrato 3']
        for name in sorted(SKILLS):
            flat = re.sub(r'\s+', ' ', (ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8'))
            for phrase in required:
                with self.subTest(skill=name, phrase=phrase):
                    self.assertIn(phrase, flat)

    def test_skills_keep_csharp_subset_rule_from_official(self):
        """Contrato 6: o applyModelApiCode rejeita C# fora do subconjunto."""
        for name in sorted(SKILLS):
            flat = re.sub(r'\s+', ' ', (ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8'))
            for phrase in ['contrato 6', 'restrictionErrors', '`foreach` como único laço']:
                with self.subTest(skill=name, phrase=phrase):
                    self.assertIn(phrase, flat)

    def test_skills_install_official_skill_from_the_right_place(self):
        """Skill oficial ausente: instalar só do repositório oficial, nunca de endereço inventado."""
        required = ['Se a skill oficial não estiver instalada', 'https://github.com/OutSystems/outsystems11-mcp',
                    'nunca use outro endereço nem invente um', 'do projeto e fora do repositório', 'mostre o erro real']
        for name in sorted(SKILLS):
            flat = re.sub(r'\s+', ' ', (ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8'))
            for phrase in required:
                with self.subTest(skill=name, phrase=phrase):
                    self.assertIn(phrase, flat)
        agents = re.sub(r'\s+', ' ', (ROOT / 'docs/agents.md').read_text(encoding='utf-8'))
        for phrase in ['9. Skill oficial ausente', 'DeepSeek Harness (dsh)', '- insert:', 'mcp__servicestudio__createSessionToken']:
            with self.subTest(arquivo='agents.md', phrase=phrase):
                self.assertIn(phrase, agents)

    def test_developer_keeps_flow_layout_rules(self):
        """Layout de fluxo: passada por último, handler posicionado antes da cadeia, conferência e reorganização."""
        skill = re.sub(r'\s+', ' ', (ROOT / 'skills/outsystems-developer/SKILL.md').read_text(encoding='utf-8'))
        for phrase in [
            'Layout dos fluxos (obrigatório antes do merge)',
            'references/layout-de-fluxo.md',
            'em cima do Start',
            'última escrita antes do merge',
            'Primeiro posicione o handler',
            'Reorganizar um fluxo bagunçado',
            'só muda posições',
            'Comentários nas actions',
            'Nenhuma linha passa de 50 caracteres',
            'mais de 20 | 10',
            'à esquerda da coluna principal',
            'explicando os ramos no próprio comentário da decisão',
        ]:
            with self.subTest(arquivo='SKILL.md', phrase=phrase):
                self.assertIn(phrase, skill)
        reference = (ROOT / 'skills/outsystems-developer/references/layout-de-fluxo.md').read_text(encoding='utf-8')
        for phrase in ['LAYOUT-CHECK failed', 'as ligações mudaram', 'PROBE:sobreposicoes=',
                       'handlerNaFaixaPrincipal', 'screen.ScreenActions', 'IExceptionHandlerNode',
                       'cruzamentos=', 'comentariosMinimo', 'string Quebrar', 'CreateConnector(alvo)']:
            with self.subTest(arquivo='layout-de-fluxo.md', phrase=phrase):
                self.assertIn(phrase, reference)
        usage = (ROOT / 'docs/usage.md').read_text(encoding='utf-8')
        self.assertIn('Fluxo bagunçado: pedir para reorganizar', usage)

    def test_frontend_keeps_scope_theme_and_style_guide_rules(self):
        """Front-end: só Reactive, tema descoberto antes de estilizar, Style Guide perguntado sem citar empresas."""
        root = ROOT / 'skills/outsystems-frontend'
        skill = re.sub(r'\s+', ' ', (root / 'SKILL.md').read_text(encoding='utf-8'))
        for phrase in ['Só `Reactive` e `ReactiveLibrary` estão no escopo', 'Classic ou novo tema (3.0)',
                       'não cite nomes de empresas, clientes ou marcas', 'mesmo fluxo da `outsystems-developer`',
                       'CSS novo vai no Style Sheet do tema do módulo', 'Não use terminal, `curl` nem scripts']:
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
        developer = (ROOT / 'skills/outsystems-developer/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('`outsystems-frontend` |', developer)

    def test_architecture_warns_about_moving_modules_with_data(self):
        skill = (ROOT / 'skills/outsystems-architecture/SKILL.md').read_text(encoding='utf-8')
        ref = (ROOT / 'skills/outsystems-architecture/references/mover-modulo-com-dados.md').read_text(encoding='utf-8')
        core = (ROOT / 'skills/outsystems-core/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('references/mover-modulo-com-dados.md', skill)
        for text in ('Move to', 'Clone', 'recortar e colar', 'rollback', 'Comunidade', 'Parceiro'):
            self.assertIn(text, ref)
        self.assertIn('tabelas novas e vazias', core)

    def test_always_on_block_has_session_rules(self):
        flat = re.sub(r'\s+', ' ', (ROOT / 'docs/agents.md').read_text(encoding='utf-8'))
        for phrase in ['createSessionToken uma única vez', 'MCP error -32001', 'sessionToken em toda chamada']:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, flat)

    def test_claude_settings_enable_servicestudio(self):
        data = json.loads((ROOT / '.claude/settings.json').read_text(encoding='utf-8'))
        self.assertIn('servicestudio', data.get('enabledMcpjsonServers', []))

    @staticmethod
    def markdown_files():
        return [*ROOT.glob('*.md'), * (ROOT / 'docs').rglob('*.md'),
                * (ROOT / 'examples').rglob('*.md'), * (ROOT / 'skills').rglob('*.md')]


if __name__ == '__main__':
    unittest.main()
