#!/usr/bin/env python3
"""
Ford汽车知识库RAG问答系统 - Web服务启动脚本
"""

import sys
import os
import subprocess
import time

def check_requirements():
    """检查是否安装了所需的依赖"""
    try:
        import flask
        print("✅ Flask已安装")
        return True
    except ImportError:
        print("❌ Flask未安装")
        return False

def install_requirements():
    """安装依赖"""
    print("📦 正在安装Web服务依赖...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flask==3.0.3"])
        print("✅ Flask安装成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Flask安装失败: {e}")
        return False

def check_vector_db():
    """检查向量数据库是否存在"""
    if os.path.exists("./chroma_db"):
        print("✅ 向量数据库已存在")
        return True
    else:
        print("❌ 向量数据库不存在")
        print("💡 请先运行: python vector_db.py")
        return False

def main():
    print("=" * 60)
    print("🚗 Ford汽车知识库RAG问答系统 - Web服务启动器")
    print("=" * 60)
    
    # 检查向量数据库
    if not check_vector_db():
        choice = input("\n是否现在创建向量数据库？(y/n): ").lower()
        if choice == 'y':
            print("🔄 正在创建向量数据库...")
            try:
                result = subprocess.run([sys.executable, "vector_db.py"], 
                                      capture_output=True, text=True, timeout=300)
                if result.returncode == 0:
                    print("✅ 向量数据库创建成功")
                else:
                    print(f"❌ 向量数据库创建失败: {result.stderr}")
                    return
            except subprocess.TimeoutExpired:
                print("❌ 向量数据库创建超时")
                return
            except Exception as e:
                print(f"❌ 向量数据库创建出错: {e}")
                return
        else:
            print("❌ 无法启动Web服务，需要先创建向量数据库")
            return
    
    # 检查并安装Flask
    if not check_requirements():
        if not install_requirements():
            print("❌ 无法安装必要依赖，启动失败")
            return
    
    print("\n🌐 启动Web服务...")
    print("📍 访问地址: http://localhost:5766")
    print("💡 按 Ctrl+C 停止服务")
    print("=" * 60)
    
    try:
        # 启动Web应用
        subprocess.run([sys.executable, "web_app.py"])
    except KeyboardInterrupt:
        print("\n👋 Web服务已停止")
    except Exception as e:
        print(f"\n❌ Web服务启动失败: {e}")

if __name__ == "__main__":
    main()
