# 数据许可与使用边界 / Data License and Usage Boundaries

本文件适用于本仓库中的**数据文件**（`data/*.json` 及其派生的数据快照），与代码和文档所采用的 Apache-2.0 许可分开。

## 1. 数据来源与版权

- AOE 轨道数据来源于 **太空地图 SpaceMapper**（<https://spacemapper.cn>）。
- 数据版权与源站使用条款归 SpaceMapper 所有；本仓库不主张对原始数据的任何所有权。
- 本仓库仅保存 `channel=KY` 的**绿色层窗口样例**（约 20 条），用于生态展示、字段说明、互操作示例与研究参考。

## 2. 允许的使用方式

- 在署名并保留回链的前提下，引用、展示和分析本仓库中的窗口样例；
- 用于文档、教程、测试夹具（fixtures）与开源项目集成示例；
- 基于本仓库脚本向 SpaceMapper 申请 Token 并按照源站条款获取完整数据。

## 3. 限制

- 不得将本仓库样例声称为完整 AOE 数据库或官方权威星历；
- 不得尝试绕过 SpaceMapper 的 Token / API 机制批量抓取或再分发完整数据库；
- 本仓库不包含且不得提交 yellow / red 层数据、请求码、受控载荷数据或在轨密钥；
- 如需商业使用或大规模分发，请直接联系 SpaceMapper 获取授权。

## 4. 署名要求

引用本仓库数据时，请注明：

> Data source: SpaceMapper (太空地图) AOE orbital data, <https://spacemapper.cn>, accessed via OSEA AOE-Orbit-Data window repository.

## 5. 免责声明

窗口样例按“现状”提供，不作任何明示或默示的准确性、完整性或适用性保证；轨道数据会随时间变化，使用前请以 SpaceMapper 源站最新数据为准。

---

## English

This file governs the **data files** in this repository (`data/*.json` and derived snapshots), separately from the Apache-2.0 license that covers code and documentation.

- AOE orbital data originates from SpaceMapper (<https://spacemapper.cn>); copyright and terms of service remain with SpaceMapper.
- This repository contains only a green-tier window sample (`channel=KY`, ~20 rows) for demonstration, schema documentation, interoperability examples and research reference.
- You may cite, display and analyze the window sample with attribution and a link back to SpaceMapper.
- You may not present the sample as a complete catalog, bypass SpaceMapper's token/API controls, redistribute full datasets, or include yellow/red-tier data, request codes, controlled payload data or in-orbit keys.
- For commercial use or large-scale redistribution, obtain authorization directly from SpaceMapper.
- The sample is provided "as is", without warranty of accuracy or completeness; always verify against the latest data on SpaceMapper.
