# CashLog - 轻量化本地记账/待办CLI工具

CashLog 是一款基于 Python 3.10+ 的轻量化本地记账和待办事项管理 CLI 工具。它提供了简单易用的命令行界面，支持收支记录管理、待办事项管理和月度收支报表生成等功能。

## 主要功能

### 收支管理
- **添加记录**：录入金额（收入为正，支出为负）、分类、标签、备注和时间
- **查询记录**：按月度、分类、标签和收支类型筛选记录
- **月度报表**：生成指定月度的收支汇总和分类占比报表

### 待办管理
- **添加待办**：录入内容、分类、标签和截止时间
- **更新状态**：按 ID 更新待办事项状态（todo/doing/done）
- **查询待办**：按状态、分类、标签和截止时间筛选待办事项

## 技术特点

- **本地存储**：使用 SQLite 数据库本地存储数据，无需网络连接
- **分层设计**：采用数据模型层、业务逻辑层和 CLI 接口层的分层架构，代码结构清晰，易于扩展
- **用户友好**：控制台交互清爽，查询结果和报表用表格展示，操作提示清晰
- **异常处理**：全流程捕获异常，提供直白的错误提示
- **测试覆盖**：核心逻辑单元测试覆盖率≥80%，覆盖边界场景

## 安装和配置

### 环境要求
- Python 3.10+ 
- uv CLI 工具（用于依赖管理）

### 安装步骤

1. **克隆或下载项目**
   ```bash
   git clone <repository-url>
   cd cashlog
   ```

2. **安装依赖**
   ```bash
   uv sync
   ```

## 使用说明

### 基本命令结构

CashLog 的命令结构如下：

```bash
uv run python main.py <command> [options]
```

或者使用更简洁的方式：

```bash
uv run python -m cashlog <command> [options]
```

### 收支记录管理

#### 1. 添加收支记录

命令：
```bash
uv run python main.py record add
```

系统会提示输入以下信息：
- 金额（收入为正，支出为负）
- 分类（必填）
- 标签（多个标签用逗号分隔，可选）
- 备注（可选）
- 创建时间（格式：YYYY-MM-DD HH:MM，可选，默认当前时间）

示例：
```bash
uv run python main.py record add
请输入金额（收入为正，支出为负）: 1000
请输入分类: 工资
请输入标签（多个标签用逗号分隔，可选）: 收入,月度
请输入备注（可选）: 12月工资
请输入创建时间（格式：YYYY-MM-DD HH:MM，可选，默认当前时间）: 2024-12-01 10:00
✅ 收支记录添加成功！ID：1
```

#### 2. 查询收支记录

命令：
```bash
uv run python main.py record query [options]
```

可选参数：
- `--year`：年份，如：2024
- `--month`：月份，如：12
- `--category`：分类
- `--tags`：标签（多个标签用逗号分隔）
- `--record-type`：记录类型：收入/支出

示例：
```bash
# 查询2024年12月的所有收支记录
uv run python main.py record query --year 2024 --month 12

# 查询分类为"餐饮"的支出记录
uv run python main.py record query --category 餐饮 --record-type 支出
```

#### 3. 生成月度收支报表

命令：
```bash
uv run python main.py record report [options]
```

可选参数：
- `--year`：年份，如：2024（默认当前年份）
- `--month`：月份，如：12（默认当前月份）
- `--format-type`：报表格式：text/markdown（默认text）

示例：
```bash
# 生成2024年12月的收支报表（文本格式）
uv run python main.py record report --year 2024 --month 12

# 生成2024年12月的收支报表（Markdown格式）
uv run python main.py record report --year 2024 --month 12 --format-type markdown
```

### 待办事项管理

#### 1. 添加待办事项

命令：
```bash
uv run python main.py todo add
```

系统会提示输入以下信息：
- 待办内容（必填）
- 分类（必填）
- 标签（多个标签用逗号分隔，可选）
- 截止时间（格式：YYYY-MM-DD HH:MM，可选）

示例：
```bash
uv run python main.py todo add
请输入待办内容: 完成项目文档
请输入分类: 工作
请输入标签（多个标签用逗号分隔，可选）: 文档,重要
请输入截止时间（格式：YYYY-MM-DD HH:MM，可选）: 2024-12-15 18:00
✅ 待办事项添加成功！ID：1
```

#### 2. 更新待办事项状态

命令：
```bash
uv run python main.py todo update-status
```

系统会提示输入以下信息：
- 待办事项ID
- 新状态（可选值：todo/doing/done）

示例：
```bash
uv run python main.py todo update-status
请输入待办事项ID: 1
请输入新状态（可选值：todo, doing, done）: doing
✅ 待办事项状态更新成功！ID：1，新状态：进行中
```

#### 3. 查询待办事项

命令：
```bash
uv run python main.py todo query [options]
```

可选参数：
- `--status`：状态（可选值：todo/doing/done）
- `--category`：分类
- `--tags`：标签（多个标签用逗号分隔）
- `--deadline-year`：截止年份，如：2024
- `--deadline-month`：截止月份，如：12

示例：
```bash
# 查询状态为"todo"的待办事项
uv run python main.py todo query --status todo

# 查询分类为"工作"且截止时间在2024年12月的待办事项
uv run python main.py todo query --category 工作 --deadline-year 2024 --deadline-month 12
```

### 其他命令

#### 1. 显示版本信息

命令：
```bash
uv run python main.py version
```

#### 2. 显示帮助信息

命令：
```bash
uv run python main.py help
```

## 数据存储

CashLog 使用 SQLite 数据库本地存储所有数据。数据库文件默认存储在用户主目录下的 `.cashlog` 文件夹中，路径为：

- Windows：`C:\Users\<用户名>\.cashlog\cashlog.db`
- macOS：`/Users/<用户名>/.cashlog/cashlog.db`
- Linux：`/home/<用户名>/.cashlog/cashlog.db`

## 测试

### 运行单元测试

命令：
```bash
uv run python -m pytest tests/ -v
```

### 生成测试覆盖率报告

命令：
```bash
uv run python -m pytest tests/ -v --cov=cashlog --cov-report=html
```

测试覆盖率报告将生成在 `htmlcov` 文件夹中，打开 `index.html` 文件即可查看。

## 扩展开发

CashLog 采用分层架构设计，代码结构清晰，易于扩展。以下是各层的主要职责和扩展方式：

### 1. 数据模型层（cashlog/models/）

主要职责：
- 定义数据模型
- 映射数据库表结构

扩展方式：
- 添加新的模型类来支持新的功能
- 修改现有模型类来扩展数据字段

### 2. 业务逻辑层（cashlog/services/）

主要职责：
- 封装核心业务逻辑
- 处理数据的增删改查操作

扩展方式：
- 添加新的服务类来支持新的功能
- 修改现有服务类来扩展业务逻辑

### 3. CLI 接口层（cashlog/cli/）

主要职责：
- 提供命令行接口
- 处理用户输入和输出

扩展方式：
- 添加新的 CLI 命令来支持新的功能
- 修改现有 CLI 命令来扩展交互方式

## 许可证

CashLog 采用 MIT 许可证，详见 LICENSE 文件。
