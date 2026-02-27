#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基于原生Python 3.8的Web服务器
不使用外部依赖包，仅使用原生库
"""

import http.server
import socketserver
import json
import sqlite3
import hashlib
import secrets
import time
import re
from urllib.parse import urlparse, parse_qs
from http import HTTPStatus
import os

class AuthHandler:
    """用户认证处理类"""
    
    def __init__(self, db_path='database/users.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建用户表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP
            )
        ''')
        
        # 创建会话表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expires_at TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password, salt=None):
        """哈希密码"""
        if salt is None:
            salt = secrets.token_hex(16)
        
        # 使用PBKDF2算法
        key = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt.encode('utf-8'),
            100000
        )
        return key.hex(), salt
    
    def verify_password(self, password, password_hash, salt):
        """验证密码"""
        new_hash, _ = self.hash_password(password, salt)
        return new_hash == password_hash
    
    def create_session(self, user_id):
        """创建会话"""
        session_id = secrets.token_urlsafe(32)
        expires_at = time.time() + 3600 * 24 * 7  # 7天后过期
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO sessions (session_id, user_id, expires_at) VALUES (?, ?, ?)',
            (session_id, user_id, expires_at)
        )
        conn.commit()
        conn.close()
        
        return session_id
    
    def validate_session(self, session_id):
        """验证会话"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            'SELECT user_id FROM sessions WHERE session_id = ? AND expires_at > ?',
            (session_id, time.time())
        )
        result = cursor.fetchone()
        conn.close()
        
        return result[0] if result else None
    
    def register_user(self, username, email, password):
        """注册用户"""
        # 验证输入
        if not username or not email or not password:
            return False, "所有字段都是必填的"
        
        if len(password) < 6:
            return False, "密码至少需要6个字符"
        
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            return False, "邮箱格式不正确"
        
        # 哈希密码
        password_hash, salt = self.hash_password(password)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'INSERT INTO users (username, email, password_hash, salt) VALUES (?, ?, ?, ?)',
                (username, email, password_hash, salt)
            )
            user_id = cursor.lastrowid
            conn.commit()
            return True, user_id
        except sqlite3.IntegrityError as e:
            if 'username' in str(e):
                return False, "用户名已存在"
            elif 'email' in str(e):
                return False, "邮箱已存在"
            return False, "注册失败"
        finally:
            conn.close()
    
    def login_user(self, username_or_email, password):
        """用户登录"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 查找用户
        cursor.execute(
            'SELECT id, password_hash, salt FROM users WHERE username = ? OR email = ?',
            (username_or_email, username_or_email)
        )
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            return False, "用户不存在"
        
        user_id, password_hash, salt = result
        
        # 验证密码
        if not self.verify_password(password, password_hash, salt):
            conn.close()
            return False, "密码错误"
        
        # 更新最后登录时间
        cursor.execute(
            'UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?',
            (user_id,)
        )
        conn.commit()
        conn.close()
        
        # 创建会话
        session_id = self.create_session(user_id)
        return True, session_id
    
    def get_user_info(self, user_id):
        """获取用户信息"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, username, email, created_at, last_login FROM users WHERE id = ?',
            (user_id,)
        )
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return {
                'id': result[0],
                'username': result[1],
                'email': result[2],
                'created_at': result[3],
                'last_login': result[4]
            }
        return None


