from typing import List, Dict, Optional
from dataclasses import dataclass
import time
import uuid

@dataclass
class Task:
    """任务定义"""
    id: str = str(uuid.uuid4())
    title: str = ""
    description: str = ""
    type: str = "general"
    assigned_to: str = ""
    status: str = "pending"  # pending, in_progress, completed, blocked
    priority: int = 3  # 1-5, 5 highest
    dependencies: List[str] = None
    created_at: float = time.time()
    completed_at: Optional[float] = None
    progress: int = 0

class Orchestrator:
    """任务调度中心，负责任务分配和进度跟踪"""
    
    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.agents: Dict[str, AgentBase] = {}
        self.task_queue: List[Task] = []
        self.knowledge_base = None  # 将与知识库系统集成
        
    def add_agent(self, agent: AgentBase):
        """注册新Agent到系统"""
        self.agents[agent.id] = agent
        agent.orchestrator = self
        agent.knowledge_base = self.knowledge_base
        agent.communication = self.communication_bus
        
    def create_task(self, title: str, description: str, task_type: str, 
                   priority: int = 3, dependencies: List[str] = None) -> Task:
        """创建新任务"""
        task = Task(
            title=title,
            description=description,
            type=task_type,
            priority=priority,
            dependencies=dependencies or []
        )
        self.tasks[task.id] = task
        self.task_queue.append(task)
        return task
        
    def assign_task(self, task_id: str, agent_id: str):
        """分配任务给特定Agent"""
        if task_id not in self.tasks:
            raise ValueError(f"Task {task_id} not found")
        if agent_id not in self.agents:
            raise ValueError(f"Agent {agent_id} not found")
            
        task = self.tasks[task_id]
        task.assigned_to = agent_id
        task.status = "in_progress"
        
        # 通知Agent
        self.agents[agent_id].receive_task(task)
        
        # 重新排序任务队列
        self._reorder_task_queue()
        
    def _reorder_task_queue(self):
        """根据优先级和依赖关系重新排序任务队列"""
        # 实现优先级排序和依赖解析算法
        # ...