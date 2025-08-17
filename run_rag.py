#!/usr/bin/env python3
"""
Ford汽车知识库RAG问答系统
基于PDF文档的检索增强生成系统
"""

import sys
import os
from rag_qa import create_qa_chain, ask_question
from config import config

def main():
    print("=" * 60)
    print("🚗 Ford汽车知识库RAG问答系统")
    print("=" * 60)
    
    # 显示配置信息
    project_info = config.get("project", {})
    print(f"{project_info.get('description', '基于Ford汽车相关PDF文档的智能问答系统')}")
    print(f"版本: {project_info.get('version', '1.0.0')}")
    print("-" * 60)
    
    # 检查向量数据库是否存在
    persist_dir = config.get("vector_database.persist_directory", "./chroma_db")
    if not os.path.exists(persist_dir):
        print("❌ 向量数据库不存在！")
        print("请先运行以下命令创建向量数据库：")
        print("  python vector_db.py")
        return
    
    print("🔄 正在初始化RAG系统...")
    
    try:
        qa_chain = create_qa_chain()
        if qa_chain is None:
            print("❌ RAG系统初始化失败，请检查LM Studio是否正常运行")
            return
            
        print("✅ RAG系统初始化成功！")
        print("-" * 60)
        print("💡 使用说明：")
        print("  • 输入问题后按回车键获取答案")
        print("  • 输入 'quit'、'exit' 或 '退出' 结束程序")
        print("  • 输入 'help' 或 '帮助' 查看示例问题")
        print("-" * 60)
        
        # 交互式问答循环
        while True:
            try:
                question = input("\n🤔 请输入您的问题: ").strip()
                
                if not question:
                    continue
                    
                if question.lower() in ['quit', 'exit', '退出']:
                    print("👋 感谢使用Ford汽车知识库RAG问答系统！")
                    break
                    
                if question.lower() in ['help', '帮助']:
                    show_help()
                    continue
                
                print("\n🔍 正在搜索相关信息...")
                ask_question(qa_chain, question)
                print("-" * 60)
                
            except KeyboardInterrupt:
                print("\n\n👋 程序已中断，感谢使用！")
                break
            except Exception as e:
                print(f"❌ 处理问题时出现错误: {e}")
                continue
                
    except Exception as e:
        print(f"❌ 系统启动失败: {e}")
        print("请检查：")
        print("1. 向量数据库是否存在（运行 python vector_db.py）")
        print("2. LM Studio是否正常运行")
        print("3. 所有依赖包是否正确安装")

def show_help():
    """显示帮助信息和示例问题"""
    print("\n📖 示例问题：")
    print("  • Ford有哪些电动车型？")
    print("  • Mustang Mach-E的续航里程是多少？")
    print("  • 新款福特Ranger有什么特点？")
    print("  • Ford Transit有哪些配置选项？")
    print("  • 比较不同Ford SUV车型的差异")
    print("  • What electric vehicles does Ford offer?")
    print("  • Tell me about Ford Puma specifications")

if __name__ == "__main__":
    main()