class RESTfulAPIHandler(http.server.BaseHTTPRequestHandler):
    """RESTful API处理器"""
    
    def __init__(self, *args, **kwargs):
        self.auth_handler = AuthHandler()
        super().__init__(*args, **kwargs)
    
    def do_OPTIONS(self):
        """处理OPTIONS请求（CORS）"""
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()
    
    def send_cors_headers(self):
        """设置CORS头"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.send_header('Access-Control-Allow-Credentials', 'true')
    
    def send_json_response(self, status_code, data):
        """发送JSON响应"""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_cors_headers()
        self.end_headers()
        
        if data is not None:
            self.wfile.write(json.dumps(data).encode('utf-8'))
    
    def parse_request_body(self):
        """解析请求体"""
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length > 0:
            body = self.rfile.read(content_length).decode('utf-8')
            try:
                return json.loads(body)
            except json.JSONDecodeError:
                return None
        return {}
    
    def send_frontend_page(self):
        """发送前端页面"""
        frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend', 'index.html')
        try:
            with open(frontend_path, 'rb') as f:
                content = f.read()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_cors_headers()
            self.send_header('Content-Length', str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_json_response(404, {'error': '前端页面未找到'})
        except Exception as e:
            self.send_json_response(500, {'error': '服务器内部错误'})
    
    def send_static_file(self, path):
        """发送静态文件"""
        # 移除/static/前缀
        static_path = path[7:]
        file_path = os.path.join(os.path.dirname(__file__), 'static', static_path)
        
        # 确定文件类型
        content_types = {
            '.css': 'text/css',
            '.js': 'application/javascript',
            '.png': 'image/png',
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.gif': 'image/gif',
            '.ico': 'image/x-icon'
        }
        
        ext = os.path.splitext(file_path)[1].lower()
        content_type = content_types.get(ext, 'application/octet-stream')
        
        try:
            with open(file_path, 'rb') as f:
                content = f.read()
            self.send_response(200)
            self.send_header('Content-Type', content_type)
            self.send_cors_headers()
            self.send_header('Content-Length', str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_json_response(404, {'error': '文件未找到'})
        except Exception as e:
            self.send_json_response(500, {'error': '服务器内部错误'})
    
    def get_auth_user(self):
        """获取认证用户"""
        auth_header = self.headers.get('Authorization')
        if auth_header and auth_header.startswith('Bearer '):
            session_id = auth_header[7:]
            user_id = self.auth_handler.validate_session(session_id)
            return user_id
        return None
    
    def do_GET(self):
        """处理GET请求"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/api/users/me':
            # 获取当前用户信息
            user_id = self.get_auth_user()
            if not user_id:
                self.send_json_response(401, {'error': '未授权'})
                return
            
            user_info = self.auth_handler.get_user_info(user_id)
            if user_info:
                self.send_json_response(200, user_info)
            else:
                self.send_json_response(404, {'error': '用户不存在'})
        
        elif parsed_path.path == '/api/health':
            # 健康检查
            self.send_json_response(200, {'status': 'ok', 'timestamp': time.time()})
        
        elif parsed_path.path == '/' or parsed_path.path == '/index.html':
            # 返回前端页面
            self.send_frontend_page()
        
        elif parsed_path.path.startswith('/static/'):
            # 处理静态文件
            self.send_static_file(parsed_path.path)
        
        else:
            # 尝试返回前端页面（SPA路由支持）
            self.send_frontend_page()
    
    def do_POST(self):
        """处理POST请求"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/api/register':
            # 用户注册
            data = self.parse_request_body()
            if not data:
                self.send_json_response(400, {'error': '请求体格式错误'})
                return
            
            username = data.get('username')
            email = data.get('email')
            password = data.get('password')
            
            success, result = self.auth_handler.register_user(username, email, password)
            
            if success:
                self.send_json_response(201, {
                    'message': '注册成功',
                    'user_id': result
                })
            else:
                self.send_json_response(400, {'error': result})
        
        elif parsed_path.path == '/api/login':
            # 用户登录
            data = self.parse_request_body()
            if not data:
                self.send_json_response(400, {'error': '请求体格式错误'})
                return
            
            username_or_email = data.get('username')
            password = data.get('password')
            
            success, result = self.auth_handler.login_user(username_or_email, password)
            
            if success:
                self.send_json_response(200, {
                    'message': '登录成功',
                    'token': result,
                    'token_type': 'Bearer'
                })
            else:
                self.send_json_response(401, {'error': result})
        
        else:
            self.send_json_response(404, {'error': '接口不存在'})
    
    def do_PUT(self):
        """处理PUT请求"""
        self.send_json_response(405, {'error': '方法不允许'})
    
    def do_DELETE(self):
        """处理DELETE请求"""
        self.send_json_response(405, {'error': '方法不允许'})
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"{self.log_date_time_string()} {self.address_string()} {format % args}")


def run_server(port=8000):
    """运行服务器"""
    handler = RESTfulAPIHandler
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"服务器启动在 http://localhost:{port}")
        print("API端点:")
        print("  POST /api/register - 用户注册")
        print("  POST /api/login - 用户登录")
        print("  GET  /api/users/me - 获取当前用户信息")
        print("  GET  /api/health - 健康检查")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务器关闭")
            httpd.server_close()


if __name__ == "__main__":
    run_server()