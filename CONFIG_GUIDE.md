# 配置文件说明

## rag4spam-config.json 配置文件

这个配置文件包含了Ford汽车知识库RAG系统的所有设置。

### 📋 配置结构

#### 项目信息 (project)
```json
{
  "name": "项目名称",
  "version": "版本号", 
  "description": "项目描述"
}
```

#### LLM设置 (llm)
```json
{
  "provider": "lm_studio",           // LLM提供商
  "base_url": "http://localhost:1234/v1",  // LM Studio地址
  "api_key": "not_needed",           // API密钥（本地不需要）
  "model_name": "openai/gpt-oss-20b", // 模型名称
  "temperature": 0.1,                // 温度参数（0-1）
  "max_tokens": 16384,               // 最大token数
  "timeout": 30                      // 连接超时（秒）
}
```

#### 嵌入模型设置 (embeddings)
```json
{
  "provider": "huggingface",         // 嵌入模型提供商
  "model_name": "sentence-transformers/all-MiniLM-L6-v2", // 模型名称
  "device": "cpu",                   // 设备：cpu 或 cuda
  "normalize_embeddings": true       // 是否归一化向量
}
```

#### 向量数据库设置 (vector_database)
```json
{
  "provider": "chroma",              // 向量数据库类型
  "persist_directory": "./chroma_db", // 存储目录
  "collection_name": "ford_documents", // 集合名称
  "chunk_size": 1000,                // 文档分块大小
  "chunk_overlap": 200               // 分块重叠大小
}
```

#### PDF源设置 (pdf_sources)
```json
[
  {
    "name": "Ford乘用车",            // 源名称
    "path": "./Cars",               // PDF文件夹路径
    "description": "Ford乘用车系列PDF文档", // 描述
    "enabled": true                 // 是否启用
  },
  {
    "name": "Ford商用车",
    "path": "./Vans&Pickups", 
    "description": "Ford货车和皮卡系列PDF文档",
    "enabled": true
  }
]
```

#### 检索设置 (retrieval)
```json
{
  "search_type": "similarity",      // 搜索类型
  "k": 3,                          // 返回文档数量
  "score_threshold": 0.5           // 相似度阈值
}
```

#### UI设置 (ui)
```json
{
  "language": "zh-cn",                  // 界面语言
  "show_thinking_process": true,        // 显示思考过程
  "show_source_documents": true,        // 显示源文档
  "max_thinking_box_width": 70         // 思考框最大宽度
}
```

### 🔧 自定义配置

#### 1. 修改LLM提供商
如果使用其他LLM服务（如Ollama、OpenAI等）：

```json
{
  "llm": {
    "provider": "ollama",
    "base_url": "http://localhost:11434/v1",
    "model_name": "llama2",
    "temperature": 0.2
  }
}
```

#### 2. 添加新的PDF源
```json
{
  "pdf_sources": [
    {
      "name": "新车型资料",
      "path": "./NewModels",
      "description": "最新车型PDF文档",
      "enabled": true
    }
  ]
}
```

#### 3. 调整性能设置

**GPU加速嵌入**：
```json
{
  "embeddings": {
    "device": "cuda"
  }
}
```

**调整分块大小**：
```json
{
  "vector_database": {
    "chunk_size": 1500,    // 更大的块适合长文档
    "chunk_overlap": 300
  }
}
```

#### 4. 禁用UI功能
```json
{
  "ui": {
    "show_thinking_process": false,  // 不显示思考过程
    "show_source_documents": false   // 不显示源文档
  }
}
```

### ⚠️ 重要提示

1. **路径设置**：确保PDF路径存在且包含PDF文件
2. **LLM连接**：确保LM Studio已启动且模型已加载
3. **设备选择**：如无GPU，保持`device: "cpu"`
4. **备份配置**：修改前建议备份原配置文件

### 🚀 配置验证

运行以下命令验证配置：
```bash
python config.py          # 验证配置文件
python system_check.py    # 完整系统检查
```
