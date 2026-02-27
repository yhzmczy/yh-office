# RESTful API 文档

## 概述
基于原生Python 3.8实现的RESTful API，支持用户注册、登录和认证。

## API端点

### 1. 用户注册
**POST** `/api/register`

**请求体:**
```json
{
  "username": "string",
  "email": "string",
  "password": "string"
}
```

**响应:**
- 成功 (201):
```json
{
  "message": "注册成功",
  "user_id": 1
}
```

- 失败 (400):
```json
{
  "error": "错误信息"
}
```

### 2. 用户登录
**POST** `/api/login`

**请求体:**
```json
{
  "username": "string",
  "password": "string"
}
```

**响应:**
- 成功 (200):
```json
{
  "message": "登录成功",
  "token": "session_token",
  "token_type": "Bearer"
}
```

- 失败 (401):
```json
{
  "error": "用户名或密码错误"
}
```

### 3. 获取当前用户信息
**GET** `/api/users/me`

**请求头:**
```
Authorization: Bearer <session_token>
```

**响应:**
- 成功 (200):
```json
{
  "id": 1,
  "username": "string",
  "email": "string",
  "created_at": "timestamp",
  "last_login": "timestamp"
}
```

- 失败 (401):
```json
{
  "error": "未授权"
}
```

### 4. 健康检查
**GET** `/api/health`

**响应:**
```json
{
  "status": "ok",
  "timestamp": 1234567890
}
```

## 认证方式
使用Bearer Token认证，登录后获取的token需要在后续请求的Authorization头中携带。

## 错误码
- 200: 成功
- 201: 创建成功
- 400: 请求错误
- 401: 未授权
- 404: 接口不存在
- 405: 方法不允许