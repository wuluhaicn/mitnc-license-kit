# MITNC-1.0 集成审计清单

集成前逐项核对，任一项冲突则暂停修改并报告。

## 1. 代码归属
- [ ] 项目代码版权归自己所有，或已取得重新授权许可
- [ ] 不是第三方仓库的克隆/fork（fork 只能保留上游许可证）
- [ ] 贡献者代码已确认授权范围

## 2. 第三方依赖
- [ ] 列出全部第三方依赖及其许可证（MIT/Apache-2.0/BSD/GPL 等）
- [ ] 第三方许可证声明和版权行原样保留，不删除、不替换
- [ ] 许可证文件位置：根目录 LICENSE 放自有代码许可证，第三方声明放 NOTICE 或 THIRD-PARTY-LICENSES

## 3. 元数据
- [ ] package.json: "license": "SEE LICENSE IN LICENSE"
- [ ] Cargo.toml: license-file = "LICENSE"（删除 license 键，二者互斥）
- [ ] pyproject.toml: license = "LicenseRef-MITNC-1.0"，license-files = ["LICENSE"]
- [ ] 不在校验 SPDX 的字段里写裸的 MITNC-1.0

## 4. 展示
- [ ] README 加徽章和许可证章节
- [ ] 说明 source-available、非 OSI 开源，避免误导

## 5. 爬虫限制（仅自建网站/文档站）
- [ ] robots.txt 屏蔽 ClaudeBot、Claude-Web、Claude-User、Claude-SearchBot、anthropic-ai
- [ ] 注意 robots.txt 不约束 GitHub 托管的仓库

## 6. CI
- [ ] 许可证检查加入 CI，LICENSE 被改动或缺失时构建失败
