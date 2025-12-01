from sqlalchemy import Column, Integer, Float, String, DateTime
from .base import Base
from datetime import datetime

class Record(Base):
    """收支记录表"""
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    """记录ID"""
    amount = Column(Float, nullable=False)
    """金额：收入为正，支出为负"""
    category = Column(String, nullable=False)
    """分类：必填"""
    tags = Column(String, nullable=True)
    """标签：多个标签用逗号分隔"""
    remark = Column(String, nullable=True)
    """备注：可选"""


    @property
    def type(self):
        """获取收支类型：收入/支出"""
        return "收入" if self.amount > 0 else "支出"

    @property
    def tag_list(self):
        """获取标签列表"""
        if self.tags: 
            return [tag.strip() for tag in self.tags.split(',')]
        return []

    def __repr__(self):
        return f"<Record(id={self.id}, amount={self.amount}, category={self.category})>"
