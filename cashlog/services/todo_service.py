from sqlalchemy.orm import Session
from sqlalchemy import extract, and_, or_
from cashlog.models.todo import Todo, TODO_STATUS
from datetime import datetime

class TodoService:
    """待办事项业务逻辑层"""

    def __init__(self, db: Session):
        """初始化
        Args:
            db: 数据库会话
        """
        self.db = db

    def add_todo(self, content: str, category: str, tags: str = None, 
                  deadline: datetime = None) -> Todo:
        """添加待办事项
        Args:
            content: 内容
            category: 分类
            tags: 标签
            deadline: 截止时间
        Returns:
            新添加的待办事项
        """
        # 处理标签：去除空格，合并重复标签
        if tags:
            tag_list = [tag.strip() for tag in tags.split(',')]
            tag_list = list(dict.fromkeys(tag_list))  # 去重
            tags = ','.join(tag_list)

        # 创建待办事项
        todo = Todo(
            content=content.strip(),
            category=category.strip(),
            tags=tags,
            deadline=deadline
        )

        # 添加到数据库
        self.db.add(todo)
        self.db.commit()
        self.db.refresh(todo)

        return todo

    def update_todo_status(self, todo_id: int, status: str) -> Todo:
        """更新待办事项状态
        Args:
            todo_id: 待办事项ID
            status: 新状态
        Returns:
            更新后的待办事项
        Raises:
            ValueError: 待办事项不存在或状态无效
        """
        # 检查状态是否有效
        if status not in TODO_STATUS:
            raise ValueError(f"无效的状态：{status}，有效状态为：{', '.join(TODO_STATUS.keys())}")

        # 查询待办事项
        todo = self.db.query(Todo).filter(Todo.id == todo_id).first()

        if not todo:
            raise ValueError(f"待办事项不存在：ID={todo_id}")

        # 更新状态
        todo.status = status
        self.db.commit()
        self.db.refresh(todo)

        return todo

    def get_todos(self, status: str = None, category: str = None, 
                   tags: list = None, deadline_year: int = None, 
                   deadline_month: int = None) -> list[Todo]:
        """查询待办事项
        Args:
            status: 状态
            category: 分类
            tags: 标签列表
            deadline_year: 截止年份
            deadline_month: 截止月份
        Returns:
            待办事项列表
        """
        query = self.db.query(Todo)

        # 按状态筛选
        if status:
            if status not in TODO_STATUS:
                raise ValueError(f"无效的状态：{status}，有效状态为：{', '.join(TODO_STATUS.keys())}")
            query = query.filter(Todo.status == status)

        # 按分类筛选
        if category:
            query = query.filter(Todo.category == category.strip())

        # 按标签筛选
        if tags:
            tag_conditions = []
            for tag in tags:
                tag_conditions.append(Todo.tags.contains(tag.strip()))
            query = query.filter(or_(*tag_conditions))

        # 按截止年份筛选
        if deadline_year:
            query = query.filter(extract('year', Todo.deadline) == deadline_year)

        # 按截止月份筛选
        if deadline_month:
            query = query.filter(extract('month', Todo.deadline) == deadline_month)

        return query.all()
