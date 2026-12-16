# 数据库 ER 图

基于真实模型（`app/db.py`），字段对应上游 `lymanny/FastAPI-CRUD-Todo`。

```
todos
  id          INTEGER  PK
  title  String(255) NOT NULL
  description  String(255) NOT NULL
  created_date DATETIME NOT NULL   (FastAPI 版)
```

| 字段 | 类型 | 约束 | 来源 |
| --- | --- | --- | --- |
| title | String(255) | NOT NULL | 上游模型 |
| description | String(255) | NOT NULL | 上游模型 |
