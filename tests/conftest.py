import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from cashlog.models.base import Base, init_db
from cashlog.models.record import Record
from cashlog.models.todo import Todo
import os

# 测试用的数据库URL（内存数据库）
TEST_DATABASE_URL = "sqlite:///:memory:"

# 创建测试用的数据库引擎
engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# 创建测试用的会话工厂
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def test_db():
    """测试用数据库会话 fixture"""
    # 绑定引擎到Base
    Base.metadata.bind = engine
    
    # 创建所有表
    Base.metadata.create_all(bind=engine)
    
    # 创建数据库会话
    db = TestingSessionLocal()
    
    try:
        yield db
    finally:
        # 关闭会话
        db.close()
        # 删除所有表
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def test_record_service(test_db):
    """测试用收支记录服务 fixture"""
    from cashlog.services.record_service import RecordService
    return RecordService(test_db)

@pytest.fixture(scope="function")
def test_todo_service(test_db):
    """测试用待办事项服务 fixture"""
    from cashlog.services.todo_service import TodoService
    return TodoService(test_db)
