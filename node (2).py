"""Recovered from Py-Fuscate payload.

Scaffolding (imports, literal top-level constants, function names,
argument names, decorator chains) was reconstructed from the marshaled
bytecode and is exact. Function bodies come from Decompyle++ (pycdc);
any 'WARNING: Decompyle incomplete' marker below is emitted verbatim
by the decompiler and marks regions it could not translate. Nothing
has been invented in those places.
"""

__doc__ = (
    '\nVPS Manager - Node Agent (LXC)\nRuns on each remote VPS node. Handles all LXC '
    'operations.\nPanel communicates with this agent via HTTP API.\n\nUsage:\n  pip3 in'
    'stall flask psutil\n  python3 node.py\n\nOr just run this file — it auto-installs'
    ' dependencies.\n'
)
import os
import sys
import json
import secrets
import re
import subprocess
import tempfile
import time
import http.client
import pty
import select
import struct
import uuid
import threading
import base64
from functools import wraps
from flask import Flask, request, jsonify, Response
LXD_SOCKET = '/var/snap/lxd/common/lxd/unix.socket'
CLOUD_INIT = (
    '#cloud-config\nwrite_files:\n  - path: /opt/udhcpc.sh\n    content: |\n      #!/bi'
    'n/sh\n      case "$1" in\n        bound|renew)\n          ip addr add $ip/$subnet'
    ' dev $interface 2>/dev/null\n          [ -n "$router" ] && ip route add default'
    ' via $router dev $interface 2>/dev/null\n          if [ -n "$dns" ]; then\n     '
    '       > /etc/resolv.conf\n            for ns in $dns; do\n              echo "n'
    'ameserver $ns" >> /etc/resolv.conf\n            done\n          fi\n          ;;\n'
    '        deconfig)\n          ip addr flush dev $interface 2>/dev/null\n         '
    ' ;;\n      esac\n    permissions: \'0755\'\nbootcmd:\n  - [sh, -c, "test -x /opt/udh'
    "cpc.sh && ! ip addr show eth0 | grep -q 'inet ' && busybox udhcpc -i eth0 -n -"
    's /opt/udhcpc.sh >/dev/null 2>&1"]\n  - [sh, -c, "grep -q \'nameserver\' /etc/res'
    'olv.conf 2>/dev/null || echo \'nameserver 10.132.115.1\' > /etc/resolv.conf"]\n'
)

def _parse_mem_limit(val):
    val = val.strip()
    m = re.match('^(\\d+)([KMGTP]i?B?|B)?$', val, re.IGNORECASE)
    if not m:
        return None
    num = None(m.group(1))
    if not m.group(2):
        pass
    unit = ''.upper()
    # WARNING: Decompyle incomplete

def ensure_deps():
    missing = []
    # WARNING: Decompyle incomplete

def strip_ansi(text):
    return re.sub('\\x1b\\[[0-9;]*m', '', text)

def _lxd_request(method, path, data, timeout):
    import http.client as http
    import socket

    def _UC():
        '''_lxd_request.<locals>._UC'''
    
        def __init__(self = None):
            super().__init__('localhost', timeout, **('timeout',))

    
        def connect(self = None):
            self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            self.sock.connect(LXD_SOCKET)

        __classcell__ = None

    _UC = None(_UC, '_UC', http.client.HTTPConnection)

    def _do(m = None, p = None, b = None):
        c = _UC()
        hdrs = {
            'Content-Type': 'application/json' } if b else { }
        c.request(m, p, b, hdrs, **('body', 'headers'))
        r = c.getresponse()
        return (r.status, json.loads(r.read().decode()))

    # WARNING: Decompyle incomplete

def _lxc_run(args, timeout):
    # WARNING: Decompyle incomplete

