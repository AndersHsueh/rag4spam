# Ford汽车知识库RAG系统

基于Ford汽车PDF文档的检索增强生成(RAG)问答系统，支持中英文智能问答。

## 🚀 系统特性

- **本地部署**: 完全本地运行，无需云服务
- **智能问答**: 基于Ford汽车文档的精准回答
- **多语言支持**: 支持中英文问答
- **文档溯源**: 提供答案来源文档引用
- **LM Studio集成**: 与本地LLM无缝配合

## 📁 项目结构

```
rag4spam/
├── pdf_processor.py      # PDF文档处理器
├── vector_db.py         # 向量数据库管理
├── rag_qa.py           # RAG问答核心逻辑
├── run_rag.py          # 交互式问答界面
├── system_check.py     # 系统诊断工具
├── requirements.txt    # Python依赖包
├── Cars/              # Ford乘用车PDF文档
├── Vans&Pickups/      # Ford商用车PDF文档
└── chroma_db/         # 向量数据库存储
```

## 🛠️ 安装与配置

### 1. 环境准备

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

### 2. LM Studio设置

1. 下载并启动 [LM Studio](https://lmstudio.ai/)
2. 下载适合的模型（推荐GPT-OSS:20B或类似模型）
3. 在"Server"标签页启动服务器（默认地址：http://localhost:1234）

### 3. 创建向量数据库

```bash
python vector_db.py
```

## 🎯 使用方法

### 快速开始

```bash
# 运行系统检查
python system_check.py

# 启动交互式问答
python run_rag.py
```

### 示例问题

- "Ford有哪些电动车型？"
- "Mustang Mach-E的续航里程是多少？"
- "新款福特Ranger有什么特点？"
- "What electric vehicles does Ford offer?"
- "Tell me about Ford Puma specifications"

## 🔧 技术架构

### 核心组件

1. **文档处理** (`pdf_processor.py`)
   - 使用PyPDF加载PDF文档
   - 递归文本分割，优化检索效果

2. **向量数据库** (`vector_db.py`)
   - HuggingFace嵌入模型 (all-MiniLM-L6-v2)
   - Chroma向量数据库存储
   - 支持持久化和增量更新

3. **RAG问答** (`rag_qa.py`)
   - LangChain检索增强生成链
   - LM Studio OpenAI兼容API
   - 文档溯源和相关性评分

### 系统流程

```
用户问题 → 语义检索 → 向量数据库 → 相关文档 → LM Studio → 生成回答
```

## 📊 系统状态

系统已包含：
- **26个PDF文档** (12个乘用车 + 14个商用车)
- **1226个向量嵌入** 
- **支持的模型**: GPT-OSS:20B, Qwen3-4B等

## 🔍 故障排除

### 常见问题

1. **向量数据库错误**
   ```bash
   python vector_db.py  # 重新创建数据库
   ```

2. **LM Studio连接失败**
   - 确保LM Studio已启动
   - 检查服务器地址：http://localhost:1234
   - 验证模型已加载

3. **依赖包问题**
   ```bash
   pip install -r requirements.txt  # 重新安装依赖
   ```

### 诊断工具

```bash
python system_check.py  # 运行完整系统检查
```

## 🚀 性能优化

### 硬件建议
- **内存**: 8GB+ (推荐16GB)
- **存储**: 10GB可用空间
- **GPU**: 可选，支持CUDA加速

### 优化选项
- 调整`chunk_size`参数优化检索
- 使用更大的嵌入模型提升精度
- 配置GPU加速嵌入生成

## 📝 更新日志

### v1.0 (当前版本)
- ✅ 完整的RAG系统实现
- ✅ LM Studio集成
- ✅ 中英文支持
- ✅ 交互式问答界面
- ✅ 系统诊断工具

## 📄 许可证

本项目仅供学习和研究使用。

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**准备好开始了吗？** 运行 `python run_rag.py` 开始与Ford汽车知识库对话！
