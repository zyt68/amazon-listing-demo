# Amazon Listing Generator

使用Google Gemini AI根据产品图片自动生成Amazon商品listing的Flask应用。

## ✨ 新功能特性

- 🖼️ **拖拽上传**：支持拖拽文件到上传区域
- 👁️ **图片预览**：上传后实时预览图片，支持删除
- 📊 **进度指示器**：生成过程中显示进度条
- 💾 **历史记录**：保存最近10次生成结果
- 📤 **结果导出**：支持导出为JSON格式
- 📋 **一键复制**：复制生成的文本内容
- 📱 **响应式设计**：适配移动设备
- 🔒 **安全验证**：图片格式、大小验证
- 🗜️ **智能压缩**：自动压缩大图片以提高性能

## 🚀 核心功能

- 上传产品图片（支持JPEG/PNG/WebP/GIF）
- 使用AI分析图片并生成商品标题、要点和描述
- 基于Flask的现代化Web界面
- 支持多张图片上传（最多5张）
- 智能图片压缩和优化

## 📋 输出格式

生成的Amazon listing包含：

- **标题**：吸引人的产品标题（≤200字符）
- **要点**：5个关键卖点（Bullet points）
- **描述**：详细的产品描述（≤2000字符）
- **关键词**：SEO优化关键词
- **分类**：建议的Amazon分类

## 🛠️ 安装步骤

1. 克隆项目：

```bash
git clone <repository-url>
cd amazon-listing-demo
```

2. 安装依赖：

```bash
pip install -r requirements.txt
```

3. 配置环境变量：

```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 Gemini API 密钥
```

4. 运行应用：

```bash
python app.py
```

5. 打开浏览器访问 `http://localhost:5000`

## 🔑 API密钥获取

1. 访问 [Google AI Studio](https://makersuite.google.com/app/apikey)
2. 创建新的API密钥
3. 将密钥填入 `.env` 文件中的 `GEMINI_API_KEY`

## 📁 项目结构

```
amazon-listing-demo/
├── app.py                 # 主应用文件
├── test_gemini.py         # API测试脚本
├── requirements.txt       # Python依赖
├── .env.example          # 环境变量模板
├── README.md             # 项目文档
├── uploads/              # 上传文件目录（自动创建）
├── static/
│   └── style.css         # CSS样式文件
└── templates/
    └── index.html        # 主页面模板
```

## 🎯 使用说明

1. **上传图片**：
   - 拖拽图片到上传区域，或点击选择文件
   - 支持多选，最多5张图片
   - 每张图片最大5MB

2. **预览和管理**：
   - 上传后可预览缩略图
   - 点击 × 按钮删除不需要的图片

3. **生成Listing**：
   - 点击"Generate Listing"按钮
   - 等待AI处理完成（显示进度条）

4. **查看结果**：
   - 在Result标签页查看生成的listing
   - 使用Export JSON导出完整数据
   - 使用Copy Text复制文本内容

5. **历史记录**：
   - 在History标签页查看过往生成结果
   - 点击历史项目可重新加载
   - 可清空所有历史记录

## 🔧 技术栈

- **后端**：Flask 3.0 + Python 3.8+
- **AI**：Google Gemini 1.5 Pro
- **图片处理**：Pillow (PIL)
- **前端**：HTML5 + CSS3 + JavaScript (ES6+)
- **存储**：Session-based历史记录

## 🔒 安全特性

- 文件类型验证（仅允许图片格式）
- 文件大小限制（5MB/张）
- 图片格式验证（防止伪装文件）
- 输入数据清理
- Session管理

## 🚦 系统要求

- Python 3.8 或更高版本
- 有效的Google Gemini API密钥
- 现代浏览器（支持ES6+和Fetch API）

## 🐛 故障排除

### 常见问题

1. **API密钥错误**：
   - 检查 `.env` 文件中的 `GEMINI_API_KEY`
   - 确认API密钥有效且有足够配额

2. **图片上传失败**：
   - 检查文件格式（支持JPEG/PNG/WebP/GIF）
   - 确认文件大小不超过5MB

3. **生成失败**：
   - 检查网络连接
   - 查看控制台错误信息
   - 尝试重新上传图片

### 调试模式

运行时会显示详细的错误信息：

```bash
python app.py  # 自动启用debug模式
```

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License
