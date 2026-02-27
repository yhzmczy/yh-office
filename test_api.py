#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API测试脚本
"""

import requests
import json

API_BASE_URL = 'http://localhost:8000'

def test_health():
    """测试健康检查接口"""
    print("=== 测试健康检查接口 ===")
    try:
        response = requests.get(f'{API_BASE_URL}/api/health')
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"错误: {e}")
        return False

def test_register():
    """测试注册接口"""
    print("\n=== 测试注册接口 ===")
    try:
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'password123'
        }
        response = requests.post(f'{API_BASE_URL}/api/register', json=data)
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
        return response.status_code in [201, 400]  # 201成功，400可能是已存在
    except Exception as e:
        print(f"错误: {e}")
        return False

def test_login():
    """测试登录接口"""
    print("\n=== 测试登录接口 ===")
    try:
        # 测试1: 使用前端发送的字段名 'username'
        data1 = {
            'username': 'testuser',
            'password': 'password123'
        }
        response1 = requests.post(f'{API_BASE_URL}/api/login', json=data1)
        print(f"测试1 (使用'username'字段):")
        print(f"状态码: {response1.status_code}")
        print(f"响应: {response1.json()}")
        
        # 测试2: 使用后端期望的字段名 'username_or_email'
        data2 = {
            'username_or_email': 'testuser',
            'password': 'password123'
        }
        response2 = requests.post(f'{API_BASE_URL}/api/login', json=data2)
        print(f"\n测试2 (使用'username_or_email'字段):")
        print(f"状态码: {response2.status_code}")
        print(f"响应: {response2.json()}")
        
        return response1.status_code == 200 or response2.status_code == 200
    except Exception as e:
        print(f"错误: {e}")
        return False

def test_get_user_info(token):
    """测试获取用户信息接口"""
    print("\n=== 测试获取用户信息接口 ===")
    try:
        headers = {
            'Authorization': f'Bearer {token}'
        }
        response = requests.get(f'{API_BASE_URL}/api/users/me', headers=headers)
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"错误: {e}")
        return False

def main():
    """主测试函数"""
    print("开始API测试...")
    
    # 测试健康检查
    health_ok = test_health()
    
    # 测试注册
    register_ok = test_register()
    
    # 测试登录
    login_ok = test_login()
    
    # 如果登录成功，测试获取用户信息
    user_info_ok = False
    if login_ok:
        # 尝试获取token
        try:
            data = {
                'username': 'testuser',
                'password': 'password123'
            }
            response = requests.post(f'{API_BASE_URL}/api/login', json=data)
            if response.status_code == 200:
                token = response.json().get('token')
                if token:
                    user_info_ok = test_get_user_info(token)
        except Exception as e:
            print(f"获取token失败: {e}")
    
    print("\n=== 测试结果 ===")
    print(f"健康检查: {'通过' if health_ok else '失败'}")
    print(f"注册接口: {'通过' if register_ok else '失败'}")
    print(f"登录接口: {'通过' if login_ok else '失败'}")
    print(f"获取用户信息: {'通过' if user_info_ok else '失败'}")
    
    if all([health_ok, register_ok, login_ok, user_info_ok]):
        print("\n✅ 所有API测试通过！")
    else:
        print("\n❌ 部分API测试失败，需要检查")

if __name__ == "__main__":
    main()
