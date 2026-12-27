# Quantumult X

[下载初始配置](https://raw.githubusercontent.com/bielaiii/quantumultx_rules/main/QuantumultX.conf) · [查看自定义分流](./local.list)

## 已有手机配置

备份当前配置，在 `[filter_remote]` 开头添加下面这一行。如果已订阅“自有分流”，只替换原来的那一行，保留其他配置。

```ini
https://raw.githubusercontent.com/bielaiii/quantumultx_rules/main/local.list, tag=自有分流, update-interval=86400, opt-parser=false, enabled=true
```

保存后手动刷新一次“自有分流”，以后每 24 小时检查更新。此仓库只通过这条订阅更新自定义分流，手机上的主配置、机场订阅、重写和证书都保持原样。第三方资源仍按各自设置更新。

## 首次配置

导入 [QuantumultX.conf](./QuantumultX.conf) 后在手机上添加机场订阅。整份导入会覆盖已有配置。模板包含远程和本地重写，不含机场订阅、证书和任务。

已有配置若只需恢复重写，请先备份，再合并模板中的 `[rewrite_remote]` 和 `[rewrite_local]`，保留手机上的 `[mitm]`。刷新“自有分流”不会同步这两段。名为 `YouTube` 的停用重写已移除访问令牌，启用前请在手机上配置有效链接。

YouTube 首选“YouTube优选”，在香港、台湾、日本和新加坡节点中按需测延迟，间隔 30 分钟，容差 80 毫秒。Google 默认跟随全球加速。要修改 `[general]`、`[dns]` 或 `[policy]`，请先备份再手动合并。

## 维护规则

直接编辑 [local.list](./local.list)，按 Quantumult X 格式每行写一条规则，提交到 `main` 即可。初始列表只有一条保留域名 `.invalid` 的占位规则，添加实际规则后可删除它。

```ini
host, login.example.com, direct
host-suffix, example.org, 全球加速
host, ads.example.net, reject
```

策略名必须与手机上的策略组一致。仓库公开可读，请勿提交私人配置、凭据或私有域名。
