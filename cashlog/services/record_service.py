from sqlalchemy.orm import Session
from sqlalchemy import extract, and_, or_
from cashlog.models.record import Record
from datetime import datetime

class RecordService:
    """收支记录业务逻辑层"""

    def __init__(self, db: Session):
        """初始化
        Args:
            db: 数据库会话
        """
        self.db = db

    def add_record(self, amount: float, category: str, tags: str = None, 
                   remark: str = None) -> Record:
        """添加收支记录
        Args:
            amount: 金额
            category: 分类
            tags: 标签
            remark: 备注
        Returns:
            新添加的收支记录
        """
        # 处理标签：去除空格，合并重复标签
        if tags:
            tag_list = [tag.strip() for tag in tags.split(',')]
            tag_list = list(dict.fromkeys(tag_list))  # 去重
            tags = ','.join(tag_list)

        # 创建记录
        record = Record(
            amount=amount,
            category=category.strip(),
            tags=tags,
            remark=remark.strip() if remark else None
        )

        # 添加到数据库
        self.db.add(record)
        self.db.commit()
        self.db.refresh(record)

        return record

    def get_records(self, category: str = None, 
                     tags: list = None, record_type: str = None) -> list[Record]:
        """查询收支记录
        Args:
            category: 分类
            tags: 标签列表
            record_type: 记录类型：收入/支出
        Returns:
            收支记录列表
        """
        query = self.db.query(Record)

        # 按分类筛选
        if category:
            query = query.filter(Record.category == category.strip())

        # 按标签筛选
        if tags:
            tag_conditions = []
            for tag in tags:
                tag_conditions.append(Record.tags.contains(tag.strip()))
            query = query.filter(or_(*tag_conditions))

        # 按记录类型筛选
        if record_type:
            if record_type == "收入":
                query = query.filter(Record.amount > 0)
            elif record_type == "支出":
                query = query.filter(Record.amount < 0)

        return query.all()

    def get_monthly_summary(self) -> dict:
        """获取收支汇总
        Returns:
            收支汇总字典
        """
        # 查询所有记录
        records = self.db.query(Record).all()

        # 计算总收入、总支出、净收入
        total_income = sum(record.amount for record in records if record.amount > 0)
        total_expense = abs(sum(record.amount for record in records if record.amount < 0))
        net_income = total_income - total_expense

        # 计算各分类的收支情况
        category_summary = {}
        for record in records:
            if record.category not in category_summary:
                category_summary[record.category] = {
                    "income": 0,
                    "expense": 0,
                    "count": 0
                }

            if record.amount > 0:
                category_summary[record.category]["income"] += record.amount
            else:
                category_summary[record.category]["expense"] += abs(record.amount)

            category_summary[record.category]["count"] += 1

        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "net_income": net_income,
            "record_count": len(records),
            "category_summary": category_summary
        }
