import asyncio
from typing import Dict, List, Callable

class CommunicationBus:
    """Agent之间的消息总线，支持异步通信"""
    
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {}
        self.message_queue = asyncio.Queue()
        self.active_connections = {}
        
    async def publish(self, topic: str, message: dict):
        """发布消息到主题"""
        if topic in self.subscribers:
            for callback in self.subscribers[topic]:
                asyncio.create_task(callback(message))
                
    async def subscribe(self, topic: str, callback: Callable):
        """订阅主题"""
        if topic not in self.subscribers:
            self.subscribers[topic] = []
        self.subscribers[topic].append(callback)
        
    async def send(self, recipient: str, content: str, msg_type: str = "info"):
        """发送消息给特定Agent"""
        message = {
            "id": str(uuid.uuid4()),
            "sender": self.current_agent.id,
            "recipient": recipient,
            "content": content,
            "type": msg_type,
            "timestamp": time.time()
        }
        await self.publish(f"agent.{recipient}", message)
        
    async def broadcast(self, content: str, msg_type: str = "info"):
        """向所有Agent广播消息"""
        message = {
            "id": str(uuid.uuid4()),
            "sender": self.current_agent.id,
            "recipient": "all",
            "content": content,
            "type": msg_type,
            "timestamp": time.time()
        }
        await self.publish("agent.all", message)