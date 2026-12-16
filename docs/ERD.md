# 数据库 ER 图

基于真实模型（`app/db.py`），字段对应上游 `cdagli/flask-api-starter`。

```
authors
  id          INTEGER  PK
  name  String(120) NOT NULL
  surname  String(120) NOT NULL
  created_date DATETIME NOT NULL   (FastAPI 版)
```

| 字段 | 类型 | 约束 | 来源 |
| --- | --- | --- | --- |
| name | String(120) | NOT NULL | 上游模型 |
| surname | String(120) | NOT NULL | 上游模型 |
