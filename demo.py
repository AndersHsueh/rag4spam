#!/usr/bin/env python3
"""
简单演示脚本
"""

from rag_qa import create_qa_chain, ask_question
from config import config

def demo():
    print("=" * 60)
    print("🚗 Ford汽车知识库RAG问答系统演示")
    print("=" * 60)
    
    # 显示配置摘要
    config.print_summary()
    
    print("🔄 正在初始化RAG系统...")
    qa_chain = create_qa_chain()
    
    if qa_chain is None:
        print("❌ RAG系统初始化失败")
        return
    
    print("✅ RAG系统初始化成功！")
    print("-" * 60)
    
    # 演示问题
    demo_questions = [
        "ford puma 有哪些颜色？包括外观和内饰？",
        "Ford有哪些电动车型？",
        "Ford Transit有哪些配置？",
        "Ranger皮卡的主要特点是什么？"
    ]
    
    for i, question in enumerate(demo_questions, 1):
        print(f"\n🎯 演示问题 {i}: {question}")
        print("-" * 60)
        ask_question(qa_chain, question)
        print("=" * 60)

if __name__ == "__main__":
    demo()
