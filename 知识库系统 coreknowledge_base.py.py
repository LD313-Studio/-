from typing import Dict, Any, Optional
import json
import os

class KnowledgeBase:
    """共享知识库，用于Agent间共享信息"""
    
    def __init__(self, storage_path: str = "data/knowledge_base"):
        self.storage_path = storage_path
        os.makedirs(storage_path, exist_ok=True)
        self.cache = {}
        
    def store(self, key: str, data: Any):
        """存储数据到知识库"""
        # 更新缓存
        self.cache[key] = data
        
        # 持久化到磁盘
        with open(f"{self.storage_path}/{key}.json", "w") as f:
            json.dump(data, f, indent=2)
            
    def retrieve(self, key: str) -> Optional[Any]:
        """从知识库检索数据"""
        # 首先检查缓存
        if key in self.cache:
            return self.cache[key]
            
        # 然后检查磁盘
        path = f"{self.storage_path}/{key}.json"
        if os.path.exists(path):
            with open(path, "r") as f:
                data = json.load(f)
                self.cache[key] = data
                return data
        return None
        
    def query(self, query: str) -> List[Dict]:
        """根据查询条件检索知识"""
        # 实现基于内容的查询
        # ...