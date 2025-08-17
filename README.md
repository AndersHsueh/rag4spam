要为本地运行的 LM Studio (GPT-OSS:20B) 构建基于 PDF 的 RAG (检索增强生成) 系统，需要完成以下步骤，我会提供具体操作和代码示例：

### 整体流程
1. 准备环境与工具
2. 处理 PDF 文件（提取文本）
3. 文本分割与嵌入
4. 构建向量数据库
5. 实现检索功能
6. 与 LM Studio 集成

---

### 步骤 1：准备环境
首先安装必要的 Python 库：
```bash
# 创建并激活虚拟环境（如之前创建的）
myenv\Scripts\activate.bat  # CMD中
# 或
.\myenv\Scripts\Activate.ps1  # PowerShell中

# 安装所需库
pip install langchain pypdf sentence-transformers chromadb requests
```

---

### 步骤 2：处理 PDF 文件
创建一个脚本提取 PDF 中的文本：





---

### 步骤 3：构建向量数据库
使用 Chroma 作为本地向量数据库存储嵌入向量：



---

### 步骤 4：与 LM Studio 集成
LM Studio 提供本地 API 服务，需要先在软件中启用：
1. 打开 LM Studio
2. 进入 "Server" 标签
3. 启动服务器（默认地址：http://localhost:1234/v1）

然后编写 RAG 问答逻辑：




---

### 完整操作流程
1. **准备PDF文件**：
   - 创建一个文件夹（如 `pdf_knowledge`）
   - 将所有PDF文件放入该文件夹

2. **执行步骤**：
   ```bash
   # 1. 处理PDF并创建向量数据库
   python vector_db.py
   
   # 2. 启动LM Studio并确保服务器已运行
   # 3. 运行问答系统
   python rag_qa.py
   ```

---

### 优化建议
1. **模型选择**：
   - 如果内存足够，可使用更大的嵌入模型（如 `all-mpnet-base-v2`）
   - 调整 `chunk_size`（建议500-2000，根据PDF内容复杂度）

2. **性能优化**：
   - 对于大量PDF（>100个），考虑分批处理
   - 若有GPU，将 `device` 改为 `cuda` 加速嵌入生成

3. **提示词优化**：
   - 可自定义 `chain_type_kwargs` 调整提示词模板，例如：
     ```python
     from langchain.prompts import PromptTemplate
     
     prompt_template = """使用以下上下文来回答问题。如果不知道答案，就说不知道，不要编造。
     
     上下文: {context}
     
     问题: {question}
     回答:"""
     PROMPT = PromptTemplate(
         template=prompt_template, input_variables=["context", "question"]
     )
     
     # 在创建链时使用
     qa_chain = RetrievalQA.from_chain_type(
         llm=llm,
         chain_type="stuff",
         retriever=retriever,
         chain_type_kwargs={"prompt": PROMPT}
     )
     ```

通过以上步骤，你可以构建一个完全本地运行的基于PDF知识库的RAG系统，与LM Studio中的GPT-OSS:20B模型协同工作。