
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from pdf_processor import load_pdfs_from_folder, split_documents
from config import config
import os

# 从配置文件读取路径
vector_config = config.get_vector_db_config()
PERSIST_DIRECTORY = vector_config.get("persist_directory", "./chroma_db")

# 初始化本地嵌入模型（使用配置文件中的设置）
def get_local_embeddings():
    embeddings_config = config.get_embeddings_config()
    return HuggingFaceEmbeddings(
        model_name=embeddings_config.get("model_name", "sentence-transformers/all-MiniLM-L6-v2"),
        model_kwargs={'device': embeddings_config.get("device", "mps")},
        encode_kwargs={'normalize_embeddings': embeddings_config.get("normalize_embeddings", True)}
    )

def create_vector_db():
    # 1. 从配置文件获取PDF路径并加载文档
    pdf_sources = config.get_pdf_sources()
    vector_config = config.get_vector_db_config()
    
    if not pdf_sources:
        print("❌ 配置文件中没有找到有效的PDF源")
        return
    
    all_documents = []
    
    for source in pdf_sources:
        pdf_folder = source.get("path")
        source_name = source.get("name", "Unknown")
        
        if not pdf_folder or not os.path.exists(pdf_folder):
            print(f"⚠️ 跳过无效路径: {pdf_folder} ({source_name})")
            continue
            
        print(f"📂 从 {pdf_folder} 加载PDF文件 ({source_name})...")
        documents = load_pdfs_from_folder(pdf_folder)
        
        if documents:
            print(f"✅ 成功加载 {len(documents)} 个文档页面")
            all_documents.extend(documents)
        else:
            print(f"⚠️ {pdf_folder} 中未找到PDF文件")
    
    if not all_documents:
        print("❌ 未找到任何PDF文档，请检查配置文件中的路径")
        return
    
    # 2. 分割文档
    chunk_size = vector_config.get("chunk_size", 1000)
    chunk_overlap = vector_config.get("chunk_overlap", 200)
    
    split_docs = split_documents(all_documents, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    print(f"📄 文档分割完成，共 {len(split_docs)} 个文本块 (chunk_size={chunk_size}, overlap={chunk_overlap})")

    # 2. 初始化本地嵌入模型
    print("连接本地嵌入模型...")
    embeddings = get_local_embeddings()

    # 3. 创建并持久化向量数据库
    print("创建向量数据库并存储嵌入...")
    db = Chroma.from_documents(
        documents=split_docs,
        embedding=embeddings,
        persist_directory=PERSIST_DIRECTORY
    )
    
    # 在Chroma 0.4.x+中，文档会自动持久化
    print(f"向量数据库已保存到 {PERSIST_DIRECTORY}")
    print(f"数据库包含 {db._collection.count()} 个嵌入向量")

def load_vector_db():
    """加载已保存的向量数据库"""
    if not os.path.exists(PERSIST_DIRECTORY):
        raise ValueError(f"向量数据库不存在: {PERSIST_DIRECTORY}，请先运行 create_vector_db()")
    
    embeddings = get_local_embeddings()
    
    try:
        # 尝试加载现有数据库，不指定collection_name让ChromaDB自动处理
        db = Chroma(
            persist_directory=PERSIST_DIRECTORY,
            embedding_function=embeddings
        )
        
        # 测试数据库连接
        try:
            count = db._collection.count()
            print(f"✅ 成功加载向量数据库，包含 {count} 个文档")
            return db
        except:
            # 如果计数失败，可能是空数据库，返回但给出警告
            print("⚠️ 向量数据库为空或无法访问，可能需要重新创建")
            return db
        
    except Exception as e:
        print(f"❌ 加载向量数据库失败: {e}")
        raise ValueError(f"无法加载向量数据库: {e}，请删除 {PERSIST_DIRECTORY} 目录并重新运行 vector_db.py")

if __name__ == "__main__":
    # 确保输出目录存在
    os.makedirs(PERSIST_DIRECTORY, exist_ok=True)
    create_vector_db()
    