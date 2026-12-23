# 访问 AOE 数据

## 1. 本仓库的窗口样例（无需 Token）

- 原始文件：`https://raw.githubusercontent.com/Openspace-ea/AOE-Orbit-Data/main/data/latest.json`
- 用途：展示、说明字段、开发联调、测试夹具。
- 限制：约 20 条窗口样例，不含完整库。

## 2. 源站 API（需要你自己的 Token）

> **每个用户必须自行在 SpaceMapper 注册并申请 Token。** 本仓库与 OSEA 官网不提供公共 Token、共享 Token 或 API 代理服务；请勿向他人索取或借用维护者的 Token。仓库 Actions 中的 `SPACEMAPPER_TOKEN` Secret 仅用于定时更新本仓库的窗口样例，不会对外公开。

- 端点：`GET https://spacemapper.cn/cgi/orbital/aoe/list`
- 鉴权：`Authorization: Bearer <你的 SPACEMAPPER_TOKEN>`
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

Token 申请方式：先到 SpaceMapper 官网注册账号，再按 Token 文档申请属于你自己的 Token。完整参数说明：

- Token 文档：<https://spacemapper.cn/help/helpinfo/603/>
- 清单 API 文档：<https://spacemapper.cn/help/helpinfo/1613/>
- 完整检索页面：<https://spacemapper.cn/zh-cn/satellite/orbital/search?lastUpdate=7&pageIndex=1&pageSize=20&channel=KY>

## 3. 安全与合规

- 你自己的 Token 只能通过本地环境变量（或你自己 Fork 仓库的 GitHub Secrets）注入，禁止写入代码、提交记录、Issue 或日志。
- 不要将 Token 分享给他人，也不要使用他人的 Token；每个用户应使用自己在 SpaceMapper 申请的 Token。
- 请遵守 SpaceMapper 的调用频率与使用条款；不要绕过配额批量抓取。
- 本仓库只分发绿色层窗口样例，不包含 yellow / red 层数据、请求码或完整数据库。详见 [`../DATA_LICENSE.md`](../DATA_LICENSE.md)。

## 4. 更新流程

### 维护者更新窗口样例

1. 由仓库维护者在仓库 Secrets 中配置 `SPACEMAPPER_TOKEN`（仅用于更新 `data/latest.json`）。
2. GitHub Actions 按 `update-data.yml` 定时执行：拉取 → 规范化 → 校验 → 有变化才提交。
3. 也可由维护者在 Actions 页面选择 `Update AOE sample snapshot` → `Run workflow` 手动触发。

### 用户自行拉取数据

如果你 Fork 了本仓库并希望自己更新快照，请注册 SpaceMapper 并申请你自己的 Token，然后：

```bash
export SPACEMAPPER_TOKEN="<你自己申请的 Token>"
python scripts/fetch_aoe.py --out data/latest.json
python scripts/validate.py data/latest.json
```

或者按 [`../examples/curl.sh`](../examples/curl.sh) 直接调用源站 API 使用你自己的 Token 获取数据。
