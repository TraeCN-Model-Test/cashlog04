from sqlalchemy import Column, Integer, String, DateTime
from .base import Base
from datetime import datetime

# 待办事项状态
TODO_STATUS = {
    "todo": "待办",
    "doing": "进行中",
    "done": "已完成"
}

class Todo(Base):
    """待办事项表"""
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    """待办ID"""
    content = Column(String, nullable=False)
    """内容：必填"""
    category = Column(String, nullable=False)
    """分类：必填"""
    tags = Column(String, nullable=True)
    """标签：多个标签用逗号分隔"""
    deadline = Column(DateTime, nullable=True)
    """截止时间：可选"""
    status = Column(String, default="todo")
    """状态：默认待办(todo)"""


    @property
    def status_name(self):
        """获取状态中文名称"""
        return TODO_STATUS.get(self.status, self.status)

    @property
    def tag_list(self):
        """获取标签列表"""
        if self.tags: 
            return [tag.strip() for tag in self.tags.split(',')]
        return []

    def __repr__(self):
        return f"<Todo(id={self.id}, content={self.content}, status={self.status})>"
