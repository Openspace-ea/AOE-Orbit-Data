# FAQ

## 这个仓库是完整 AOE 数据库吗？

不是。`data/latest.json` 只是 `channel=KY` 最近更新筛选出的约 20 条窗口样例，用于展示、字段说明和开发集成。完整库、检索、Token 与 API 服务由 [太空地图 SpaceMapper](https://spacemapper.cn) 提供。

## AOE 和编目数据（Catalog）有什么区别？

- AOE 是本仓库覆盖的轨道根数产品（`channel=KY`），字段以周期、倾角、近/远地点、偏心率、RAAN 等轨道要素为主。
- 编目数据是 SpaceMapper 整编多源渠道数据（`source=MIXED`）后的目录产品，属于另一个数据口径，不在本仓库范围内。

## 数据多久更新一次？

GitHub Actions 每 3 天 03:00 UTC 自动更新一次，也支持手动触发。实际 `snapshot_utc` 见 `data/latest.json`。

## 为什么只有 20 条？

这是生态窗口样例的既定范围，既满足展示与联调，也遵守源站数据授权边界。需要更多数据请走 SpaceMapper 官方 API。

## 如何申请 Token？可以共用你们的 Token 吗？

不可以共用。每个用户都需要自行到 [太空地图 SpaceMapper](https://spacemapper.cn) 注册账号，并按照 Token 文档申请自己的 Token：<https://spacemapper.cn/help/helpinfo/603/>。

本仓库和 OSEA 官网不提供公共 Token、共享 Token 或 API 代理；维护者配置在仓库 Actions 中的 `SPACEMAPPER_TOKEN` 仅用于定时更新窗口样例，不会向用户公开。申请到自己的 Token 后，请只放在本地环境变量（或你自己 Fork 仓库的 Secrets）中，不要写入代码或分享给他人。

## `launchDate` 为什么有时为空？

源站清单 API 不一定返回发射日期，脚本会尽量沿用同一 NORAD 编号的历史值；没有历史值时为空字符串。该字段仅作展示参考。

## `updated` 是 UTC 吗？

字段直接格式化了源站 `EPOCH` 字符串（去掉 `T`），脚本未做时区换算；请把它视为源站历元时间，与 SpaceMapper 页面保持一致理解。

## 可以用于商业项目吗？

代码与文档为 Apache-2.0；数据版权归 SpaceMapper，本仓库只提供绿色层窗口样例。商业使用或大规模分发请直接联系 SpaceMapper 获取授权，详见 [`../DATA_LICENSE.md`](../DATA_LICENSE.md)。

## 发现数据显示错误怎么办？

请用数据问题模板提交 Issue，附上 `noradId`、字段名、当前值和源站对照截图或链接；不要直接提交来源不明的批量数据。
