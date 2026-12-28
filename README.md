# todo-tracker-api




## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
