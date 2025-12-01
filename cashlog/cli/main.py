import typer
from cashlog.cli.record_cli import app as record_app
from cashlog.cli.todo_cli import app as todo_app
from rich.console import Console
from rich.panel import Panel

console = Console()

app = typer.Typer(
    name="cashlog",
    help="轻量化本地记账/待办CLI工具",
    add_completion=True,
)

# 注册子命令
app.add_typer(record_app, name="record")
app.add_typer(todo_app, name="todo")

@app.command(help="显示工具版本信息")
def version():
    """显示工具版本信息"""
    version_info = Panel(
        """
        CashLog v1.0.0
        轻量化本地记账/待办CLI工具
        
        支持的功能：
        - 收支记录管理（添加、查询）
        - 待办事项管理（添加、更新状态、查询）
        - 月度收支报表生成
        
        数据存储：本地SQLite数据库
        路径：用户主目录/.cashlog/cashlog.db
        """,
        title="版本信息",
        border_style="magenta"
    )
    console.print(version_info)

@app.command(help="显示工具帮助信息")
def help():
    """显示工具帮助信息"""
    console.print(app.get_help(console))

if __name__ == "__main__":
    app()
