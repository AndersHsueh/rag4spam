#!/usr/bin/env python3
"""
系统诊断和状态检查工具
"""

import os
import sys
import requests
import subprocess

def check_python_packages():
    """检查Python包依赖"""
    print("🐍 检查Python包依赖...")
    required_packages = [
        "langchain",
        "langchain-community", 
        "langchain-openai",
        "langchain-huggingface",
        "langchain-chroma",
        "pypdf",
        "sentence-transformers",
        "chromadb",
        "requests",
        "torch",
        "transformers"
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} (缺失)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️ 缺失的包: {', '.join(missing_packages)}")
        print("运行以下命令安装：")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    else:
        print("✅ 所有Python包依赖正常")
        return True

def check_vector_database():
    """检查向量数据库"""
    print("\n📊 检查向量数据库...")
    db_path = "./chroma_db"
    
    if not os.path.exists(db_path):
        print(f"  ❌ 向量数据库不存在: {db_path}")
        print("  运行以下命令创建：python vector_db.py")
        return False
    
    # 检查数据库文件
    db_files = os.listdir(db_path)
    if not db_files:
        print(f"  ❌ 向量数据库为空")
        return False
    
    print(f"  ✅ 向量数据库存在，包含文件: {len(db_files)} 个")
    
    # 尝试加载数据库
    try:
        from vector_db import load_vector_db
        db = load_vector_db()
        count = db._collection.count()
        print(f"  ✅ 数据库包含 {count} 个嵌入向量")
        return True
    except Exception as e:
        print(f"  ❌ 数据库加载失败: {e}")
        return False

def check_config_file():
    """检查配置文件"""
    print("\n� 检查配置文件...")
    
    config_file = "./rag4spam-config.json"
    if not os.path.exists(config_file):
        print(f"  ❌ 配置文件不存在: {config_file}")
        return False
    
    try:
        from config import config
        if config.validate_config():
            print(f"  ✅ 配置文件有效: {config_file}")
            
            # 显示关键配置
            llm_config = config.get_llm_config()
            print(f"  ✅ LLM配置: {llm_config.get('provider')} @ {llm_config.get('base_url')}")
            
            pdf_sources = config.get_pdf_sources()
            print(f"  ✅ PDF源: {len(pdf_sources)} 个")
            
            return True
        else:
            print(f"  ❌ 配置文件验证失败")
            return False
    except Exception as e:
        print(f"  ❌ 配置文件加载失败: {e}")
        return False

def check_pdf_files():
    """检查PDF文件（使用配置文件）"""
    print("\n📄 检查PDF文件...")
    
    try:
        from config import config
        pdf_sources = config.get_pdf_sources()
        
        if not pdf_sources:
            print("  ❌ 配置文件中没有PDF源")
            return False
        
        total_pdfs = 0
        valid_sources = 0
        
        for source in pdf_sources:
            folder = source.get("path")
            name = source.get("name", "Unknown")
            
            if os.path.exists(folder):
                pdfs = [f for f in os.listdir(folder) if f.endswith('.pdf')]
                total_pdfs += len(pdfs)
                valid_sources += 1
                print(f"  ✅ {name} ({folder}): {len(pdfs)} 个PDF文件")
            else:
                print(f"  ❌ 文件夹不存在: {name} ({folder})")
        
        if total_pdfs > 0:
            print(f"  ✅ 总计 {total_pdfs} 个PDF文件，{valid_sources} 个有效源")
            return True
        else:
            print("  ❌ 未找到PDF文件")
            return False
            
    except Exception as e:
        print(f"  ❌ 检查PDF文件时出错: {e}")
        return False

def check_lm_studio():
    """检查LM Studio连接"""
    print("\n🤖 检查LM Studio连接...")
    
    try:
        response = requests.get("http://localhost:1234/v1/models", timeout=5)
        if response.status_code == 200:
            models = response.json()
            print("  ✅ LM Studio服务器运行正常")
            if 'data' in models and models['data']:
                model_names = [model.get('id', 'Unknown') for model in models['data']]
                print(f"  ✅ 可用模型: {', '.join(model_names)}")
            return True
        else:
            print(f"  ❌ LM Studio响应异常 (状态码: {response.status_code})")
            return False
    except requests.exceptions.ConnectionError:
        print("  ❌ 无法连接到LM Studio (http://localhost:1234)")
        print("  请确保：")
        print("    1. LM Studio已启动")
        print("    2. 在Server标签页中启用了服务器")
        print("    3. 服务器地址为 localhost:1234")
        return False
    except Exception as e:
        print(f"  ❌ 检查LM Studio时出错: {e}")
        return False

def run_system_test():
    """运行完整系统测试"""
    print("\n🧪 运行系统测试...")
    
    try:
        from rag_qa import create_qa_chain, ask_question
        qa_chain = create_qa_chain()
        
        if qa_chain is None:
            print("  ❌ RAG链创建失败")
            return False
            
        # 简单测试问题
        test_question = "Ford有什么车型？"
        print(f"  🧪 测试问题: {test_question}")
        
        result = qa_chain.invoke({"query": test_question})
        if result and 'result' in result:
            print("  ✅ 系统测试通过")
            print(f"  📝 回答预览: {result['result'][:100]}...")
            return True
        else:
            print("  ❌ 系统测试失败，无法获取回答")
            return False
            
    except Exception as e:
        print(f"  ❌ 系统测试失败: {e}")
        return False

def main():
    print("=" * 60)
    print("🔧 Ford汽车知识库RAG系统诊断工具")
    print("=" * 60)
    
    all_checks = [
        check_python_packages(),
        check_config_file(),
        check_pdf_files(),
        check_vector_database(),
        check_lm_studio(),
        run_system_test()
    ]
    
    print("\n" + "=" * 60)
    if all(all_checks):
        print("🎉 所有检查通过！系统可以正常运行")
        print("运行以下命令开始使用：")
        print("  python run_rag.py")
    else:
        print("⚠️ 系统存在问题，请根据上述提示进行修复")
        failed_checks = sum(1 for check in all_checks if not check)
        print(f"失败的检查项: {failed_checks}/{len(all_checks)}")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
