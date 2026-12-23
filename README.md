# AOE-Orbit-Data

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Data](https://img.shields.io/badge/data-SpaceMapper%20AOE-yellow.svg)](DATA_LICENSE.md)

OSEA（开源太空生态）AOE 轨道数据窗口仓库：提供 AOE 轨道根数产品（`channel=KY`）的窗口样例快照、字段 Schema、获取脚本、文档与示例。

> 本仓库仅提供**窗口样例**，不是完整 AOE 数据库。完整检索、Token 申请与 API 服务请前往 [太空地图 SpaceMapper](https://spacemapper.cn)。

> **Token 使用原则**：本仓库与官网均不提供公共 Token，也不提供 API 代理。任何需要调用 SpaceMapper API 获取数据的用户，请**自行在 SpaceMapper 注册并申请自己的 Token**。仓库 Actions 中配置的 `SPACEMAPPER_TOKEN` 仅供维护者定时更新 `data/latest.json` 窗口样例，不会向用户公开或共享。

- 官网页面：<https://openspace-ea.com/opensource/data/aoe/>
- 源站完整检索：<https://spacemapper.cn/zh-cn/satellite/orbital/search?lastUpdate=7&pageIndex=1&pageSize=20&channel=KY>
- 源站 Token 文档：<https://spacemapper.cn/help/helpinfo/603/>
- 源站 API 文档：<https://spacemapper.cn/help/helpinfo/1613/>

## 仓库内容

| 路径 | 说明 |
|---|---|
| `data/latest.json` | 最近一次成功拉取的窗口样例快照（约 20 条，含 `snapshot_utc`） |
| `schema/aoe-snapshot.schema.json` | 快照 JSON Schema（draft-07） |
| `scripts/fetch_aoe.py` | 从 SpaceMapper 拉取并规范化快照（仅 Python 标准库） |
| `scripts/validate.py` | 快照校验脚本（零第三方依赖） |
| `docs/data-schema.md` | 字段定义、单位、时间约定与注意事项 |
| `docs/access.md` | Token、API 端点、请求示例与使用边界 |
| `docs/faq.md` | 常见问题 |
| `examples/` | Python / Node.js / curl 使用示例 |
| `.github/workflows/` | 定时更新数据与 PR 校验工作流 |

## 快速开始

直接读取仓库中的样例快照：

```bash
curl -fsSL https://raw.githubusercontent.com/Openspace-ea/AOE-Orbit-Data/main/data/latest.json
```

本地校验快照：

```bash
python scripts/validate.py data/latest.json
```

从源站更新快照（使用**你自己在 SpaceMapper 申请的 Token**，通过环境变量 `SPACEMAPPER_TOKEN` 传入，禁止写入代码或提交到仓库）：

```bash
export SPACEMAPPER_TOKEN="<your-token>"
python scripts/fetch_aoe.py --out data/latest.json
python scripts/validate.py data/latest.json
```

## 数据字段摘要

每条记录的核心字段如下，完整定义见 [`docs/data-schema.md`](docs/data-schema.md)：

| 字段 | 含义 | 单位/格式 |
|---|---|---|
| `aoeId` / `noradId` | AOE 编号 / NORAD 编号 | 字符串 |
| `objectId` | 国际标识（COSPAR ID） | 字符串，如 `2025-024A` |
| `name` | 空间物体名称 | 字符串 |
| `launchDate` | 发射日期 | `YYYY-MM-DD`，可能为空 |
| `updated` | 源站轨道数据更新时间 | `YYYY-MM-DD HH:MM:SS` |
| `period` | 轨道周期 | 分钟 |
| `inclination` | 轨道倾角 | 度 |
| `perigee` / `apogee` | 近地点 / 远地点高度 | 千米 |
| `eccentricity` | 偏心率 | 无量纲 |
| `raan` | 升交点赤经（RAAN） | 度 |

## 自动更新

仓库通过 GitHub Actions 定时任务（每 3 天 03:00 UTC，可手动触发）执行：

1. 使用仓库 Secret `SPACEMAPPER_TOKEN` 调用 SpaceMapper AOE 清单 API（`channel=KY&lastUpdate=7&format=json`）；
2. 规范化字段并覆盖写入 `data/latest.json`；
3. 运行 `scripts/validate.py` 校验；
4. 仅在数据变化时提交 `chore(data): update AOE snapshot`。

配置方式：由仓库维护者在 `Settings → Secrets and variables → Actions` 中添加 `SPACEMAPPER_TOKEN`。该 Secret 仅用于更新本仓库窗口样例，不向用户分发，也不可用于替用户代取数据。未配置该 Secret 时工作流会明确失败，不会写入空数据。

## 数据版权与许可

- **代码与文档**：Apache-2.0，见 [`LICENSE`](LICENSE)。
- **数据**：AOE 轨道数据来自太空地图 SpaceMapper，版权与使用条款归源站所有；本仓库仅包含绿层窗口样例，具体边界见 [`DATA_LICENSE.md`](DATA_LICENSE.md) 与 [`NOTICE.md`](NOTICE.md)。
- 本仓库不包含 yellow / red 层数据、请求码或完整数据库。

## Contributing / Security

- 贡献流程见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。
- 安全问题请勿公开提 Issue，见 [`SECURITY.md`](SECURITY.md)。

---

## English

**AOE-Orbit-Data** is the OSEA window repository for the SpaceMapper AOE orbital-element product (`channel=KY`). It ships a small sample snapshot (`data/latest.json`, ~20 rows), a JSON Schema, fetch/validation scripts, documentation and usage examples.

This is a **window sample only**, not the full AOE catalog. Full search, tokens and API services remain on [SpaceMapper](https://spacemapper.cn).

> **Token policy**: Neither this repository nor the OSEA website provides a shared token or an API proxy. If you need to call the SpaceMapper API, register on SpaceMapper and apply for **your own token**. The `SPACEMAPPER_TOKEN` repository secret is used only by maintainers to refresh the window sample in `data/latest.json`; it is never shared with users.

### Quick start

```bash
# Read the committed sample snapshot
curl -fsSL https://raw.githubusercontent.com/Openspace-ea/AOE-Orbit-Data/main/data/latest.json

# Validate locally
python scripts/validate.py data/latest.json

# Refresh from source (use your own token from SpaceMapper, via environment variable only)
export SPACEMAPPER_TOKEN="<your-token>"
python scripts/fetch_aoe.py --out data/latest.json
python scripts/validate.py data/latest.json
```

### Automation

A scheduled GitHub Actions workflow (every 3 days at 03:00 UTC, plus manual dispatch) fetches `channel=KY` data with the `SPACEMAPPER_TOKEN` repository secret, normalizes fields, validates the snapshot and commits `data/latest.json` when it changes. This secret is maintainer-only for refreshing the sample snapshot; it is not a public token or API proxy for users.

### Licensing

- Code and documentation: Apache-2.0 (`LICENSE`).
- Data: © SpaceMapper, provided as a green-tier window sample only; see `DATA_LICENSE.md` and `NOTICE.md`. No yellow/red-tier data or full catalog is redistributed here.

### Links

- Official page: <https://openspace-ea.com/opensource/data/aoe/>
- Source catalog: <https://spacemapper.cn/zh-cn/satellite/orbital/search?lastUpdate=7&pageIndex=1&pageSize=20&channel=KY>
- Token docs: <https://spacemapper.cn/help/helpinfo/603/>
- API docs: <https://spacemapper.cn/help/helpinfo/1613/>
