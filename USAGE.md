# 使用说明

## 快速启动

### 方法一：使用启动脚本（推荐）

**Windows用户：**
1. 双击 `start.bat` 文件
2. 按照提示操作

**Linux/Mac用户：**
```bash
chmod +x start.sh
./start.sh
```

### 方法二：手动启动

1. **启动后端服务器：**
```bash
cd backend
python server.py
```

2. **访问前端：**
   - 方式1：打开浏览器访问 `http://localhost:8000`
   - 方式2：直接打开 `frontend/index.html` 文件

## 功能演示

### 1. 用户注册
1. 打开前端页面
2. 点击"注册"标签页
3. 填写用户名、邮箱、密码
4. 点击"注册"按钮
5. 注册成功后切换到登录页面

### 2. 用户登录
1. 在登录页面填写用户名和密码
2. 点击"登录"按钮
3. 登录成功后显示用户信息

### 3. 查看用户信息
登录成功后，页面会显示：
- 用户ID
- 用户名
- 邮箱
- 注册时间
- 最后登录时间

### 4. 退出登录
点击"退出登录"按钮即可退出

## API接口测试

### 使用curl测试

1. **健康检查：**
```bash
curl http://localhost:8000/api/health
```

2. **用户注册：**
```bash
curl -X POST http://localhost:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "email": "test@example.com", "password": "password123"}'
```

3. **用户登录：**
```bash
curl -X POST http://localhost:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "password": "password123"}'
```

4. **获取用户信息：**
```bash
curl http://localhost:8000/api/users/me \
  -H "Authorization: Bearer <your_token>"
```

### 使用Python测试
运行测试脚本：
```bash
python test_api.py
```

## 常见问题

### 1. 端口被占用
如果8000端口被占用，可以修改 `server.py` 文件中的端口号：
```python
def run_server(port=8000):  # 修改这里的端口号
```

### 2. 数据库文件位置
数据库文件位于：`backend/database/users.db`

### 3. 重置数据库
删除 `backend/database/users.db` 文件，重启服务器会自动创建新的数据库。

### 4. 前端无法连接后端
确保：
1. 后端服务器正在运行
2. 前端页面中的API地址正确（默认：http://localhost:8000）
3. 没有防火墙阻止连接

### 5. 跨域问题
前端页面如果直接通过文件协议打开（file://），可能会遇到跨域问题。建议：
1. 通过HTTP访问：http://localhost:8000
2. 或使用本地HTTP服务器：
```bash
cd frontend
python -m http.server 8080
```
然后访问：http://localhost:8080

## 安全注意事项

1. **生产环境：**
   - 不要使用默认配置
   - 启用HTTPS
   - 使用更强的密码哈希算法
   - 限制请求频率

2. **密码安全：**
   - 使用强密码（至少8位，包含大小写字母、数字、特殊字符）
   - 不要重复使用密码
   - 定期更换密码

3. **会话安全：**
   - 不要分享token
   - 退出时清除token
   - 定期更换token

## 扩展开发

### 添加新API接口
1. 在 `server.py` 的 `RESTfulAPIHandler` 类中添加新的方法
2. 实现对应的业务逻辑
3. 更新前端页面调用新接口

### 添加数据库表
1. 在 `AuthHandler.init_database()` 方法中添加创建表的SQL
2. 创建对应的数据操作函数

### 修改前端样式
1. 编辑 `frontend/index.html` 中的CSS样式
2. 或使用 `backend/static/style.css` 文件

## 性能优化建议

1. **数据库优化：**
   - 为常用查询字段添加索引
   - 使用连接池
   - 定期清理过期会话

2. **服务器优化：**
   - 启用Gzip压缩
   - 添加缓存头
   - 使用多线程/多进程

3. **前端优化：**
   - 压缩静态资源
   - 使用CDN
   - 启用浏览器缓存

## 故障排除

### 查看日志
后端服务器会在控制台输出访问日志，包括：
- 请求时间
- 客户端IP
- 请求方法
- 请求路径
- 状态码

### 调试模式
可以在 `server.py` 中添加调试代码：
```python
import traceback
try:
    # 你的代码
except Exception as e:
    print(traceback.format_exc())
```

### 网络检查
```bash
# 检查端口是否监听
netstat -an | findstr :8000  # Windows
netstat -tlnp | grep :8000   # Linux/Mac

# 测试连接
curl http://localhost:8000/api/health
```

## 技术支持

如果遇到问题：
1. 查看控制台错误信息
2. 检查日志输出
3. 确保Python版本为3.8+
4. 检查文件权限

如需进一步帮助，请提供：
- Python版本
- 操作系统
- 错误信息
- 复现步骤