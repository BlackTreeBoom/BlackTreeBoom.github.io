# Wei Shan · 单威 — Academic Homepage

一个静态、中英双语、可部署到 GitHub Pages 的个人学术主页。默认显示英文，语言选择保存在浏览器本地。

## 内容维护

- `profile.json`：姓名、邮箱、论文、可选 GitHub 与 Google Scholar 链接。
- `build.py`：双语简介、研究方向、教育与经历，生成静态 HTML。
- `dist/styles.css`：响应式版式。
- `dist/app.js`：中英切换、第一作者筛选、引用与邮箱复制。
- `make_cv.py`：生成不含电话、身份证信息等个人字段的公开版英文 CV。

```sh
python3 build.py
python3 make_cv.py  # 需安装 PyMuPDF；网页本身不依赖此库
python3 -m http.server 8765 --directory dist --bind 127.0.0.1
```

`dist/` 即完整网站；无第三方字体、统计、追踪脚本和运行时外部依赖。首页在禁用 JavaScript 时仍可阅读英文内容、打开论文链接和查看 BibTeX。

## GitHub Pages

将此独立目录放入你自己的仓库（不要上传上一级科研项目），在仓库 Settings → Pages 中选择 GitHub Actions。`deploy-github-pages.yml.example` 为部署示例：确认 GitHub 用户名与目标仓库后，将它复制到 `.github/workflows/deploy.yml`。

个人站点仓库命名为 `用户名.github.io`，也可使用任意项目仓库；相对资源路径兼容项目子路径。已有个人站点应先查看并合并，避免覆盖。

## 内容边界

网站只展示已核对的三篇论文。研究方向是兴趣和正在探索的问题。没有添加未确认的 Google Scholar 账号、引用数、会议录用、开源项目或基金主持经历。

原始简历与盖章实习证明不在站点仓库中。网站肖像直接提取自用户提供的简历；没有生成或修改人物身份。实习月份采用盖章证明的 2024.09—2025.07。资料核对与开源方案调研记录位于站点目录外的 `research/`。

站点为独立原创实现；参考 Chenyaofo 的信息组织方式，以及 Academic Pages、al-folio 的学术主页实践，没有复制他人的照片、文案或页面源码。
