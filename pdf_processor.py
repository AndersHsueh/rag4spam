
# from langchain.document_loaders import PyPDFLoader  # Old Method, delete.
from langchain_community.document_loaders import PyPDFLoader  # 新的导入方式
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os

def load_pdfs_from_folder(folder_path):
    """从文件夹加载所有PDF并提取文本"""
    documents = []
    
    # 遍历文件夹中的所有文件
    for filename in os.listdir(folder_path):
        if filename.endswith('.pdf'):
            file_path = os.path.join(folder_path, filename)
            print(f"处理文件: {file_path}")
            
            # 加载PDF
            loader = PyPDFLoader(file_path)
            pages = loader.load_and_split()  # 按页分割
            documents.extend(pages)
    
    return documents

def split_documents(documents, chunk_size=1000, chunk_overlap=200):
    """将文档分割成适合嵌入的小块"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len
    )
    return text_splitter.split_documents(documents)

# 使用示例
if __name__ == "__main__":
    from config import config
    
    # 从配置文件获取PDF路径
    pdf_paths = config.get_pdf_paths()
    
    if not pdf_paths:
        print("❌ 配置文件中没有有效的PDF路径")
        exit(1)
    
    all_docs = []
    for pdf_folder in pdf_paths:
        print(f"处理路径: {pdf_folder}")
        docs = load_pdfs_from_folder(pdf_folder)
        all_docs.extend(docs)
    
    if all_docs:
        vector_config = config.get_vector_db_config()
        chunk_size = vector_config.get("chunk_size", 1000)
        chunk_overlap = vector_config.get("chunk_overlap", 200)
        
        split_docs = split_documents(all_docs, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        print(f"处理完成，共分割为 {len(split_docs)} 个文本块")
    else:
        print("未找到任何PDF文档")
