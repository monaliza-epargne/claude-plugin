"""Per-branch configuration of the Monaliza plugin, and the checks the CI runs on it.

Each long-lived branch wires the same plugin to one environment: the marketplace name,
the plugin name and the MCP server must match the branch, so that a promotion never ships
the dev address to production.

Usage:
  plugin_env.py check-env <branch>            fail unless the files match <branch>
  plugin_env.py check-version <base-ref>      fail unless the plugin version is above <base-ref>'s
  plugin_env.py version                       print the plugin version
  plugin_env.py files                         print the per-branch files, one per line
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN_DIR = 'plugins/monaliza'
MARKETPLACE = '.claude-plugin/marketplace.json'
MANIFEST = f'{PLUGIN_DIR}/.claude-plugin/plugin.json'
MCP = f'{PLUGIN_DIR}/.mcp.json'

# The files that differ between branches; a promotion keeps the target's copy.
ENV_FILES = (MARKETPLACE, MANIFEST, MCP)

ENVIRONMENTS = {
    'main': {'name': 'monaliza', 'url': 'https://api.monaliza.fr/mcp'},
    'release': {'name': 'monaliza-uat', 'url': 'https://api.uat.monaliza.fr/mcp'},
    'develop': {'name': 'monaliza-dev', 'url': 'https://api.dev.monaliza.fr/mcp'},
}


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def version_tuple(version):
    try:
        return tuple(int(part) for part in version.split('.'))
    except ValueError:
        sys.exit(f'Version « {version} » is not x.y.z')


def check_env(branch):
    expected = ENVIRONMENTS.get(branch)
    if expected is None:
        print(f'No environment for branch {branch}: nothing to check.')
        return
    name, url = expected['name'], expected['url']
    marketplace, manifest, mcp = read_json(MARKETPLACE), read_json(MANIFEST), read_json(MCP)
    entries = [p for p in marketplace.get('plugins', []) if p.get('source') == f'./{PLUGIN_DIR}']
    servers = mcp.get('mcpServers', {})
    errors = []
    if marketplace.get('name') != name:
        errors.append(f'{MARKETPLACE}: name is « {marketplace.get("name")} », expected « {name} »')
    if len(entries) != 1 or entries[0].get('name') != name:
        errors.append(f'{MARKETPLACE}: the entry for ./{PLUGIN_DIR} must be named « {name} »')
    if manifest.get('name') != name:
        errors.append(f'{MANIFEST}: name is « {manifest.get("name")} », expected « {name} »')
    if list(servers) != [name]:
        errors.append(f'{MCP}: expected one server « {name} », found {list(servers)}')
    elif servers[name].get('url') != url:
        errors.append(f'{MCP}: url is « {servers[name].get("url")} », expected « {url} »')
    if errors:
        sys.exit(f'Branch {branch} must point to {url}:\n- ' + '\n- '.join(errors))
    print(f'Branch {branch}: {name} → {url}')


def check_version(base_ref):
    changed = subprocess.run(
        ['git', 'diff', '--name-only', base_ref, 'HEAD', '--', PLUGIN_DIR],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.split()
    if not changed:
        print('The plugin is unchanged: no version bump needed.')
        return
    base = json.loads(subprocess.run(
        ['git', 'show', f'{base_ref}:{MANIFEST}'],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout)['version']
    head = read_json(MANIFEST)['version']
    if version_tuple(head) <= version_tuple(base):
        sys.exit(
            f'The plugin changed ({len(changed)} file(s)) but its version is still {head} '
            f'(base {base}): raise "version" in {MANIFEST}, otherwise installed copies never update.'
        )
    print(f'Version {base} → {head}')


def main(argv):
    command = argv[1] if len(argv) > 1 else ''
    if command == 'check-env' and len(argv) == 3:
        check_env(argv[2])
    elif command == 'check-version' and len(argv) == 3:
        check_version(argv[2])
    elif command == 'version':
        print(read_json(MANIFEST)['version'])
    elif command == 'files':
        print('\n'.join(ENV_FILES))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv)
