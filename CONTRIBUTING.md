# Contributing

感谢参与 OSEA 开源太空生态建设。

## 可以贡献什么

- 文档改进：字段说明、示例、FAQ、英文翻译；
- 工具改进：`scripts/fetch_aoe.py`、`scripts/validate.py`、示例代码；
- 数据问题反馈：通过 Issue 模板报告字段或数值问题，并附上 SpaceMapper 源站对照信息；
- Schema 兼容性建议。

## 不可以贡献什么

- 包含 `SPACEMAPPER_TOKEN`、请求码、账号密码或任何密钥的内容；
- yellow / red 层数据、受控载荷数据或在轨密钥；
- 来源不明或未经授权的批量轨道数据；
- 把窗口样例扩充为完整库的改动（完整库请走 SpaceMapper 官方 API）。

## 提交流程

1. 新建分支：`feat/...`、`fix/...` 或 `docs/...`；
2. 修改后本地校验：

```bash
python scripts/validate.py data/latest.json
python -m py_compile scripts/fetch_aoe.py scripts/validate.py examples/python/load_and_filter.py
```

3. 提交 PR，说明改动目的与验证方式；
4. 涉及数据字段或 Schema 的变更，需同步更新 `docs/data-schema.md` 与 `schema/aoe-snapshot.schema.json`。

## 数据更新

`data/latest.json` 由 GitHub Actions 定时更新，通常不需要手动修改。手动更新时请使用环境变量注入 Token，不要写入脚本或配置文件。
