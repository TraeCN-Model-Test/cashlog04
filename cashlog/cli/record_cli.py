import typer
from cashlog.services.record_service import RecordService
from cashlog.models.base import get_db, init_db
from cashlog.cli.utils import (
    print_success, print_error, print_info, print_record_table,
    parse_datetime, parse_tags
)
from datetime import datetime

app = typer.Typer(name="record", help="收支记录管理命令")

@app.command(help="添加收支记录")
def add(
    amount: float = typer.Option(None, help="金额（收入为正，支出为负）"),
    category: str = typer.Option(None, help="分类"),
    tags: str = typer.Option(None, help="标签（多个标签用逗号分隔，可选）"),
    remark: str = typer.Option(None, help="备注（可选）")
):
    """添加收支记录命令"""
    try:
        # 交互式输入
        if amount is None:
            amount = float(input("请输入金额（收入为正，支出为负）："))
        if category is None:
            category = input("请输入分类：").strip()
        if tags is None:
            tags_input = input("请输入标签（多个标签用逗号分隔，可选）：").strip()
            tags = tags_input if tags_input else None
        if remark is None:
            remark_input = input("请输入备注（可选）：").strip()
            remark = remark_input if remark_input else None
        # 初始化数据库
        init_db()

        # 获取数据库会话
        with next(get_db()) as db:
            # 创建服务实例
            record_service = RecordService(db)

            # 添加记录
            record = record_service.add_record(
                amount=amount,
                category=category,
                tags=tags,
                remark=remark
            )

        print_success(f"收支记录添加成功！ID：{record.id}")

    except Exception as e:
        print_error(f"添加收支记录失败：{str(e)}")

@app.command(help="查询收支记录")
def query(
    year: int = typer.Option(None, help="年份，如：2024"),
    month: int = typer.Option(None, help="月份，如：12"),
    category: str = typer.Option(None, help="分类"),
    tags: str = typer.Option(None, help="标签（多个标签用逗号分隔）"),
    record_type: str = typer.Option(None, help="记录类型：收入/支出"),
):
    """查询收支记录命令"""
    try:
        # 初始化数据库
        init_db()

        # 解析标签
        tag_list = parse_tags(tags)

        # 获取数据库会话
        with next(get_db()) as db:
            # 创建服务实例
            record_service = RecordService(db)

            # 查询记录
            records = record_service.get_records(
                year=year,
                month=month,
                category=category,
                tags=tag_list,
                record_type=record_type
            )

        # 打印记录表格
        print_record_table(records)

    except Exception as e:
        print_error(f"查询收支记录失败：{str(e)}")

@app.command(help="生成月度收支报表")
def report(
    year: int = typer.Option(None, help="年份，如：2024，默认当前年份"),
    month: int = typer.Option(None, help="月份，如：12，默认当前月份"),
    format_type: str = typer.Option("text", help="报表格式：text/markdown，默认text"),
):
    """生成月度收支报表命令"""
    try:
        # 初始化数据库
        init_db()

        # 获取数据库会话
        with next(get_db()) as db:
            # 创建服务实例
            record_service = RecordService(db)

            # 获取月度汇总
            summary = record_service.get_monthly_summary(
                year=year,
                month=month
            )

        # 打印报表
        from cashlog.cli.utils import print_monthly_report
        print_monthly_report(summary, format_type)

    except Exception as e:
        print_error(f"生成月度收支报表失败：{str(e)}")
