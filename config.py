#!/usr/bin/env python3
"""
配置管理模块
读取和管理 rag4spam-config.json 配置文件
"""

import json
import os
from typing import Dict, List, Any

class Config:
    """配置管理类"""
    
    def __init__(self, config_path: str = "./rag4spam-config.json"):
        self.config_path = config_path
        self._config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(f"配置文件未找到: {self.config_path}")
        
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            print(f"✅ 配置文件加载成功: {self.config_path}")
            return config
        except json.JSONDecodeError as e:
            raise ValueError(f"配置文件格式错误: {e}")
        except Exception as e:
            raise Exception(f"读取配置文件失败: {e}")
    
    def get(self, key_path: str, default=None):
        """
        获取配置值，支持点号分隔的路径
        例如: get("llm.base_url") 或 get("pdf_sources.0.path")
        """
        keys = key_path.split('.')
        value = self._config
        
        try:
            for key in keys:
                if key.isdigit():
                    value = value[int(key)]
                else:
                    value = value[key]
            return value
        except (KeyError, IndexError, TypeError):
            return default
    
    def get_llm_config(self) -> Dict[str, Any]:
        """获取LLM配置"""
        return self._config.get("llm", {})
    
    def get_embeddings_config(self) -> Dict[str, Any]:
        """获取嵌入模型配置"""
        return self._config.get("embeddings", {})
    
    def get_vector_db_config(self) -> Dict[str, Any]:
        """获取向量数据库配置"""
        return self._config.get("vector_database", {})
    
    def get_pdf_sources(self) -> List[Dict[str, Any]]:
        """获取PDF源路径列表"""
        sources = self._config.get("pdf_sources", [])
        # 只返回启用的源
        return [source for source in sources if source.get("enabled", True)]
    
    def get_pdf_paths(self) -> List[str]:
        """获取所有启用的PDF路径"""
        sources = self.get_pdf_sources()
        paths = []
        for source in sources:
            path = source.get("path")
            if path and os.path.exists(path):
                paths.append(path)
            elif path:
                print(f"⚠️ PDF路径不存在: {path}")
        return paths
    
    def get_retrieval_config(self) -> Dict[str, Any]:
        """获取检索配置"""
        return self._config.get("retrieval", {})
    
    def get_ui_config(self) -> Dict[str, Any]:
        """获取UI配置"""
        return self._config.get("ui", {})
    
    def validate_config(self) -> bool:
        """验证配置文件的完整性"""
        required_sections = ["llm", "embeddings", "vector_database", "pdf_sources"]
        missing_sections = []
        
        for section in required_sections:
            if section not in self._config:
                missing_sections.append(section)
        
        if missing_sections:
            print(f"❌ 配置文件缺少必需的部分: {missing_sections}")
            return False
        
        # 验证PDF路径
        pdf_sources = self.get_pdf_sources()
        if not pdf_sources:
            print("❌ 没有启用的PDF源")
            return False
        
        valid_paths = 0
        for source in pdf_sources:
            path = source.get("path")
            if path and os.path.exists(path):
                valid_paths += 1
            else:
                print(f"⚠️ PDF路径无效: {path}")
        
        if valid_paths == 0:
            print("❌ 没有有效的PDF路径")
            return False
        
        print(f"✅ 配置验证通过，找到 {valid_paths} 个有效PDF源")
        return True
    
    def print_summary(self):
        """打印配置摘要"""
        print("=" * 60)
        print("📋 配置摘要")
        print("=" * 60)
        
        # 项目信息
        project = self._config.get("project", {})
        print(f"项目名称: {project.get('name', 'Unknown')}")
        print(f"版本: {project.get('version', 'Unknown')}")
        
        # LLM配置
        llm = self.get_llm_config()
        print(f"LLM提供商: {llm.get('provider', 'Unknown')}")
        print(f"LLM地址: {llm.get('base_url', 'Unknown')}")
        print(f"模型名称: {llm.get('model_name', 'Unknown')}")
        
        # 嵌入模型
        embeddings = self.get_embeddings_config()
        print(f"嵌入模型: {embeddings.get('model_name', 'Unknown')}")
        print(f"设备: {embeddings.get('device', 'Unknown')}")
        
        # PDF源
        pdf_sources = self.get_pdf_sources()
        print(f"PDF源数量: {len(pdf_sources)}")
        for i, source in enumerate(pdf_sources, 1):
            print(f"  {i}. {source.get('name', 'Unnamed')} ({source.get('path', 'No path')})")
        
        # 向量数据库
        vdb = self.get_vector_db_config()
        print(f"向量数据库: {vdb.get('provider', 'Unknown')}")
        print(f"存储目录: {vdb.get('persist_directory', 'Unknown')}")
        
        print("=" * 60)

# 全局配置实例
config = Config()

# 使用示例
if __name__ == "__main__":
    try:
        # 验证配置
        if config.validate_config():
            config.print_summary()
        
        # 测试获取配置
        print("\n🧪 测试配置获取:")
        print(f"LLM基础URL: {config.get('llm.base_url')}")
        print(f"嵌入模型: {config.get('embeddings.model_name')}")
        print(f"PDF路径: {config.get_pdf_paths()}")
        print(f"检索K值: {config.get('retrieval.k', 3)}")
        
    except Exception as e:
        print(f"❌ 配置错误: {e}")
