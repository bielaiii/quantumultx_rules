# Quantumult X

[下载初始配置](https://raw.githubusercontent.com/bielaiii/quantumultx_rules/main/QuantumultX.conf) · [编辑分流](./local.list) · [编辑重写](./rewrite.conf) · [查看生成状态](https://github.com/bielaiii/quantumultx_rules/actions/workflows/rewrite.yml)

## 已有手机配置

先备份当前配置。以下两行分别放到已有的同名区块里，每个地址只保留一份。不要重复添加区块标题，也不要覆盖其他分流、机场订阅或证书。

```ini
[filter_remote]
https://raw.githubusercontent.com/bielaiii/quantumultx_rules/main/local.list, tag=自有分流, update-interval=86400, opt-parser=false, enabled=true

[rewrite_remote]
https://raw.githubusercontent.com/bielaiii/quantumultx_rules/main/rewrite.snippet, tag=自有重写, update-interval=86400, opt-parser=false, enabled=true
```

从旧模板迁移时，先停用旧的 5 个重写订阅（小红书、贴吧、墨鱼去开屏、微博轻享版、重写），并注释掉 `[rewrite_local]` 里原来的 Google 中国跳转。这些规则已合并到“自有重写”。保留自己另外添加的规则和 `[mitm]`。保存后手动刷新“自有重写”，确认正常再删除旧条目。遇到问题可停用新订阅并恢复备份。

手机每 24 小时检查两个资源，互不覆盖。更新不会替换主配置。HTTPS 重写需要手机上已配置相应的 MITM 证书和信任设置。

## 维护重写

只编辑 [rewrite.conf](./rewrite.conf)，提交到 `main`。手机订阅的是自动生成的 [rewrite.snippet](./rewrite.snippet)，直接编辑生成文件会被下一次构建覆盖。

- 自定义规则写在文件开头。HTTPS 规则按需补充 `hostname`。
- 用 `enabled=true` 或 `enabled=false` 控制来源。新增一行的格式是 `https://example.org/example.snippet, tag=名称, enabled=true`。
- 仅支持公开的原生 Quantumult X 重写片段。旧配置中停用的其他格式、带解析器参数的条目或需要令牌的来源仅供参考，不能直接开启。请勿向公开仓库提交凭据。
- GitHub Actions 在修改来源、生成脚本或工作流后运行，也会每天定时检查上游。可以在 Actions 页面手动运行。构建成功后仅在内容变化时提交生成文件。任一启用来源拉取失败或无法解析时，保留上次成功版本。
- 合并按自定义规则在前、远程来源从上到下的顺序，去除完全重复的规则并合并主机名。只提取 `url`、`url-and-header` 和 `hostname`，不把混合资源里的分流指令写入自定义分流。只启用信任的来源，远程脚本和主机名可能随上游更新。
- 当前启用来源来自 [fmz200](https://github.com/fmz200/wool_scripts) 和 [墨鱼 ddgksf2013](https://github.com/ddgksf2013/Rewrite)。完整来源地址见重写配置。可在本地运行 `python3 scripts/build_rewrite.py` 预览。

## 首次配置

导入 [QuantumultX.conf](./QuantumultX.conf) 后在手机上添加机场订阅。模板已引用两个独立资源，不含机场订阅、证书和任务。整份导入会覆盖已有配置。

YouTube 首选“YouTube优选”，在香港、台湾、日本和新加坡节点中按需测延迟，间隔 30 分钟，容差 80 毫秒。Google 默认跟随全球加速。要修改 `[general]`、`[dns]` 或 `[policy]`，请先备份再手动合并。

## 维护分流

直接编辑 [local.list](./local.list)，按 Quantumult X 格式每行写一条规则，提交到 `main` 即可。初始列表只有一条保留域名 `.invalid` 的占位规则，添加实际规则后可删除它。

```ini
host, login.example.com, direct
host-suffix, example.org, 全球加速
host, ads.example.net, reject
```

策略名必须与手机上的策略组一致。仓库公开可读，请勿提交私人配置、凭据或私有域名。
