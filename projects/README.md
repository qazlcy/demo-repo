# 项目说明（里程碑）

建议在 `projects/` 下为每个项目新建一个目录，例如：

```
projects/
  todo_cli/
    README.md
    todo_cli.py
  log_analyzer/
    README.md
    log_analyzer.py
```

## 项目 A：命令行待办清单（推荐先做）

能力覆盖：

- 函数拆分与模块化
- `pathlib` 文件读写
- `json` 数据持久化
- 基本异常处理与输入校验

建议功能（按顺序做）：

- `add <title>`
- `list`
- `done <id>`
- `remove <id>`
- 数据保存到 `data.json`

## 项目 B：日志分析器

输入：一份日志文件（你可以自己生成一些样例）

输出：

- 按级别统计数量（INFO/WARN/ERROR）
- 按时间窗口聚合（例如按天）
- 输出为 JSON/CSV 二选一

## 项目 C：接口调用小工具

能力覆盖：

- `urllib.request` 或 `http.client`（只用标准库也能做）
- JSON 解析
- 错误处理与重试策略（概念即可）

建议从公开 API 入手，避免需要鉴权的场景。

