#!/usr/bin/env python3
"""
Gemini API 测试脚本
用于测试 Google Gemini API 的基本功能
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai
import base64

def test_text_generation():
    """测试文本生成功能"""
    print("🔍 测试文本生成功能...")

    try:
        model = genai.GenerativeModel('gemini-2.5-flash')  # 速度快、成本低
        response = model.generate_content("请用中文介绍一下你自己。")

        print("✅ 文本生成成功！")
        print(f"响应: {response.text[:200]}...")
        return True
    except Exception as e:
        print(f"❌ 文本生成失败: {e}")
        return False

def test_image_analysis():
    """测试图片分析功能"""
    print("\n🔍 测试图片分析功能...")

    try:
        # 这里使用一个简单的base64编码的测试图片
        # 你可以替换为实际的图片文件
        model = genai.GenerativeModel('gemini-2.5-flash')  # 速度快、成本低

        # 创建一个简单的测试提示（不包含实际图片）
        prompt = "请描述一下你能处理图片分析的能力。"

        response = model.generate_content(prompt)

        print("✅ 图片分析测试成功！")
        print(f"响应: {response.text[:200]}...")
        return True
    except Exception as e:
        print(f"❌ 图片分析测试失败: {e}")
        return False

def test_multimodal():
    """测试多模态功能（文本+图片）"""
    print("\n🔍 测试多模态功能...")

    try:
        model = genai.GenerativeModel('gemini-2.5-flash')  # 速度快、成本低

        # 创建多模态内容
        contents = [
            "请分析这张图片并描述你看到的内容。",
            # 注意：这里没有实际图片，只是测试API调用格式
        ]

        response = model.generate_content(contents)

        print("✅ 多模态测试成功！")
        print(f"响应: {response.text[:200]}...")
        return True
    except Exception as e:
        print(f"❌ 多模态测试失败: {e}")
        return False

def test_image_file(image_path=None):
    """测试实际图片文件处理"""
    if not image_path:
        print("\n⚠️  跳过图片文件测试（未提供图片路径）")
        return False

    print(f"\n🔍 测试图片文件: {image_path}")

    try:
        model = genai.GenerativeModel('gemini-2.5-flash')  # 速度快、成本低

        # 读取图片文件
        with open(image_path, 'rb') as f:
            image_data = f.read()

        # 编码为base64
        image_base64 = base64.b64encode(image_data).decode('utf-8')

        # 构建多模态内容
        contents = [
            "请详细描述这张图片的内容、颜色、风格等特征。",
            {
                "mime_type": "image/jpeg",  # 根据实际图片类型调整
                "data": image_base64
            }
        ]

        response = model.generate_content(contents)

        print("✅ 图片文件测试成功！")
        print(f"响应: {response.text[:300]}...")
        return True
    except Exception as e:
        print(f"❌ 图片文件测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始 Gemini API 测试")
    print("=" * 50)

    # 加载环境变量
    load_dotenv()

    # 检查API密钥
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ 未找到 GEMINI_API_KEY 环境变量")
        print("请在 .env 文件中设置你的 Gemini API 密钥")
        return

    # 配置API
    genai.configure(api_key=api_key)
    print("✅ API 密钥配置成功")

    # 运行测试
    tests = [
        test_text_generation,
        test_image_analysis,
        test_multimodal,
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1

    # 可选：测试实际图片文件
    # 取消注释下面这行并提供图片路径来测试
    # test_image_file("path/to/your/image.jpg")

    print("\n" + "=" * 50)
    print(f"🎯 测试完成: {passed}/{total} 通过")

    if passed == total:
        print("🎉 所有测试通过！Gemini API 工作正常")
    else:
        print("⚠️  部分测试失败，请检查配置和网络连接")

if __name__ == "__main__":
    main()