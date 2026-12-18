# Superba 中文指南

[访问网站](https://remixjc.github.io/superba-doc/) · [Superba 源码](https://github.com/krill-lab/superba) · [下载与更新日志](https://github.com/krill-lab/superba/releases)

[![切换线路，继续对话](assets/share.png)](https://remixjc.github.io/superba-doc/)

这是为 [krill-lab/superba](https://github.com/krill-lab/superba) 制作的社区中文介绍站。通过六组应用界面了解 Codex 线路切换、模型管理、本地路由、用量统计和 SSH 远程主机，按三步指南完成首次配置。

## 本地预览

无需构建。运行 `python -m http.server 8000 --bind 127.0.0.1`，打开 <http://127.0.0.1:8000/>。

## 维护

GitHub Pages 从 `main` 分支根目录发布。修改内容后提交并推送即可更新。

- `index.html` 包含文案及指向上游 GitHub Releases 的下载链接。当前推荐版本为 `v0.1.2-alpha.12`。更新时请核对发布包名称，替换页面中的版本号与对应链接，同时更新本说明。
- `style.css` 包含响应式布局和日夜主题。访客的主题选择保存在浏览器本地。
- `site.js` 负责平台推荐、截图预览、移动导航及命令复制。站点无需后端，不收集密钥或会话内容。

## 素材

应用图标和六张中文界面截图取自 [Superba 上游提交 ec936de](https://github.com/krill-lab/superba/tree/ec936dec78f582a0e977c562bdbb6d92a6da1977)，遵循 [MIT 许可](assets/LICENSE-MIT)。截图由上游在隔离的演示环境中制作，展示模拟数据，界面可能与当前版本不同。分享图使用了同一应用图标。

Superba 是独立项目，与 OpenAI 无关联。
