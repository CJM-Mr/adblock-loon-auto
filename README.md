# adblock-loon-auto

自动从 [217heidai/adblockfilters](https://github.com/217heidai/adblockfilters) 的 Loon 精简规则生成内联模块，每 8 小时更新一次。

## 模块地址

```
https://raw.githubusercontent.com/CJM-Mr/adblock-loon-auto/main/adblock-loon-lite.module
```

填进 App 的模块「链接」即可。

## 说明

- 上游：`https://raw.githubusercontent.com/217heidai/adblockfilters/dist/adblockloonlite.list`
- 生成：`scripts/build.py` 把 `DOMAIN-SUFFIX,x` 转成 `DOMAIN-SUFFIX,x,REJECT`
- 定时：`.github/workflows/update.yml`，每 8 小时（UTC 00:15 / 08:15 / 16:15）自动抓取并提交
- 可手动在 Actions 页面点 `Run workflow`
- 若解析出的规则少于 4000 条会拒绝写入，避免上游异常时把模块清空
