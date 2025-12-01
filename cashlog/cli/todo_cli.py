import typer
from cashlog.services.todo_service import TodoService
from cashlog.models.base import get_db, init_db
from cashlog.cli.utils import (
    print_success, print_error, print_info, print_todo_table,
    parse_datetime, parse_tags
)
from cashlog.models.todo import TODO_STATUS

app = typer.Typer(name="todo", help="待办事项管理命令")

@app.command(help="添加待办事项")
def add(
    content: str = typer.Option(None, help="待办内容"),
    category: str = typer.Option(None, help="分类"),
    tags: str = typer.Option(None, help="标签（多个标签用逗号分隔，可选）"),
    deadline: str = typer.Option(None, help="截止时间（格式：YYYY-MM-DD HH:MM，可选）"),
):
    """添加待办事项命令"""
    try:
        # 交互式输入
        if content is None:
            content = input("请输入待办内容：").strip()
        if category is None:
            category = input("请输入分类：").strip()
        if tags is None:
            tags_input = input("请输入标签（多个标签用逗号分隔，可选）：").strip()
            tags = tags_input if tags_input else None
        if deadline is None:
            deadline_input = input("请输入截止时间（格式：YYYY-MM-DD HH:MM，可选）：").strip()
            deadline = deadline_input if deadline_input else None

        # 初始化数据库
        init_db()

        # 解析截止时间
        if deadline:
            deadline = parse_datetime(deadline)

        # 获取数据库会话
        with next(get_db()) as db:
            # 创建服务实例
            todo_service = TodoService(db)

            # 添加待办事项
            todo = todo_service.add_todo(
                content=content,
                category=category,
                tags=tags,
                deadline=deadline
            )

        print_success(f"待办事项添加成功！ID：{todo.id}")

    except Exception as e:
        print_error(f"添加待办事项失败：{str(e)}")

@app.command(help="更新待办事项状态")
def update_status(
    todo_id: int = typer.Option(..., prompt="请输入待办事项ID", help="待办事项ID"),
    status: str = typer.Option(..., prompt=f"请输入新状态（可选值：{', '.join(TODO_STATUS.keys())}）", help="新状态"),
):
    """更新待办事项状态命令"""
    try:
        # 初始化数据库
        init_db()

        # 获取数据库会话
        with next(get_db()) as db:
            # 创建服务实例
            todo_service = TodoService(db)

            # 更新状态
            todo = todo_service.update_todo_status(
                todo_id=todo_id,
                status=status
            )

        print_success(f"待办事项状态更新成功！ID：{todo.id}，新状态：{todo.status_name}")

    except Exception as e:
        print_error(f"更新待办事项状态失败：{str(e)}")

@app.command(help="查询待办事项")
def query(
    status: str = typer.Option(None, help=f"状态（可选值：{', '.join(TODO_STATUS.keys())}）"),
    category: str = typer.Option(None, help="分类"),
    tags: str = typer.Option(None, help="标签（多个标签用逗号分隔）"),
    deadline_year: int = typer.Option(None, help="截止年份，如：2024"),
    deadline_month: int = typer.Option(None, help="截止月份，如：12"),
):
    """查询待办事项命令"""
    try:
        # 初始化数据库
        init_db()

        # 解析标签
        tag_list = parse_tags(tags)

        # 获取数据库会话
        with next(get_db()) as db:
            # 创建服务实例
            todo_service = TodoService(db)

            # 查询待办事项
            todos = todo_service.get_todos(
                status=status,
                category=category,
                tags=tag_list,
                deadline_year=deadline_year,
                deadline_month=deadline_month
            )

        # 打印待办事项表格
        print_todo_table(todos)

    except Exception as e:
        print_error(f"查询待办事项失败：{str(e)}")
