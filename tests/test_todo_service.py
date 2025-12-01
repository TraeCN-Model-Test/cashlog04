import pytest
from datetime import datetime
from cashlog.services.todo_service import TodoService
from cashlog.models.todo import Todo, TODO_STATUS

class TestTodoService:
    """待办事项服务单元测试"""

    def test_add_todo(self, test_todo_service, test_db):
        """测试添加待办事项"""
        # 添加待办事项
        todo = test_todo_service.add_todo(
            content="完成项目文档",
            category="工作",
            tags="文档, 重要",
            deadline=datetime(2024, 12, 15, 18, 0, 0)
        )

        # 验证待办事项是否添加成功
        assert todo.id is not None
        assert todo.content == "完成项目文档"
        assert todo.category == "工作"
        assert todo.tags == "文档,重要"
        assert todo.deadline == datetime(2024, 12, 15, 18, 0, 0)
        assert todo.status == "todo"


        # 添加没有截止时间的待办事项
        todo = test_todo_service.add_todo(
            content="买 groceries",
            category="生活",
            tags="日常, 购物"
        )

        # 验证待办事项是否添加成功
        assert todo.id is not None
        assert todo.content == "买 groceries"
        assert todo.category == "生活"
        assert todo.tags == "日常,购物"
        assert todo.deadline is None
        assert todo.status == "todo"

    def test_update_todo_status(self, test_todo_service, test_db):
        """测试更新待办事项状态"""
        # 添加待办事项
        todo = test_todo_service.add_todo(
            content="完成项目文档",
            category="工作",
            tags="文档, 重要",
            deadline=datetime(2024, 12, 15, 18, 0, 0)
        )

        # 测试更新为进行中状态
        updated_todo = test_todo_service.update_todo_status(todo.id, "doing")
        assert updated_todo.id == todo.id
        assert updated_todo.status == "doing"

        # 测试更新为已完成状态
        updated_todo = test_todo_service.update_todo_status(todo.id, "done")
        assert updated_todo.id == todo.id
        assert updated_todo.status == "done"

        # 测试更新为无效状态
        with pytest.raises(ValueError):
            test_todo_service.update_todo_status(todo.id, "invalid")

        # 测试更新不存在的待办事项
        with pytest.raises(ValueError):
            test_todo_service.update_todo_status(999, "doing")

    def test_get_todos(self, test_todo_service, test_db):
        """测试查询待办事项"""
        # 添加测试数据
        todo1 = test_todo_service.add_todo(
            content="完成项目文档",
            category="工作",
            tags="文档, 重要",
            deadline=datetime(2024, 12, 15, 18, 0, 0)
        )

        todo2 = test_todo_service.add_todo(
            content="买 groceries",
            category="生活",
            tags="日常, 购物",
            deadline=datetime(2024, 12, 10, 18, 0, 0)
        )

        todo3 = test_todo_service.add_todo(
            content="锻炼身体",
            category="健康",
            tags="运动, 日常"
        )

        # 更新todo1为进行中状态
        test_todo_service.update_todo_status(todo1.id, "doing")

        # 更新todo2为已完成状态
        test_todo_service.update_todo_status(todo2.id, "done")

        # 测试查询所有待办事项
        todos = test_todo_service.get_todos()
        assert len(todos) == 3

        # 测试按状态查询
        todos = test_todo_service.get_todos(status="todo")
        assert len(todos) == 1
        assert todos[0].id == todo3.id

        todos = test_todo_service.get_todos(status="doing")
        assert len(todos) == 1
        assert todos[0].id == todo1.id

        todos = test_todo_service.get_todos(status="done")
        assert len(todos) == 1
        assert todos[0].id == todo2.id

        # 测试按分类查询
        todos = test_todo_service.get_todos(category="工作")
        assert len(todos) == 1
        assert todos[0].id == todo1.id

        # 测试按标签查询
        todos = test_todo_service.get_todos(tags=["日常"])
        assert len(todos) == 2

        # 测试按截止年份查询
        todos = test_todo_service.get_todos(deadline_year=2024)
        assert len(todos) == 2

        # 测试按截止月份查询
        todos = test_todo_service.get_todos(deadline_year=2024, deadline_month=12)
        assert len(todos) == 2

        # 测试按截止月份和状态查询
        todos = test_todo_service.get_todos(status="done", deadline_year=2024, deadline_month=12)
        assert len(todos) == 1
        assert todos[0].id == todo2.id
