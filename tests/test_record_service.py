import pytest
from datetime import datetime
from cashlog.services.record_service import RecordService
from cashlog.models.record import Record

class TestRecordService:
    """收支记录服务单元测试"""

    def test_add_record(self, test_record_service, test_db):
        """测试添加收支记录"""
        # 添加收入记录
        record = test_record_service.add_record(
            amount=100.0,
            category="工资",
            tags="收入, 月度",
            remark="12月工资"
        )

        # 验证记录是否添加成功
        assert record.id is not None
        assert record.amount == 100.0
        assert record.category == "工资"
        assert record.tags == "收入,月度"
        assert record.remark == "12月工资"


        # 添加支出记录
        record = test_record_service.add_record(
            amount=-50.0,
            category="餐饮",
            tags="支出, 日常",
            remark="午餐"
        )

        # 验证记录是否添加成功
        assert record.id is not None
        assert record.amount == -50.0
        assert record.category == "餐饮"
        assert record.tags == "支出,日常"
        assert record.remark == "午餐"


    def test_get_records(self, test_record_service, test_db):
        """测试查询收支记录"""
        # 添加测试数据
        test_record_service.add_record(
            amount=100.0,
            category="工资",
            tags="收入, 月度",
            remark="12月工资"
        )

        test_record_service.add_record(
            amount=-50.0,
            category="餐饮",
            tags="支出, 日常",
            remark="午餐"
        )

        test_record_service.add_record(
            amount=-30.0,
            category="交通",
            tags="支出, 日常",
            remark="地铁费"
        )

        # 测试查询所有记录
        records = test_record_service.get_records()
        assert len(records) == 3



        # 测试按分类查询
        records = test_record_service.get_records(category="餐饮")
        assert len(records) == 1
        assert records[0].category == "餐饮"

        # 测试按标签查询
        records = test_record_service.get_records(tags=["日常"])
        assert len(records) == 2

        # 测试按记录类型查询
        records = test_record_service.get_records(record_type="收入")
        assert len(records) == 1
        assert records[0].amount > 0

        records = test_record_service.get_records(record_type="支出")
        assert len(records) == 2
        assert all(record.amount < 0 for record in records)

    def test_get_monthly_summary(self, test_record_service, test_db):
        """测试获取月度收支汇总"""
        # 添加测试数据
        test_record_service.add_record(
            amount=1000.0,
            category="工资",
            tags="收入, 月度",
            remark="12月工资"
        )

        test_record_service.add_record(
            amount=200.0,
            category="奖金",
            tags="收入, 额外",
            remark="年终奖金"
        )

        test_record_service.add_record(
            amount=-50.0,
            category="餐饮",
            tags="支出, 日常",
            remark="午餐"
        )

        test_record_service.add_record(
            amount=-30.0,
            category="交通",
            tags="支出, 日常",
            remark="地铁费"
        )

        test_record_service.add_record(
            amount=-200.0,
            category="购物",
            tags="支出, 非日常",
            remark="买衣服"
        )

        # 测试获取汇总
        summary = test_record_service.get_monthly_summary()

        # 验证汇总数据
        assert summary["total_income"] == 1200.0
        assert summary["total_expense"] == 280.0
        assert summary["net_income"] == 920.0
        assert summary["record_count"] == 5

        # 验证分类汇总
        assert "工资" in summary["category_summary"]
        assert summary["category_summary"]["工资"]["income"] == 1000.0
        assert summary["category_summary"]["工资"]["expense"] == 0.0
        assert summary["category_summary"]["工资"]["count"] == 1

        assert "餐饮" in summary["category_summary"]
        assert summary["category_summary"]["餐饮"]["income"] == 0.0
        assert summary["category_summary"]["餐饮"]["expense"] == 50.0
        assert summary["category_summary"]["餐饮"]["count"] == 1


