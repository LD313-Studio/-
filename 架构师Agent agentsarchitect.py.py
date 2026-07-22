from core.orchestrator import Task, AgentBase
from tools.codegen import generate_api_contract, generate_db_schema

class ArchitectAgent(AgentBase):
    """负责系统设计、API契约和数据模型设计的Agent"""
    
    def __init__(self, id: str = "architect-01", name: str = "Arch·Atlas"):
        super().__init__(id, name, "architect")
        self.skills = ["system-design", "api-design", "db-schema"]
        self.status = "idle"
        self.current_task = None
        
    async def execute_task(self, task: Task):
        """执行架构设计任务"""
        self.status = "working"
        self.current_task = task
        
        if task.type == "design_api_contract":
            # 生成API契约
            api_contract = generate_api_contract(task.description)
            # 将API契约存入知识库
            await self.knowledge_base.store("api_contract", api_contract)
            # 通知前端和后端Agent
            await self.communication.send(
                "frontend-01", 
                f"新API契约已生成: {api_contract['name']}",
                "api_contract"
            )
            await self.communication.send(
                "backend-01", 
                f"新API契约已生成: {api_contract['name']}",
                "api_contract"
            )
            task.status = "completed"
            self.status = "idle"
            return api_contract
            
        elif task.type == "design_db_schema":
            # 生成数据库Schema
            db_schema = generate_db_schema(task.description)
            await self.knowledge_base.store("db_schema", db_schema)
            # 通知后端Agent
            await self.communication.send(
                "backend-01",
                f"新数据库Schema已生成: {db_schema['name']}",
                "db_schema"
            )
            task.status = "completed"
            self.status = "idle"
            return db_schema
            
        # 其他任务类型...