# Superba 中文指南

[访问网站](https://remixjc.github.io/superba-doc/) · [Superba 源码](https://github.com/krill-lab/superba) · [下载与更新日志](https://github.com/krill-lab/superba/releases)

[![切换线路，继续对话](assets/share.png)](https://remixjc.github.io/superba-doc/)

这是为 [krill-lab/superba](https://github.com/krill-lab/superba) 制作的社区中文介绍站。通过六组应用界面了解 Codex 线路切换、模型管理、本地路由、用量统计和 SSH 远程主机，按三步指南完成首次配置。

## 本地预览

无需构建。运行 `python -m http.server 8000 --bind 127.0.0.1`，打开 <http://127.0.0.1:8000/>。

## 维护

GitHub Pages 从 `main` 分支根目录发布。修改内容后提交并推送即可更新。

- `index.html` 包含文案和指向上游 GitHub Releases 的下载链接，版本信息由工作流维护。
- `style.css` 包含响应式布局和日夜主题。访客的主题选择保存在浏览器本地。
- `site.js` 负责平台推荐、截图预览、移动导航及命令复制。站点无需后端，不收集密钥或会话内容。

## 自动同步版本

[Sync Superba release](https://github.com/remixjc/superba-doc/actions/workflows/sync-release.yml) 计划在每小时第 17、47 分钟检查上游的公开发布，也可在 Actions 页面点击 **Run workflow** 立即执行。GitHub 调度和 Pages 发布可能有延迟。

脚本按发布时间选择最近的非草稿版本，包含预览版。核对 Windows x64、macOS 通用版、Linux x86_64 和 Linux ARM64 四个安装包的文件名、上传状态、非零大小和 GitHub 下载地址。检查通过后，同时更新版本号、发布类型、版本详情链接和下载地址。脚本只读取发布元数据，不下载或执行安装包。

每次成功同步都会提交首页并重新发布，即使版本不变。版本号旁的时间显示最近一次成功核对上游发布信息的北京时间，精确到分钟。同步失败时保留上次成功时间。

如果上游尚未传完文件、接口失败或安装包命名有变化，网站保留已有下载链接。下一次定时任务会重试。持续失败时请在 Actions 中查看日志，必要时修改 `scripts/sync_release.py` 的文件名规则。若公开仓库连续 60 天没有活动，GitHub 可能暂停定时工作流，可在 Actions 中重新启用。

本地运行测试用 `python -B -m unittest discover -s scripts`。执行 `python scripts/sync_release.py` 可将上游版本同步到工作区的 `index.html`。

## 素材

应用图标和六张中文界面截图取自 [Superba 上游提交 ec936de](https://github.com/krill-lab/superba/tree/ec936dec78f582a0e977c562bdbb6d92a6da1977)，遵循 [MIT 许可](assets/LICENSE-MIT)。截图由上游在隔离的演示环境中制作，展示模拟数据，界面可能与当前版本不同。分享图使用了同一应用图标。

Superba 是独立项目，与 OpenAI 无关联。
