# todo-tracker-api

基于真实开源项目 [`lymanny/FastAPI-CRUD-Todo`](https://github.com/lymanny/FastAPI-CRUD-Todo) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：lymanny
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

## 真实改造点

上游的 list 端点直接返回全表且没有自动化测试；数据模型中的 enum/due_date 依赖特定枚举与日期解析，跨环境复现成本高。

具体改动：保留上游 Todo 资源语义，替换为基础字段的可复现 SQLite 模型，加入 created_date 索引、服务端分页与总数端点、真实集成测试与压测。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
