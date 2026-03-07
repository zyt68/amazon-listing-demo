from flask import Flask, request, jsonify, render_template, session
import google.genai as genai
from google.genai import types
import os
from dotenv import load_dotenv
import json
import uuid
from datetime import datetime
import mimetypes

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
load_dotenv()

# 配置上传文件夹
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# 配置 Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    client = genai.Client(api_key=api_key)
    model = 'gemini-2.5-flash'  # 速度快、成本低
else:
    client = None
    model = None
    print("⚠️  未配置 GEMINI_API_KEY，AI功能将被禁用")

# --- debug: inspect Part class ---
try:
    import inspect
    from google.genai import types
    print('DEBUG: Part members ->', dir(types.Part))
    print('DEBUG: Part doc ->', inspect.getdoc(types.Part))
except Exception as _:
    pass


def validate_image(file):
    """验证上传的图片文件"""
    if not file or not file.filename:
        return False, "No file provided"

    # 检查文件类型
    allowed_types = {'image/jpeg', 'image/png', 'image/webp', 'image/gif'}
    if file.mimetype not in allowed_types:
        return False, f"Unsupported file type: {file.mimetype}"

    # 检查文件大小 (限制为5MB)
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)
    if size > 5 * 1024 * 1024:
        return False, "File too large (max 5MB)"

    # 验证图片格式通过文件扩展名
    file_ext = os.path.splitext(file.filename)[1].lower()
    allowed_exts = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}
    if file_ext not in allowed_exts:
        return False, f"Invalid image format: {file_ext}"

    return True, None

def compress_image(image_data, max_size=(800, 800)):
    """压缩图片以提高API响应速度"""
    try:
        from PIL import Image
        import io

        # 打开图片
        img = Image.open(io.BytesIO(image_data))

        # 转换为RGB模式（如果需要）
        if img.mode not in ('RGB', 'RGBA'):
            img = img.convert('RGB')

        # 压缩图片
        img.thumbnail(max_size, Image.Resampling.LANCZOS)

        # 保存到内存
        output = io.BytesIO()
        img.save(output, format='JPEG', quality=85)
        return output.getvalue()
    except Exception as e:
        print(f"Image compression failed: {e}")
        return image_data

def save_to_history(result_data):
    """保存生成结果到历史记录"""
    if 'history' not in session:
        session['history'] = []

    # 添加时间戳和ID
    result_entry = {
        'id': str(uuid.uuid4()),
        'timestamp': datetime.now().isoformat(),
        'data': result_data
    }

    # 保持最近10条记录
    session['history'].append(result_entry)
    if len(session['history']) > 10:
        session['history'] = session['history'][-10:]

    session.modified = True

# 测试 API 连接（可选）
if client:
    try:
        test_response = client.models.generate_content(
            model=model,
            contents="Hello, are you ready?"
        )
        print("API 连接成功:", test_response.text[:50])
    except Exception as e:
        print("API 测试失败:", e)
else:
    print("⚠️  未配置 GEMINI_API_KEY，跳过API测试")

# --- 路由 ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    if not client:
        return jsonify({"error": "AI service not configured. Please set GEMINI_API_KEY in .env file"}), 500

    if 'images' not in request.files:
        return jsonify({"error": "No images uploaded"}), 400

    image_files = request.files.getlist('images')

    # 验证图片文件
    validated_images = []
    for img_file in image_files:
        if img_file.filename:
            is_valid, error_msg = validate_image(img_file)
            if not is_valid:
                return jsonify({"error": f"Image validation failed: {error_msg}"}), 400
            validated_images.append(img_file)

    if not validated_images:
        return jsonify({"error": "No valid images provided"}), 400

    try:
        # 构建多模态内容
        contents = []

        # 添加文本提示词
        prompt = """
        You are an Amazon listing expert. Analyze the product images and generate a compelling listing.
        Output JSON with the following structure:
        {
            "title": "Product title (max 200 characters)",
            "bullets": ["Bullet point 1", "Bullet point 2", "Bullet point 3", "Bullet point 4", "Bullet point 5"],
            "description": "Detailed product description (max 2000 characters)",
            "keywords": ["keyword1", "keyword2", "keyword3"],
            "category": "Suggested Amazon category"
        }
        """
        # 添加文本作为一个 Part（也可以直接传字符串）
        contents.append(types.Part.from_text(text=prompt))

        # 处理图片
        for img_file in validated_images:
            # 读取图片数据
            img_data = img_file.read()

            # 压缩图片
            compressed_data = compress_image(img_data)

            # 创建图片部分（直接使用 bytes）
            image_part = types.Part.from_bytes(
                data=compressed_data,
                mime_type=img_file.mimetype or "image/jpeg",
            )
            contents.append(image_part)

        # 调用 API
        response = client.models.generate_content(
            model=model,
            contents=contents
        )

        # 解析响应
        try:
            # 尝试直接解析 JSON
            result = json.loads(response.text)
        except json.JSONDecodeError:
            # 如果包含 markdown 代码块，清理后解析
            cleaned_text = response.text.strip()
            if cleaned_text.startswith('```json'):
                cleaned_text = cleaned_text[7:]
            if cleaned_text.endswith('```'):
                cleaned_text = cleaned_text[:-3]
            cleaned_text = cleaned_text.strip()

            try:
                result = json.loads(cleaned_text)
            except json.JSONDecodeError:
                return jsonify({"error": "Failed to parse AI response as JSON", "raw_response": response.text}), 500

        # 保存到历史记录
        save_to_history(result)

        return jsonify(result)

    except Exception as e:
        print("API Error:", str(e))
        return jsonify({"error": str(e)}), 500

@app.route('/history')
def get_history():
    """获取历史记录"""
    history = session.get('history', [])
    return jsonify(history)

@app.route('/export/<result_id>')
def export_result(result_id):
    """导出单个结果"""
    history = session.get('history', [])
    result = next((item for item in history if item['id'] == result_id), None)

    if not result:
        return jsonify({"error": "Result not found"}), 404

    # 返回JSON格式的结果
    return jsonify(result['data'])

@app.route('/clear_history', methods=['POST'])
def clear_history():
    """清空历史记录"""
    session['history'] = []
    session.modified = True
    return jsonify({"message": "History cleared successfully"})

if __name__ == '__main__':
    app.run(debug=True)