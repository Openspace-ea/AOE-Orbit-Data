# 访问 AOE 数据

## 1. 本仓库的窗口样例（无需 Token）

- 原始文件：`https://raw.githubusercontent.com/Openspace-ea/AOE-Orbit-Data/main/data/latest.json`
- 用途：展示、说明字段、开发联调、测试夹具。
- 限制：约 20 条窗口样例，不含完整库。

## 2. 源站 API（需要 Token）

- 端点：`GET https://spacemapper.cn/cgi/orbital/aoe/list`
- 鉴权：`Authorization: Bearer <SPACEMAPPER_TOKEN>`
- 常用参数：

| 参数 | 示例 | 说明 |
|---|---|---|
| `channel` | `KY` | AOE 轨道根数产品渠道 |
| `lastUpdate` | `7` | 最近 N 天内更新的记录 |
| `format` | `json` | 返回 JSON |

请求示例：

```bash
curl -fsSL \
  -H "Authorization: Bearer $SPACEMAPPER_TOKEN" \
  "https://spacemapper.cn/cgi/orbital/aoe/list?channel=KY&lastUpdate=7&format=json"
```

响应可能直接是数组，也可能包在 `data` / `items` / `result` / `list` 字段中；本仓库的 `scripts/fetch_aoe.py` 已兼容这两种形式。

Token 申请与完整参数说明：

- Token 文档：<https://spacemapper.cn/help/helpinfo/603/>
- 清单 API 文档：<https://spacemapper.cn/help/helpinfo/1613/>
- 完整检索页面：<https://spacemapper.cn/zh-cn/satellite/orbital/search?lastUpdate=7&pageIndex=1&pageSize=20&channel=KY>

## 3. 安全与合规

- Token 只能通过环境变量或 GitHub Secrets 注入，禁止写入代码、提交记录、Issue 或日志。
- 请遵守 SpaceMapper 的调用频率与使用条款；不要绕过配额批量抓取。
- 本仓库只分发绿色层窗口样例，不包含 yellow / red 层数据、请求码或完整数据库。详见 [`../DATA_LICENSE.md`](../DATA_LICENSE.md)。

## 4. 更新流程

1. 在仓库 Secrets 中配置 `SPACEMAPPER_TOKEN`（本轮已约定启用 Actions 自动更新）。
2. GitHub Actions 按 `update-data.yml` 定时执行：拉取 → 规范化 → 校验 → 有变化才提交。
3. 本地手动更新命令：

```bash
export SPACEMAPPER_TOKEN="<your-token>"
python scripts/fetch_aoe.py --out data/latest.json
python scripts/validate.py data/latest.json
```

4. 也可在 Actions 页面选择 `Update AOE sample snapshot` → `Run workflow` 手动触发。
