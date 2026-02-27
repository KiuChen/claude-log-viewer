#!/usr/bin/env python3
"""
Claude Code 日志实时查看 Web 应用
运行: python3 claude-log-web.py
访问: http://localhost:5000
"""

import os
import time
import json
from pathlib import Path
from flask import Flask, render_template, Response, request, jsonify
from datetime import datetime

app = Flask(__name__, template_folder='../templates')

# 日志目录配置
HOME = os.path.expanduser("~")
DEBUG_DIR = os.path.join(HOME, ".claude", "debug")
PROJECTS_DIR = os.path.join(HOME, ".claude", "projects")
APP_LOG_DIR = os.path.join(HOME, "Library", "Logs", "Claude")

def get_debug_logs():
    """获取调试日志文件列表"""
    logs = []
    if os.path.exists(DEBUG_DIR):
        for f in os.listdir(DEBUG_DIR):
            if f.endswith('.txt') and not f == 'latest':
                path = os.path.join(DEBUG_DIR, f)
                stat = os.stat(path)
                logs.append({
                    'name': f,
                    'path': path,
                    'size': stat.st_size,
                    'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                })
    return sorted(logs, key=lambda x: x['modified'], reverse=True)

def get_project_logs():
    """获取项目会话日志"""
    projects = []
    if os.path.exists(PROJECTS_DIR):
        for proj in os.listdir(PROJECTS_DIR):
            proj_path = os.path.join(PROJECTS_DIR, proj)
            if os.path.isdir(proj_path):
                sessions = []
                for f in os.listdir(proj_path):
                    if f.endswith('.jsonl'):
                        path = os.path.join(proj_path, f)
                        stat = os.stat(path)
                        sessions.append({
                            'name': f,
                            'path': path,
                            'size': stat.st_size,
                            'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                        })
                sessions = sorted(sessions, key=lambda x: x['modified'], reverse=True)
                if sessions:
                    projects.append({
                        'name': proj.replace('-', '/'),
                        'path': proj_path,
                        'sessions': sessions[:10]
                    })
    return projects

def get_app_logs():
    """获取应用日志"""
    logs = []
    if os.path.exists(APP_LOG_DIR):
        for f in os.listdir(APP_LOG_DIR):
            if f.endswith('.log'):
                path = os.path.join(APP_LOG_DIR, f)
                stat = os.stat(path)
                logs.append({
                    'name': f,
                    'path': path,
                    'size': stat.st_size,
                    'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                })
    return sorted(logs, key=lambda x: x['modified'], reverse=True)

@app.route('/')
def index():
    """主页 - 日志列表"""
    return render_template('index.html')

@app.route('/help')
def help_page():
    """帮助页面"""
    return render_template('help.html')

@app.route('/api/logs')
def api_logs():
    """获取所有日志文件列表"""
    return jsonify({
        'debug': get_debug_logs(),
        'projects': get_project_logs(),
        'app': get_app_logs()
    })

@app.route('/api/read')
def api_read():
    """读取日志文件内容"""
    path = request.args.get('path', '')
    lines = int(request.args.get('lines', 500))

    # 安全检查：防止路径遍历
    path = os.path.abspath(path)
    if not path.startswith(HOME):
        return jsonify({'error': 'Invalid path'}), 400

    if not os.path.exists(path):
        return jsonify({'error': 'File not found'}), 404

    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            all_lines = f.readlines()
            content = ''.join(all_lines[-lines:])
            return jsonify({
                'content': content,
                'path': path,
                'total_lines': len(all_lines)
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stream')
def api_stream():
    """SSE 实时推送日志更新"""
    path = request.args.get('path', '')
    last_size = int(request.args.get('last_size', 0))

    path = os.path.abspath(path)

    def generate():
        last_pos = last_size

        while True:
            try:
                if os.path.exists(path):
                    current_size = os.path.getsize(path)
                    if current_size > last_pos:
                        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                            f.seek(last_pos)
                            new_content = f.read()
                            last_pos = current_size

                        if new_content:
                            yield f"data: {json.dumps({'content': new_content, 'size': current_size})}\n\n"
                time.sleep(0.5)
            except Exception as e:
                yield f"data: {json.dumps({'error': str(e)})}\n\n"
                break

    return Response(generate(), mimetype='text/event-stream')

if __name__ == '__main__':
    print("=" * 50)
    print("Claude Code 日志查看器")
    print("=" * 50)
    print("🌐 访问: http://localhost:5000")
    print("📁 日志目录:")
    print(f"   - 调试日志: {DEBUG_DIR}")
    print(f"   - 项目日志: {PROJECTS_DIR}")
    print(f"   - 应用日志: {APP_LOG_DIR}")
    print("=" * 50)

    app.run(host='0.0.0.0', port=5001, debug=True)
