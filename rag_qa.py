
from langchain_openai import OpenAI
from langchain.chains import RetrievalQA
from langchain_huggingface import HuggingFaceEmbeddings
from vector_db import load_vector_db
from config import config
import re


def create_qa_chain():
    """创建检索增强问答链"""
    # 加载向量数据库
    db = load_vector_db()
    
    # 从配置获取检索设置
    retrieval_config = config.get_retrieval_config()
    k = retrieval_config.get("k", 3)
    
    # 配置检索器
    retriever = db.as_retriever(search_kwargs={"k": k})
    
    # 从配置获取LLM设置
    llm_config = config.get_llm_config()
    
    try:
        # 尝试连接LM Studio作为LLM（使用配置文件中的设置）
        llm = OpenAI(
            base_url=llm_config.get("base_url", "http://localhost:1234/v1"),
            api_key=llm_config.get("api_key", "not_needed"),
            temperature=llm_config.get("temperature", 0.1),
            max_tokens=llm_config.get("max_tokens", 16384)
        )
        
        # 测试连接
        test_response = llm.invoke("测试")
        print(f"✅ 成功连接到 {llm_config.get('provider', 'LLM')} 服务器")
        
    except Exception as e:
        print(f"❌ 无法连接到LLM服务器: {e}")
        print("请确保：")
        print(f"1. LM Studio已启动并运行")
        print(f"2. 在LM Studio中启用了服务器（Server标签页）")
        print(f"3. 服务器地址为 {llm_config.get('base_url', 'http://localhost:1234')}")
        print(f"4. 模型 {llm_config.get('model_name', 'Unknown')} 已加载")
        print("\n如果没有LM Studio，请检查配置文件中的LLM设置。")
        return None
    
    # 创建RAG链
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",  # 将检索到的文档内容"填充"到提示中
        retriever=retriever,
        return_source_documents=True  # 返回用于回答的源文档
    )
    
    return qa_chain

def parse_response(response_text):
    """解析模型响应，分离思考过程和最终回答"""
    import re
    
    # 提取思考过程
    thinking_patterns = [
        r'<\|channel\|>analysis<\|message\|>(.*?)<\|end\|>',
        r'<\|thinking\|>(.*?)<\|/thinking\|>',
        r'<\|analysis\|>(.*?)<\|/analysis\|>'
    ]
    
    thinking = None
    for pattern in thinking_patterns:
        thinking_match = re.search(pattern, response_text, re.DOTALL | re.IGNORECASE)
        if thinking_match:
            thinking = thinking_match.group(1).strip()
            break
    
    # 提取最终回答
    final_patterns = [
        r'<\|channel\|>final<\|message\|>(.*?)(?:<\|end\||$)',
        r'<\|assistant\|>(.*?)(?:<\|end\||$)',
        r'<\|answer\|>(.*?)(?:<\|/answer\||$)'
    ]
    
    final_answer = None
    for pattern in final_patterns:
        final_match = re.search(pattern, response_text, re.DOTALL | re.IGNORECASE)
        if final_match:
            final_answer = final_match.group(1).strip()
            break
    
    if not final_answer:
        # 如果没有找到标记，清理原始文本
        final_answer = response_text
        # 移除所有已知的标记
        final_answer = re.sub(r'<\|channel\|>[^<]*<\|[^|]+\|>[^<]*<\|[^|]+\|>', '', final_answer)
        final_answer = re.sub(r'<\|[^|]+\|>[^<]*<\|[^|]+\|>', '', final_answer)
        final_answer = re.sub(r'<\|[^|]+\|>', '', final_answer)
        final_answer = final_answer.strip()
    
    return thinking, final_answer

def print_thinking_box(thinking_text):
    """在ASCII框中显示思考过程"""
    if not thinking_text:
        return
    
    # 从配置获取UI设置
    ui_config = config.get_ui_config()
    max_width = ui_config.get("max_thinking_box_width", 70)
    show_thinking = ui_config.get("show_thinking_process", True)
    
    if not show_thinking:
        return
        
    # 将思考文本按行分割，并处理长行
    lines = []
    for line in thinking_text.split('\n'):
        line = line.strip()
        if not line:
            continue
        if len(line) <= max_width - 5:
            lines.append(line)
        else:
            # 将长行分割
            words = line.split(' ')
            current_line = ""
            for word in words:
                if len(current_line + " " + word) <= max_width - 5:
                    current_line += (" " if current_line else "") + word
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            if current_line:
                lines.append(current_line)
    
    if not lines:
        return
    
    # 计算框的宽度
    content_width = max(len(line) for line in lines)
    content_width = max(content_width, 20)  # 最小宽度
    content_width = min(content_width, max_width - 4)  # 最大宽度
    
    # 打印思考框
    print("\n" + "┌" + "─" * (content_width + 2) + "┐")
    print("│ " + "🤔 模型思考过程".ljust(content_width) + " │")
    print("├" + "─" * (content_width + 2) + "┤")
    
    for line in lines:
        print("│ " + line.ljust(content_width) + " │")
    
    print("└" + "─" * (content_width + 2) + "┘")

def ask_question(qa_chain, question):
    """提问并获取回答"""
    result = qa_chain.invoke({"query": question})  # 使用新的invoke方法
    
    print(f"问题: {question}")
    
    # 解析响应
    thinking, final_answer = parse_response(result['result'])
    
    # 显示思考过程（如果有且配置允许）
    ui_config = config.get_ui_config()
    if thinking and ui_config.get("show_thinking_process", True):
        print_thinking_box(thinking)
    
    # 显示最终回答
    print(f"\n💬 回答:")
    print(final_answer)
    
    # 显示参考文档（如果配置允许）
    if ui_config.get("show_source_documents", True):
        print("\n📚 参考文档:")
        for doc in result['source_documents']:
            print(f"  • {doc.metadata['source']} (页码: {doc.metadata.get('page', '未知')})")
    
    # 为Web接口添加结构化结果
    structured_result = {
        'result': final_answer,
        'thinking': thinking,
        'source_documents': result['source_documents']
    }
    
    return structured_result

def ask_question_web(qa_chain, question):
    """专门为Web接口设计的问答函数，返回结构化数据"""
    try:
        result = qa_chain.invoke({"query": question})
        
        # 解析响应
        thinking, final_answer = parse_response(result['result'])
        
        # 返回结构化结果
        return {
            'result': final_answer,
            'thinking': thinking,
            'source_documents': result['source_documents'],
            'success': True
        }
    except Exception as e:
        return {
            'result': f"处理问题时发生错误: {str(e)}",
            'thinking': None,
            'source_documents': [],
            'success': False,
            'error': str(e)
        }

# 使用示例
if __name__ == "__main__":
    qa_chain = create_qa_chain()
    
    # 示例问题
    while True:
        question = input("\n请输入你的问题（输入'退出'结束）: ")
        if question == "退出":
            break
        ask_question(qa_chain, question)
