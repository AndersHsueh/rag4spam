#!/usr/bin/env python3
"""
Ford汽车知识库RAG问答系统 - Web界面
基于Flask的简易美观对话界面
"""

from flask import Flask, render_template, request, jsonify, stream_template
import os
import sys
import json
import time
from datetime import datetime
from rag_qa import create_qa_chain, ask_question_web
from config import config

app = Flask(__name__)

# 全局变量
qa_chain = None
init_error = None

def initialize_system():
    """初始化RAG系统"""
    global qa_chain, init_error
    
    try:
        # 检查向量数据库是否存在
        persist_dir = config.get("vector_database.persist_directory", "./chroma_db")
        if not os.path.exists(persist_dir):
            init_error = "向量数据库不存在！请先运行 python vector_db.py 创建向量数据库。"
            return False
        
        qa_chain = create_qa_chain()
        if qa_chain is None:
            init_error = "无法连接到LLM服务器，请检查LM Studio是否正常运行。"
            return False
            
        init_error = None
        return True
        
    except Exception as e:
        init_error = f"系统初始化失败: {str(e)}"
        return False

@app.route('/')
def index():
    """主页面"""
    project_info = config.get("project", {})
    web_config = config.get("web", {})
    
    return render_template('index.html', 
                         project_info=project_info,
                         init_error=init_error,
                         qa_chain_ready=(qa_chain is not None))

@app.route('/api/ask', methods=['POST'])
def api_ask():
    """处理问答API请求"""
    global qa_chain, init_error
    
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({
                'success': False,
                'error': '问题不能为空'
            })
        
        # 检查系统是否初始化
        if qa_chain is None:
            if not initialize_system():
                return jsonify({
                    'success': False,
                    'error': init_error or '系统未初始化'
                })
        
        # 处理问题
        start_time = time.time()
        result = ask_question_web(qa_chain, question)
        processing_time = time.time() - start_time
        
        if result:
            # 构建源文档信息 - 只显示文档标题和页码，不显示内容
            source_docs = []
            if 'source_documents' in result:
                for i, doc in enumerate(result['source_documents']):
                    # 从完整路径中提取文件名
                    source_path = doc.metadata.get('source', '未知来源')
                    if source_path and source_path != '未知来源':
                        # 提取文件名（去掉路径）
                        filename = os.path.basename(source_path)
                    else:
                        filename = '未知文档'
                    
                    source_docs.append({
                        'index': i + 1,
                        'filename': filename,
                        'source': source_path,
                        'page': doc.metadata.get('page', 0)
                    })
            
            return jsonify({
                'success': True,
                'answer': result.get('result', ''),
                'thinking': result.get('thinking', ''),
                'source_documents': source_docs,
                'processing_time': round(processing_time, 2),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        else:
            return jsonify({
                'success': False,
                'error': '无法生成回答，请稍后重试'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'处理请求时发生错误: {str(e)}'
        })

@app.route('/api/status')
def api_status():
    """系统状态API"""
    global qa_chain, init_error
    
    return jsonify({
        'system_ready': qa_chain is not None,
        'error': init_error,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })

@app.route('/api/reinitialize', methods=['POST'])
def api_reinitialize():
    """重新初始化系统"""
    global qa_chain, init_error
    
    qa_chain = None
    success = initialize_system()
    
    return jsonify({
        'success': success,
        'error': init_error,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🚗 Ford汽车知识库RAG问答系统 - Web界面")
    print("=" * 60)
    
    # 获取Web配置
    web_config = config.get("web", {})
    port = web_config.get("port", 5766)
    host = web_config.get("host", "0.0.0.0")
    debug = web_config.get("debug", False)
    
    # 初始化系统
    print("🔄 正在初始化RAG系统...")
    if initialize_system():
        print("✅ RAG系统初始化成功！")
    else:
        print(f"❌ RAG系统初始化失败: {init_error}")
        print("💡 系统将启动但功能受限，请在Web界面中重新初始化")
    
    print(f"🌐 Web服务器启动中...")
    print(f"📍 访问地址: http://localhost:{port}")
    print("=" * 60)
    
    # 启动Flask应用
    app.run(
        host=host,
        port=port,
        debug=debug,
        use_reloader=web_config.get("auto_reload", True)
    )
