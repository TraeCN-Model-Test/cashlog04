from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os
from pathlib import Path

# 基础模型
Base = declarative_base()

# 获取数据库路径（用户主目录下的 .cashlog 文件夹）
def get_db_path():
    """获取数据库文件路径"""
    # 用户主目录
    home_dir = Path.home()
    # 数据库目录
    db_dir = home_dir / ".cashlog"
    # 如果目录不存在则创建
    db_dir.mkdir(exist_ok=True)
    # 数据库文件路径
    db_path = db_dir / "cashlog.db"
    return f"sqlite:///{db_path}"

# 创建数据库引擎
engine = create_engine(
    get_db_path(),
    echo=False,  # 生产环境关闭 SQL 日志
    connect_args={"check_same_thread": False}  # SQLite 多线程支持
)

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """初始化数据库，创建所有表"""
    Base.metadata.create_all(bind=engine)

def get_db():
    """获取数据库会话（依赖注入）"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
