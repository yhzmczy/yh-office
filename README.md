# 用户管理系统

基于原生Python 3.8 + Vue.js构建的Web应用，不使用外部依赖包。

## 项目特点

- ✅ 仅使用Python原生库（无Flask/Django等框架）
- ✅ 原生SQLite数据库
- ✅ RESTful API设计
- ✅ Vue.js前端界面
- ✅ 用户注册/登录/认证
- ✅ 密码安全哈希存储
- ✅ 会话管理

## 项目结构

```
yh-office/
├── backend/                    # Python后端
│   ├── api/                   # API接口
│   │   ├── __init__.py
│   │   └── README.md         # API文档
│   ├── database/             # 数据库文件
│   ├── static/               # 静态文件
│   ├── templates/            # 模板文件
│   └── server.py            # 主服务器文件
├── frontend/                 # Vue前端
│   └── index.html           # 前端页面
├── start.bat                # Windows启动脚本
├── start.sh                 # Linux/Mac启动脚本
└── README.md               # 项目说明
```

## 快速开始

### 1. 启动后端服务器

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

或者手动启动：
```bash
cd backend
python server.py
```

### 2. 访问前端页面

打开浏览器访问：
```
http://localhost:8000
```

或者直接打开前端文件：
```
file:///path/to/yh-office/frontend/index.html
```

## API接口

### 用户注册
```
POST /api/register
Content-Type: application/json

{
  "username": "testuser",
  "email": "test@example.com",
  "password": "password123"
}
```

### 用户登录
```
POST /api/login
Content-Type: application/json

{
  "username": "testuser",
  "password": "password123"
}
```

### 获取用户信息
```
GET /api/users/me
Authorization: Bearer <token>
```

### 健康检查
```
GET /api/health
```

## 技术实现

### 后端技术
- **Web服务器**: `http.server` (Python标准库)
- **数据库**: SQLite3 (Python标准库)
- **密码哈希**: `hashlib.pbkdf2_hmac` (PBKDF2算法)
- **会话管理**: 自定义Token认证
- **JSON处理**: `json`模块

### 安全特性
- 密码使用PBKDF2算法加盐哈希
- 会话Token使用secrets模块生成
- SQL注入防护
- 输入验证和清理
- CORS支持

### 前端技术
- **框架**: Vue.js 3 (CDN)
- **HTTP客户端**: Axios
- **UI框架**: Bootstrap 5
- **状态管理**: Vue响应式系统
- **本地存储**: localStorage

## 开发说明

### 环境要求
- Python 3.8+
- 现代浏览器（支持ES6）

### 扩展功能建议

1. **用户管理**
   - 用户资料编辑
   - 密码重置
   - 用户角色权限

2. **API扩展**
   - 用户列表查询
   - 分页支持
   - 搜索过滤

3. **功能增强**
   - 文件上传
   - 实时通知
   - 日志记录

4. **部署优化**
   - Nginx反向代理
   - Gzip压缩
   - HTTPS支持

## 注意事项

1. 生产环境建议：
   - 使用更安全的密码哈希算法（如argon2）
   - 添加HTTPS支持
   - 配置防火墙规则
   - 定期备份数据库

2. 性能优化：
   - 数据库连接池
   - API响应缓存
   - 静态文件CDN

3. 安全建议：
   - 限制请求频率
   - 添加CSRF保护
   - 安全头配置

## 许可证

MIT License