def lxc_status(name):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}''')
    if code != 200 or resp.get('error_code', 0) != 0:
        return 'not_found'
    return None.get('metadata', { }).get('status', '').lower()

def _read_stdout(meta):
    output = meta.get('metadata', { }).get('output', { })
    if isinstance(output, dict):
        items = list(output.values())
    elif isinstance(output, list):
        items = output
    else:
        return (None, None)
    for path in None:
        if 'stdout' in path:
            import http.client as http
            import socket
        
            def _UC():
                '''_read_stdout.<locals>._UC'''
            
                def __init__(self = None):
                    super().__init__('localhost', 10, **('timeout',))

            
                def connect(self = None):
                    self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
                    self.sock.connect(LXD_SOCKET)

                __classcell__ = None

            _UC = None(_UC, '_UC', http.client.HTTPConnection)
            c = _UC()
            c.request('GET', path)
            r = c.getresponse()
            rc = meta.get('metadata', { }).get('return-code', 0)
            return (rc, r.read())
        return (None, None)

def lxc_attach(name, command, timeout):
    (code, resp) = _lxd_request('POST', f'''/1.0/containers/{name}/exec''', {
        'command': [
            '/bin/sh',
            '-c',
            command],
        'record-output': True,
        'environment': {
            'TERM': 'dumb' } }, timeout, **('data', 'timeout'))
    if code not in (200, 201, 202):
        app.logger.warning('[lxc_attach] exec POST failed: code=%s resp=%s', code, str(resp)[:200])
        return (1, b'')
    meta = None.get('metadata', { })
    st = meta.get('status', '')
    if st == 'Success':
        (rc, data) = _read_stdout(meta)
        if rc is not None:
            return (rc, data)
        return (None.get('metadata', { }).get('return-code', 0), b'')
    if None == 'Failure':
        app.logger.warning('[lxc_attach] immediate Failure: %s', str(meta)[:200])
        return (1, b'')
    op_url = None.get('operation', '')
    if not op_url:
        app.logger.warning('[lxc_attach] no operation URL')
        return (1, b'')
    deadline = None.time() + timeout
    if time.time() < deadline:
        (o_code, o_resp) = _lxd_request('GET', op_url)
        if o_code == 200:
            meta = o_resp.get('metadata', { })
            st = meta.get('status', '')
            if st == 'Success':
                (rc, data) = _read_stdout(meta)
                if rc is not None:
                    return (rc, data)
                return (None.get('metadata', { }).get('return-code', 0), b'')
            if None == 'Failure':
                return (1, b'')
            None.sleep(0.3)
            if not time.time() < deadline:
                app.logger.warning('[lxc_attach] timed out polling %s', op_url)
                return (1, b'')

def lxc_fix_networking(name):

    try:
        import subprocess as _sp
        _sp.run([
            'lxc',
            'exec',
            name,
            '--',
            'sh',
            '-c',
            'cat > /opt/udhcpc.sh << \'SCRIPT\'\n#!/bin/sh\ncase "$1" in\n  bound|renew)\n    ip addr add $ip/$subnet dev $interface 2>/dev/null\n    [ -n "$router" ] && ip route add default via $router dev $interface 2>/dev/null\n    if [ -n "$dns" ]; then\n      > /etc/resolv.conf\n      for ns in $dns; do\n        echo "nameserver $ns" >> /etc/resolv.conf\n      done\n    fi\n    ;;\n  deconfig)\n    ip addr flush dev $interface 2>/dev/null\n    ;;\nesac\nSCRIPT\nchmod 755 /opt/udhcpc.sh'], 30, True, **('timeout', 'capture_output'))
        for _ in range(15):
            r = _sp.run([
                'lxc',
                'exec',
                name,
                '--',
                'ip',
                'addr',
                'show',
                'eth0'], True, 10, **('capture_output', 'timeout'))
            if b'inet ' in r.stdout:
                pass
            else:
                _sp.run([
                    'lxc',
                    'exec',
                    name,
                    '--',
                    'busybox',
                    'udhcpc',
                    '-i',
                    'eth0',
                    '-n',
                    '-s',
                    '/opt/udhcpc.sh'], 15, True, **('timeout', 'capture_output'))
                time.sleep(2)
            _sp.run([
                'lxc',
                'exec',
                name,
                '--',
                'sh',
                '-c',
                "grep -q 'nameserver' /etc/resolv.conf 2>/dev/null || echo 'nameserver 10.132.115.1' > /etc/resolv.conf"], 10, True, **('timeout', 'capture_output'))
        return None
        return None

def parse_ram_to_bytes(ram_str):
    ram_str = ram_str.strip().upper()
    if ram_str.endswith('GB') or ram_str.endswith('G'):
        return int(float(ram_str.replace('GB', '').replace('G', '')) * 1073741824)
    if None.endswith('MB') or ram_str.endswith('M'):
        return int(float(ram_str.replace('MB', '').replace('M', '')) * 1048576)
    return None(float(ram_str) * 1073741824)

def parse_cpu_count(cpu_str):
    match = re.search('(\\d+)', cpu_str)
    if match:
        return int(match.group(1))

def require_api_key(f):

    def decorated(*args, **kwargs):
        if not request.headers.get('X-API-Key'):
            pass
        key = request.args.get('api_key')
        if key != API_KEY:
            return (jsonify({
                'error': 'Unauthorized' }), 401)
    # WARNING: Decompyle incomplete

    decorated = None(decorated)
    return decorated

@app.route'/api/health'(...)<code object health at 0x7fc7c5aaeb80, file "Py-Fuscate", line 285>'health'
def health():
    return jsonify({
        'status': 'ok' })

@require_api_key<code object debug_lxc_attach at 0x7fc7c5aaee40, file "Py-Fuscate", line 290>'debug_lxc_attach'
@require_api_key<code object debug_lxc_attach at 0x7fc7c5aaee40, file "Py-Fuscate", line 290>'debug_lxc_attach'(...)
def debug_lxc_attach():
    data = request.get_json()
    container_id = data.get('container_id', '')
    command = data.get('command', 'echo hello')
    (code, resp) = _lxd_request('POST', f'''/1.0/containers/{container_id}/exec''', {
        'command': [
            '/bin/sh',
            '-c',
            command],
        'record-output': True,
        'environment': {
            'TERM': 'dumb' } }, 30, **('data', 'timeout'))
    result = {
        'exec_post_code': code,
        'exec_post_resp': resp }
    # WARNING: Decompyle incomplete

@require_api_key<code object node_info at 0x7fc7c5aaeef0, file "Py-Fuscate", line 340>'node_info'
@require_api_key<code object node_info at 0x7fc7c5aaeef0, file "Py-Fuscate", line 340>'node_info'(...)
def node_info():
    import psutil
    disk = psutil.disk_usage('/')
    (code, resp) = _lxd_request('GET', '/1.0/containers')
    vps_count = 0
    if code == 200:
        paths = resp.get('metadata', [])
        for p in paths:
            name = p.rsplit('/', 1)[-1]
            (c_code, c_resp) = _lxd_request('GET', f'''/1.0/containers/{name}''')
            if c_code == 200 and c_resp.get('metadata', { }).get('status', '').lower() == 'running':
                vps_count += 1
    return jsonify({
        'status': 'ok',
        'cpu_percent': psutil.cpu_percent(0.5, **('interval',)),
        'ram_percent': psutil.virtual_memory().percent,
        'ram_total_gb': round(psutil.virtual_memory().total / 1073741824, 1),
        'disk_percent': round(disk.percent, 1),
        'disk_total_gb': round(disk.total / 1073741824, 1),
        'disk_used_gb': round(disk.used / 1073741824, 1),
        'vps_count': vps_count })

@require_api_key<code object list_containers at 0x7fc7c5aaf050, file "Py-Fuscate", line 366>'list_containers'
@require_api_key<code object list_containers at 0x7fc7c5aaf050, file "Py-Fuscate", line 366>'list_containers'(...)
def list_containers():
    (code, resp) = _lxd_request('GET', '/1.0/containers')
    if code != 200:
        return (jsonify({
            'error': 'Failed to list containers' }), 500)
    paths = None.get('metadata', [])
    result = []
    for p in paths:
        name = p.rsplit('/', 1)[-1]
        (c_code, c_resp) = _lxd_request('GET', f'''/1.0/containers/{name}''')
        status = c_resp.get('metadata', { }).get('status', '').lower() if c_code == 200 else 'unknown'
        result.append({
            'id': name,
            'name': name,
            'status': status })
    return jsonify({
        'containers': result })

@require_api_key<code object create_container at 0x7fc7c5aaf260, file "Py-Fuscate", line 382>'create_container'
@require_api_key<code object create_container at 0x7fc7c5aaf260, file "Py-Fuscate", line 382>'create_container'(...)
def create_container():
    data = request.get_json()
    name = data.get('name')
    image = data.get('image', 'ubuntu-22.04')
    ram = data.get('ram')
    cpu = data.get('cpu')
    disk = data.get('disk', '10GB')
    if not name:
        return (jsonify({
            'error': 'Name is required' }), 400)
    _lxd_request('DELETE', f'''/1.0/containers/{name}?force=1''')
    disk_str = disk.strip().upper()
    body = {
        'name': name,
        'source': {
            'type': 'image',
            'mode': 'pull',
            'server': 'https://cloud-images.ubuntu.com/releases/',
            'protocol': 'simplestreams',
            'alias': image },
        'config': {
            'user.user-data': CLOUD_INIT },
        'devices': {
            'root': {
                'type': 'disk',
                'path': '/',
                'pool': 'default',
                'size': disk_str } } }
    if ram:
        body['config']['limits.memory'] = str(parse_ram_to_bytes(ram))
    if cpu:
        body['config']['limits.cpu'] = str(parse_cpu_count(cpu))
    (code, resp) = _lxd_request('POST', '/1.0/containers?wait=600', body, 600, **('data', 'timeout'))
    if code not in (200, 201, 202):
        pass
    return None
    # WARNING: Decompyle incomplete

@require_api_key<code object start_container at 0x7fc7c5aaf3c0, file "Py-Fuscate", line 432>'start_container'
@require_api_key<code object start_container at 0x7fc7c5aaf3c0, file "Py-Fuscate", line 432>'start_container'(...)
def start_container(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object stop_container at 0x7fc7c5aaf520, file "Py-Fuscate", line 450>'stop_container'
@require_api_key<code object stop_container at 0x7fc7c5aaf520, file "Py-Fuscate", line 450>'stop_container'(...)
def stop_container(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object restart_container at 0x7fc7c5aaf5d0, file "Py-Fuscate", line 465>'restart_container'
@require_api_key<code object restart_container at 0x7fc7c5aaf5d0, file "Py-Fuscate", line 465>'restart_container'(...)
def restart_container(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object delete_container at 0x7fc7c5aaf680, file "Py-Fuscate", line 480>'delete_container'
@require_api_key<code object delete_container at 0x7fc7c5aaf680, file "Py-Fuscate", line 480>'delete_container'(...)
def delete_container(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_status at 0x7fc7c5aaf730, file "Py-Fuscate", line 512>'container_status'
@require_api_key<code object container_status at 0x7fc7c5aaf730, file "Py-Fuscate", line 512>'container_status'(...)
def container_status(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_stats at 0x7fc7c5aaf890, file "Py-Fuscate", line 528>'container_stats'
@require_api_key<code object container_stats at 0x7fc7c5aaf890, file "Py-Fuscate", line 528>'container_stats'(...)
def container_stats(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object regen_ssh at 0x7fc7c5aaf940, file "Py-Fuscate", line 602>'regen_ssh'
@require_api_key<code object regen_ssh at 0x7fc7c5aaf940, file "Py-Fuscate", line 602>'regen_ssh'(...)
def regen_ssh(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object exec_in_container at 0x7fc7c5aaf9f0, file "Py-Fuscate", line 630>'exec_in_container'
@require_api_key<code object exec_in_container at 0x7fc7c5aaf9f0, file "Py-Fuscate", line 630>'exec_in_container'(...)
def exec_in_container(container_id):
    raise NotImplementedError('BODY NOT RECOVERED')

@require_api_key<code object container_files at 0x7fc7c5aafaa0, file "Py-Fuscate", line 653>'container_files'
@require_api_key<code object container_files at 0x7fc7c5aafaa0, file "Py-Fuscate", line 653>'container_files'(...)
def container_files(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_file_read at 0x7fc7c5aafb50, file "Py-Fuscate", line 671>'container_file_read'
@require_api_key<code object container_file_read at 0x7fc7c5aafb50, file "Py-Fuscate", line 671>'container_file_read'(...)
def container_file_read(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_file_write at 0x7fc7c5aafe10, file "Py-Fuscate", line 683>'container_file_write'
@require_api_key<code object container_file_write at 0x7fc7c5aafe10, file "Py-Fuscate", line 683>'container_file_write'(...)
def container_file_write(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_top at 0x7fc7c5aafec0, file "Py-Fuscate", line 713>'container_top'
@require_api_key<code object container_top at 0x7fc7c5aafec0, file "Py-Fuscate", line 713>'container_top'(...)
def container_top(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_upload at 0x7fc7c5ad42f0, file "Py-Fuscate", line 732>'container_upload'
@require_api_key<code object container_upload at 0x7fc7c5ad42f0, file "Py-Fuscate", line 732>'container_upload'(...)
def container_upload(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_backup at 0x7fc7c5ad4450, file "Py-Fuscate", line 764>'container_backup'
@require_api_key<code object container_backup at 0x7fc7c5ad4450, file "Py-Fuscate", line 764>'container_backup'(...)
def container_backup(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_restore at 0x7fc7c5ad4500, file "Py-Fuscate", line 779>'container_restore'
@require_api_key<code object container_restore at 0x7fc7c5ad4500, file "Py-Fuscate", line 779>'container_restore'(...)
def container_restore(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_snapshots at 0x7fc7c5ad45b0, file "Py-Fuscate", line 794>'container_snapshots'
@require_api_key<code object container_snapshots at 0x7fc7c5ad45b0, file "Py-Fuscate", line 794>'container_snapshots'(...)
def container_snapshots(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_delete_snapshot at 0x7fc7c5ad4710, file "Py-Fuscate", line 812>'container_delete_snapshot'
@require_api_key<code object container_delete_snapshot at 0x7fc7c5ad4710, file "Py-Fuscate", line 812>'container_delete_snapshot'(...)
def container_delete_snapshot(container_id, snap_name):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_update at 0x7fc7c5ad47c0, file "Py-Fuscate", line 824>'container_update'
@require_api_key<code object container_update at 0x7fc7c5ad47c0, file "Py-Fuscate", line 824>'container_update'(...)
def container_update(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object container_download at 0x7fc7c5ad4b30, file "Py-Fuscate", line 843>'container_download'
@require_api_key<code object container_download at 0x7fc7c5ad4b30, file "Py-Fuscate", line 843>'container_download'(...)
def container_download(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object socat_start at 0x7fc7c5ad4be0, file "Py-Fuscate", line 867>'socat_start'
@require_api_key<code object socat_start at 0x7fc7c5ad4be0, file "Py-Fuscate", line 867>'socat_start'(...)
def socat_start():
    data = request.get_json()
    listen_ip = data.get('listen_ip')
    port = data.get('port')
    container_ip = data.get('container_ip')
    container_port = data.get('container_port', port)
    if not all([
        listen_ip,
        port,
        container_ip]):
        return (jsonify({
            'error': 'listen_ip, port, and container_ip are required' }), 400)
    import signal
    pidfile = f'''/tmp/socat_{port}.pid'''
    logfile = f'''/tmp/socat_{port}.log'''
    # WARNING: Decompyle incomplete

@require_api_key<code object socat_stop at 0x7fc7c5ad4d40, file "Py-Fuscate", line 908>'socat_stop'
@require_api_key<code object socat_stop at 0x7fc7c5ad4d40, file "Py-Fuscate", line 908>'socat_stop'(...)
def socat_stop():
    data = request.get_json()
    port = data.get('port')
    pid = data.get('pid')
    if not port:
        return (jsonify({
            'error': 'port is required' }), 400)
    import signal
    # WARNING: Decompyle incomplete

@require_api_key<code object serveo_start at 0x7fc7c5ad4df0, file "Py-Fuscate", line 941>'serveo_start'
@require_api_key<code object serveo_start at 0x7fc7c5ad4df0, file "Py-Fuscate", line 941>'serveo_start'(...)
def serveo_start():
    data = request.get_json()
    container_id = data.get('container_id')
    local_port = data.get('local_port')
    if not all([
        container_id,
        local_port]):
        return (jsonify({
            'error': 'container_id and local_port are required' }), 400)
    status = lxc_status(container_id)
    if status == 'not_found':
        pass
    return None
    if status != 'running':
        pass
    return None
    serveo_cmd = f'''ssh -o StrictHostKeyChecking=no -R 80:localhost:{local_port} serveo.net'''
    lxc_attach(container_id, f'''bash -c "nohup {serveo_cmd} > /tmp/serveo_{local_port}.log 2>&1 &"''')
    serveo_url = None
    # WARNING: Decompyle incomplete

@require_api_key<code object serveo_stop at 0x7fc7c5ad4f50, file "Py-Fuscate", line 978>'serveo_stop'
@require_api_key<code object serveo_stop at 0x7fc7c5ad4f50, file "Py-Fuscate", line 978>'serveo_stop'(...)
def serveo_stop():
    raise NotImplementedError('BODY NOT RECOVERED')

@require_api_key<code object get_container_ip at 0x7fc7c5ad5000, file "Py-Fuscate", line 994>'get_container_ip'
@require_api_key<code object get_container_ip at 0x7fc7c5ad5000, file "Py-Fuscate", line 994>'get_container_ip'(...)
def get_container_ip(container_id):
    # WARNING: Decompyle incomplete

@require_api_key<code object export_image at 0x7fc7c5ad5160, file "Py-Fuscate", line 1010>'export_image'
@require_api_key<code object export_image at 0x7fc7c5ad5160, file "Py-Fuscate", line 1010>'export_image'(...)
def export_image(image_tag):
    # WARNING: Decompyle incomplete

@require_api_key<code object import_image at 0x7fc7c5ad5210, file "Py-Fuscate", line 1045>'import_image'
@require_api_key<code object import_image at 0x7fc7c5ad5210, file "Py-Fuscate", line 1045>'import_image'(...)
def import_image():
    # WARNING: Decompyle incomplete

@require_api_key<code object delete_image at 0x7fc7c5ad52c0, file "Py-Fuscate", line 1065>'delete_image'
@require_api_key<code object delete_image at 0x7fc7c5ad52c0, file "Py-Fuscate", line 1065>'delete_image'(...)
def delete_image(image_tag):
    # WARNING: Decompyle incomplete

@require_api_key<code object node_terminal_create_session at 0x7fc7c5ad5420, file "Py-Fuscate", line 1080>'node_terminal_create_session'
@require_api_key<code object node_terminal_create_session at 0x7fc7c5ad5420, file "Py-Fuscate", line 1080>'node_terminal_create_session'(...)
def node_terminal_create_session(container_id):
    cols = request.args.get('cols', 80, int, **('type',))
    rows = request.args.get('rows', 24, int, **('type',))
    # WARNING: Decompyle incomplete

@require_api_key<code object node_terminal_input at 0x7fc7c5ad54d0, file "Py-Fuscate", line 1114>'node_terminal_input'
@require_api_key<code object node_terminal_input at 0x7fc7c5ad54d0, file "Py-Fuscate", line 1114>'node_terminal_input'(...)
def node_terminal_input(container_id):
    session_id = request.args.get('session')
    sess = terminal_sessions.get(session_id)
    if not sess:
        return (jsonify({
            'error': 'session not found' }), 404)
    data = None.get_data(True, **('as_text',))
    # WARNING: Decompyle incomplete

@require_api_key<code object node_terminal_resize at 0x7fc7c5ad5580, file "Py-Fuscate", line 1128>'node_terminal_resize'
@require_api_key<code object node_terminal_resize at 0x7fc7c5ad5580, file "Py-Fuscate", line 1128>'node_terminal_resize'(...)
def node_terminal_resize(container_id):
    session_id = request.args.get('session')
    sess = terminal_sessions.get(session_id)
    if not sess:
        return (jsonify({
            'error': 'session not found' }), 404)
    cols = None.args.get('cols', 80, int, **('type',))
    rows = request.args.get('rows', 24, int, **('type',))

    try:
        import fcntl
        import termios
        win = struct.pack('HHHH', rows, cols, 0, 0)
        fcntl.ioctl(sess['master_fd'], termios.TIOCSWINSZ, win)
    finally:
        return ('', 204)
        return ('', 204)

@require_api_key<code object node_terminal_stream at 0x7fc7c5ad56e0, file "Py-Fuscate", line 1145>'node_terminal_stream'
@require_api_key<code object node_terminal_stream at 0x7fc7c5ad56e0, file "Py-Fuscate", line 1145>'node_terminal_stream'(...)
def node_terminal_stream(container_id):
    session_id = request.args.get('session')
    sess = terminal_sessions.get(session_id)
    if not sess:
        return (jsonify({
            'error': 'session not found' }), 404)

    def generate():
        mfd = sess['master_fd']
        proc = sess['proc']
        last_keepalive = time.time()
        timeout = max(0, 15 - time.time() - last_keepalive)
        (r, _, _) = select.select([
            mfd], [], [], timeout)
    # WARNING: Decompyle incomplete

    resp = Response(generate(), 'text/event-stream', **('mimetype',))
    resp.headers['Cache-Control'] = 'no-cache'
    resp.headers['X-Accel-Buffering'] = 'no'
    resp.headers['Connection'] = 'keep-alive'
    return resp
