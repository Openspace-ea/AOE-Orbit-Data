# AOE 快照数据 Schema 说明

本文档说明 `data/latest.json` 的字段含义、单位、取值约定与已知限制。机器可读的契约见 [`../schema/aoe-snapshot.schema.json`](../schema/aoe-snapshot.schema.json)。

## 1. 顶层结构

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `source_name` | string | 是 | 数据源名称，当前为 `太空地图 SpaceMapper` |
| `source_product` | string | 是 | 产品名称，当前为 `AOE 轨道库` |
| `channel` | string | 是 | 渠道标识，当前为 `KY` |
| `snapshot_utc` | string | 是 | 快照生成时间，ISO 8601 UTC，格式 `YYYY-MM-DDTHH:MM:SSZ` |
| `note_zh` / `note_en` | string | 否 | 中英文免责声明 |
| `links` | object | 否 | 源站链接：`catalog`（完整检索）、`token_docs`（Token 文档）、`aoe_api_docs`（清单 API 文档） |
| `items` | array | 是 | 记录列表，至少 1 条 |

## 2. 记录字段（`items[]`）

| 字段 | 类型 | 必填 | 单位/格式 | 说明 |
|---|---|---|---|---|
| `aoeId` | string | 是 | 数字字符串 | AOE 编号，当前与 `noradId` 一致 |
| `noradId` | string | 是 | 数字字符串 | NORAD 编目编号 |
| `objectId` | string | 是 | 字符串 | 国际标识（COSPAR ID），如 `2025-024A` |
| `name` | string | 是 | 字符串 | 空间物体名称 |
| `launchDate` | string | 否 | `YYYY-MM-DD` 或空字符串 | 发射日期；源站 API 未返回时可能沿用历史值或为空 |
| `updated` | string | 是 | `YYYY-MM-DD HH:MM:SS` | 源站 `EPOCH` 字段格式化结果，表示该条轨道根数的历元/更新时间 |
| `period` | number | 否 | 分钟 (min) | 轨道周期 |
| `inclination` | number | 否 | 度 (°) | 轨道倾角，取值 0–180 |
| `perigee` | number | 否 | 千米 (km) | 近地点高度 |
| `apogee` | number | 否 | 千米 (km) | 远地点高度 |
| `eccentricity` | number | 否 | 无量纲 | 偏心率，取值 0–1 |
| `raan` | number | 否 | 度 (°) | 升交点赤经（RAAN），取值 0–360 |

缺失的数值字段可能不出现（而不是 `null`），使用方应按可选字段处理。

## 3. 时间约定

- `snapshot_utc`：脚本运行时的 UTC 时间。
- `updated`：直接取源站 `EPOCH` 字符串前 19 位并把 `T` 替换为空格，**未做时区换算**；引用为“UTC”是显示口径，实际应与 SpaceMapper 源站历元字段对照使用。
- `launchDate`：仅作展示参考，可能缺失。

## 4. 数值精度

- 快照保留源站返回的浮点值，不做额外四舍五入。
- 网页展示时按列格式化（如周期 3 位小数、偏心率 7 位小数）；分析计算请直接读取原始 JSON 数值。

## 5. 窗口样例限制

- `items` 只包含 `channel=KY` 最近更新筛选的前约 20 条，**不是完整在轨目录**。
- `snapshot_utc` 表示本仓库最近一次成功更新的时间，不代表每条记录的更新时间。
- 需要完整数据、历史序列或按轨道参数检索，请使用 SpaceMapper 官方 API（见 [`access.md`](access.md)）。

## 6. 版本与兼容性

- Schema 以 `schema/aoe-snapshot.schema.json`（JSON Schema draft-07）为准。
- 新增字段保持向后兼容；删除或改变已有字段语义需通过 PR 说明并在本文档更新。
- 每次变更后运行 `python scripts/validate.py data/latest.json` 校验。
