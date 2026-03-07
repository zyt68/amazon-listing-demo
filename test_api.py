#!/usr/bin/env python3
import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')

# 直接用 REST API 测试
url = f'https://generativelanguage.googleapis.com/v1beta/models?key={api_key}'

try:
    print('🔍 测试 Gemini API 连接...')
    response = requests.get(url, timeout=10)
    print(f'状态码: {response.status_code}')
    
    if response.status_code == 200:
        print('✅ API 访问成功！')
        data = response.json()
        print(f'可用模型数: {len(data.get("models", []))}')
        for model in data.get('models', [])[:3]:
            print(f'  - {model.get("name")}')
    else:
        print(f'❌ API 返回错误: {response.status_code}')
        print('响应内容:')
        print(response.text[:500])
        
except Exception as e:
    print(f'❌ 请求失败: {e}')
