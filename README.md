# MITNC License Kit

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

为自有项目集成 MITNC-1.0（MIT + NO CLAUDE License）的工具包：许可证文本、审计清单、CI 检查脚本和爬虫限制配置。

MITNC-1.0 对所有人授予 MIT 式许可，唯独排除 Anthropic, PBC 及其关联方、爬虫与训练/评估管线。它是 source-available 许可证，不是 OSI 开源许可证。官方说明见 https://github.com/the-shop/mitnc 。

## 内容

- `LICENSE`：MITNC-1.0 全文，版权行已替换为项目所有者。
- `scripts/check-license.py`：CI 检查脚本，校验 LICENSE 完整性、版权行、元数据标识和 robots.txt 爬虫规则。
- `.github/workflows/license-check.yml`：GitHub Actions 工作流。
- `docs/robots.txt`：自建网站/文档站的爬虫限制配置，屏蔽 Anthropic 相关爬虫。
- `docs/audit-checklist.md`：集成前审计清单（代码归属、第三方依赖、授权冲突处理）。

## 使用

```bash
python3 scripts/check-license.py .
```

## 许可证

本项目采用 MITNC-1.0，见 [LICENSE](LICENSE)。第三方代码保留其原始许可证，不得重新授权。
