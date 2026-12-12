"""Newline-delimited JSON-RPC over stdio."""
import argparse
import io
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = []


def register(name, description, required=(), optional=()):
    props = {key: {'type': 'string'} for key in required + optional}
    TOOLS.append(dict(name='spine_' + name, description=description,
                      inputSchema=dict(type='object', properties=props, required=list(required), additionalProperties=False)))


register('guide', 'Read the portable authoring workflow before making brand materials')
register('inspect', 'Read last local command status, not a design verdict')
register('validate', 'Check an optional structured brand index', ('brand',))
register('strip_draft', 'Quarantine draft prose and extract anchors', ('draft', 'out'))
register('scan_assets', 'Inventory assets into a JSON file', ('assets_dir', 'out'), ('brand',))
register('build_kit', 'Copy every file from a reviewed public static edition to a new directory', ('edition', 'out'))


def call(name, args):
    schema = next((t['inputSchema'] for t in TOOLS if t['name'] == name), None)
    if not schema or not isinstance(args, dict) or not set(schema['required']) <= args.keys():
        raise ValueError('Unknown tool or missing arguments')
    for key, value in args.items():
        if key not in schema['properties'] or not isinstance(value, str):
            raise ValueError('Invalid argument: ' + key)
    if name == 'spine_guide':
        text = (HERE.parent / 'skills' / 'brand-spine' / 'SKILL.md').read_text(encoding='utf-8')
        return dict(content=[dict(type='text', text=text)], isError=False)
    if name == 'spine_inspect':
        cmd = ['inspect']
    elif name == 'spine_validate':
        cmd = [args['brand']]
    elif name == 'spine_strip_draft':
        cmd = ['strip', args['draft'], '-o', args['out']]
    elif name == 'spine_scan_assets':
        cmd = ['assets', 'scan', args['assets_dir'], '-o', args['out']]
        if 'brand' in args:
            cmd.extend(['--brand', args['brand']])
    else:
        cmd = ['build', args['edition'], '-o', args['out']]
    prefix = ['validate.py'] if name == 'spine_validate' else ['spine.py', '--format', 'json']
    run = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(HERE / prefix[0]), *prefix[1:], *cmd],
                         stdin=subprocess.DEVNULL, capture_output=True, encoding='utf-8')
    return dict(content=[dict(type='text', text=(run.stdout + run.stderr).strip())], isError=bool(run.returncode))


def respond(request):
    reply = {'jsonrpc': '2.0', 'id': None}
    if not isinstance(request, dict) or request.get('jsonrpc') != '2.0' or not isinstance(request.get('method'), str):
        return dict(reply, error=dict(code=-32600, message='Invalid request'))
    if 'id' not in request:
        return None
    reply['id'] = request['id']
    method = request['method']
    params = request.get('params', {})
    try:
        if not isinstance(params, dict):
            raise ValueError('Expected object params')
        if method == 'initialize':
            result = dict(protocolVersion='2024-11-05', capabilities={'tools': {}}, serverInfo=dict(name='brand-spine', version='3.0'))
        elif method == 'tools/list':
            result = {'tools': TOOLS}
        elif method == 'tools/call':
            result = call(params.get('name'), params.get('arguments', {}))
        elif method in ('notifications/initialized', 'ping'):
            result = {}
        else:
            return dict(reply, error=dict(code=-32601, message='Method not found'))
        return dict(reply, result=result)
    except ValueError as exc:
        return dict(reply, error=dict(code=-32602, message=str(exc)))
    except OSError as exc:
        return dict(reply, error=dict(code=-32603, message=str(exc)))


def serve(source, sink):
    for line in source:
        try:
            response = respond(json.loads(line))
        except json.JSONDecodeError:
            response = dict(jsonrpc='2.0', id=None, error=dict(code=-32700, message='Parse error'))
        if response is not None:
            print(json.dumps(response), file=sink, flush=True)


def self_test():
    messages = [dict(id=1, method='initialize'), dict(method='notifications/initialized'),
                dict(id=2, method='tools/list'), dict(id=3, method='tools/call', params=dict(name='spine_inspect'))]
    source = io.StringIO(''.join(json.dumps(dict(m, jsonrpc='2.0')) + '\n' for m in messages))
    sink = io.StringIO()
    serve(source, sink)
    hello, listing, inspect = [json.loads(line)['result'] for line in sink.getvalue().splitlines()]
    if not hello['protocolVersion'] or len(listing['tools']) != 6 or inspect['isError'] or 'status' not in json.loads(inspect['content'][0]['text']):
        raise ValueError('MCP self-test failed')
    return 'PASS: initialize, 6 tools, spine_inspect'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    if parser.parse_args().self_test:
        print(self_test())
    else:
        sys.stdin.reconfigure(encoding='utf-8')
        serve(sys.stdin, sys.stdout)
