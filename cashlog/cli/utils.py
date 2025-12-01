from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from datetime import datetime

console = Console()

def print_success(message: str):
    """打印成功消息"""
    console.print(f"✅ [green]{message}[/green]")

def print_error(message: str):
    """打印错误消息"""
    console.print(f"❌ [red]{message}[/red]")

def print_info(message: str):
    """打印信息消息"""
    console.print(f"ℹ️ [blue]{message}[/blue]")

def print_warning(message: str):
    """打印警告消息"""
    console.print(f"⚠️ [yellow]{message}[/yellow]")

def print_record_table(records: list):
    """打印收支记录表格"""
    if not records:
        print_info("没有找到相关记录")
        return

    table = Table(title="收支记录", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim")
    table.add_column("时间")
    table.add_column("类型")
    table.add_column("金额", justify="right")
    table.add_column("分类")
    table.add_column("标签")
    table.add_column("备注")

    for record in records:
        # 格式化金额：收入显示绿色，支出显示红色
        if record.amount > 0:
            amount_text = f"[green]+{record.amount:.2f}[/green]"
        else:
            amount_text = f"[red]{record.amount:.2f}[/red]"

        # 格式化标签
        tags_text = ", ".join(record.tag_list) if record.tag_list else "-"

        table.add_row(
            str(record.id),
            record.create_time.strftime("%Y-%m-%d %H:%M"),
            record.type,
            amount_text,
            record.category,
            tags_text,
            record.remark or "-"
        )

    console.print(table)

def print_todo_table(todos: list):
    """打印待办事项表格"""
    if not todos:
        print_info("没有找到相关待办事项")
        return

    table = Table(title="待办事项", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim")
    table.add_column("时间")
    table.add_column("状态")
    table.add_column("内容")
    table.add_column("分类")
    table.add_column("标签")
    table.add_column("截止时间")

    for todo in todos:
        # 格式化状态：不同状态显示不同颜色
        if todo.status == "todo":
            status_text = "[yellow]待办[/yellow]"
        elif todo.status == "doing":
            status_text = "[blue]进行中[/blue]"
        elif todo.status == "done":
            status_text = "[green]已完成[/green]"
        else:
            status_text = todo.status_name

        # 格式化标签
        tags_text = ", ".join(todo.tag_list) if todo.tag_list else "-"

        # 格式化截止时间
        deadline_text = todo.deadline.strftime("%Y-%m-%d %H:%M") if todo.deadline else "-"

        table.add_row(
            str(todo.id),
            todo.create_time.strftime("%Y-%m-%d %H:%M"),
            status_text,
            todo.content,
            todo.category,
            tags_text,
            deadline_text
        )

    console.print(table)

def print_monthly_report(summary: dict, format_type: str = "text"):
    """打印月度收支报表"""
    if summary["record_count"] == 0:
        print_info(f"{summary['year']}年{summary['month']}月没有任何收支记录")
        return

    if format_type == "markdown":
        print_markdown_report(summary)
    else:
        print_text_report(summary)

def print_text_report(summary: dict):
    """打印文本格式的月度报表"""
    # 主面板
    main_panel = Panel(
        f"""
        年度：{summary['year']}年
        月度：{summary['month']}月
        记录总数：{summary['record_count']}条

        总收入：[green]{summary['total_income']:.2f}[/green]
        总支出：[red]{summary['total_expense']:.2f}[/red]
        净收入：{summary['net_income']:.2f}
        """,
        title="月度收支报表",
        border_style="magenta"
    )
    console.print(main_panel)

    # 分类汇总表格
    console.print("\n分类汇总：")
    table = Table(show_header=True, header_style="bold blue")
    table.add_column("分类")
    table.add_column("收入", justify="right")
    table.add_column("支出", justify="right")
    table.add_column("记录数", justify="right")

    for category, data in summary['category_summary'].items():
        table.add_row(
            category,
            f"[green]{data['income']:.2f}[/green]",
            f"[red]{data['expense']:.2f}[/red]",
            str(data['count'])
        )

    console.print(table)

def print_markdown_report(summary: dict):
    """打印Markdown格式的月度报表"""
    console.print(f"# 月度收支报表")
    console.print(f"## {summary['year']}年{summary['month']}月")
    console.print(f"")
    console.print(f"| 项目 | 金额 |")
    console.print(f"|------|------|")
    console.print(f"| 总收入 | {summary['total_income']:.2f} |")
    console.print(f"| 总支出 | {summary['total_expense']:.2f} |")
    console.print(f"| 净收入 | {summary['net_income']:.2f} |")
    console.print(f"")
    console.print(f"| 分类 | 收入 | 支出 | 记录数 |")
    console.print(f"|------|------|------|--------|")
    for category, data in summary['category_summary'].items():
        console.print(f"| {category} | {data['income']:.2f} | {data['expense']:.2f} | {data['count']} |")

def parse_datetime(datetime_str: str) -> datetime:
    """解析日期时间字符串
    支持的格式：
    - YYYY-MM-DD
    - YYYY-MM-DD HH:MM
    - YYYY-MM-DD HH:MM:SS
    Returns:
        解析后的日期时间对象
    Raises:
        ValueError: 日期时间格式无效
    """
    # 支持的日期时间格式
    formats = [
        "%Y-%m-%d",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d %H:%M:%S"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(datetime_str, fmt)
        except ValueError:
            continue

    raise ValueError(f"无效的日期时间格式：{datetime_str}，支持的格式：YYYY-MM-DD、YYYY-MM-DD HH:MM、YYYY-MM-DD HH:MM:SS")

def parse_tags(tags_str: str) -> list:
    """解析标签字符串
    Args:
        tags_str: 标签字符串，多个标签用逗号分隔
    Returns:
        标签列表
    """
    if not tags_str:
        return []
    return [tag.strip() for tag in tags_str.split(',')]
