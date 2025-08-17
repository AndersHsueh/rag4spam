# 项目Git配置说明

## .gitignore 文件说明

本项目的 `.gitignore` 文件配置用于排除以下文件和目录：

### 🐍 Python相关
- `__pycache__/` - Python字节码缓存
- `*.pyc, *.pyo` - 编译的Python文件
- `venv/` - 虚拟环境（重要！）
- `*.egg-info/` - Python包信息

### 🗃️ 向量数据库
- `chroma_db/*.sqlite3` - 数据库文件
- `chroma_db/*/` - 数据库子目录
- 保留 `chroma_db/.gitkeep` - 维持目录结构

### 💻 操作系统
- `.DS_Store` - macOS系统文件
- `Thumbs.db` - Windows缩略图
- `*~` - 临时文件

### 🔐 敏感信息
- `.env` - 环境变量文件
- `secrets.json` - 密钥文件
- `config.json` - 配置文件

### 📝 开发工具
- `.vscode/` - VS Code配置
- `.idea/` - IntelliJ IDEA配置
- `*.log` - 日志文件

## 重要说明

✅ **包含在版本控制中的文件**：
- 源代码 (`.py` 文件)
- 项目文档 (`README.md` 等)
- 依赖清单 (`requirements.txt`)
- PDF文档（知识库源文件）
- 配置模板

❌ **排除在版本控制外的文件**：
- 虚拟环境 (`venv/`)
- 数据库文件 (`chroma_db/*.sqlite3`)
- 缓存文件 (`__pycache__/`)
- 系统文件 (`.DS_Store`)
- 敏感配置

## 初始化新项目

如果克隆此项目到新环境：

```bash
# 1. 克隆项目
git clone <repository-url>
cd rag4spam

# 2. 创建虚拟环境
python -m venv venv
source venv/bin/activate  # macOS/Linux
# 或 venv\Scripts\activate  # Windows

# 3. 安装依赖
pip install -r requirements.txt

# 4. 创建向量数据库
python vector_db.py

# 5. 运行系统
python run_rag.py
```

这样配置确保了代码可以在不同环境间轻松共享，同时保护了本地数据和敏感信息。
