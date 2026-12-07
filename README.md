# Wei Shan · 单威 — Academic Homepage

一个静态、中英双语、可部署到 GitHub Pages 的个人学术网站。`index.html` 是独立的 Homepage；原有完整页面位于 `profile.html`，包含教育、项目、论文与联系等栏目。每次打开默认显示英文，右上角 EN / 中文按钮切换当前页内容；切换页面后重新以英文显示。

## 内容维护

- `profile.json`：姓名、邮箱、论文、可选 GitHub 与 Google Scholar 链接。
- `build.py`：双语简介、研究方向、教育与经历，生成静态 HTML。
- `dist/styles.css`：响应式版式。
- `dist/app.js`：中英切换、第一作者筛选、引用与邮箱复制。
- `dist/homepage.js`：独立首页的中英切换和旧章节链接兼容。
- `make_cv.py`：旧版简历生成脚本，仅供本地归档参考；当前网站不发布 PDF 简历。

```sh
python3 build.py
python3 -m http.server 8765 --directory dist --bind 127.0.0.1
```

`dist/` 即完整网站；无第三方字体、统计、追踪脚本和运行时外部依赖。禁用 JavaScript 时仍可阅读英文内容，并从资料页打开论文链接和查看 BibTeX。

旧的根网址章节链接（例如 `/#education`）会转到 `profile.html#education`。主页导航中的 Homepage 指向独立首页；Home 及其他栏目指向完整资料页。
顶部导航只保留页面入口和 EN / 中文按钮；当前网站没有简历下载入口。

## GitHub Pages

将此独立目录放入你自己的仓库（不要上传上一级科研项目），在仓库 Settings → Pages 中选择 GitHub Actions。`deploy-github-pages.yml.example` 为部署示例：确认 GitHub 用户名与目标仓库后，将它复制到 `.github/workflows/deploy.yml`。

个人站点仓库命名为 `用户名.github.io`，也可使用任意项目仓库；相对资源路径兼容项目子路径。已有个人站点应先查看并合并，避免覆盖。

## 内容边界

网站展示已核对的四篇正式期刊论文（其中两篇第一作者）。2026-12-03 按 PubMed 作者单位、作者位次与 Crossref 记录补齐 Environmental Pollution 论文；预印本与会议摘要不重复计入。研究方向是兴趣和正在探索的问题。没有添加未确认的 Google Scholar 账号、引用数、会议录用、开源项目或基金主持经历。

原始简历与盖章实习证明不在站点仓库中。网站肖像直接提取自用户提供的简历；没有生成或修改人物身份。实习月份采用盖章证明的 2024.09—2025.07。资料核对与开源方案调研记录位于站点目录外的 `research/`。

站点为独立原创实现；参考 Chenyaofo 的信息组织方式，以及 Academic Pages、al-folio 的学术主页实践，没有复制他人的照片、文案或页面源码。


## December 2026 redesign

The homepage includes the SLA-TriMix project, the team's third-place result at NeurIPS 2026 RoboSyn-Challenge, and its report registered as a NeurIPS 2026 workshop contribution. These statuses were confirmed by the site owner; the public announcement and report link are pending.

The complete promotional film is served on demand from `dist/assets/sla-trimix/manifest.json` (2:44, 8.6 MB), with its original audio. It does not autoplay. Manrope is self-hosted with its OFL license.

Edit `profile.json` for publication and project data, `build.py` for bilingual copy and page structure, and `dist/styles.css` for design. Run `python3 build.py` to rebuild HTML.

Design guidance: Anthropic Frontend Design skill. No third-party skill installer was executed.

The video is stored as 512 KiB binary parts. The player fetches them on request and reconstructs the exact original MP4 in memory. It preserves the complete film and audio without third-party player dependencies.

## Design refinement, 2026-12-03

The current layout uses an oversized typographic identity, a larger project film, a publication sidebar, and chronological education/experience rows. Design decisions and the three reference skills are documented in `DESIGN.md`. Fresh visits always start in English; the EN / 中文 controls switch all bilingual content without inheriting older browser preferences.

## Homepage and education layout, 2026-12-04

The opening uses a personal profile rail beside a short bilingual introduction and verified news. Education now follows the opening as the first complete section, with official emblems for South China University of Technology, Southern University of Science and Technology, and Central South University. The official asset URLs and identification notes are in `dist/assets/university-logos/SOURCES.md`. The project film, research themes, four verified journal papers, experience, and contact remain on the page.

## Separate Homepage, 2026-12-04

The site's root is now a standalone Homepage inspired by the owner's visual reference: portrait and contact information on the left, an introduction and verified news on the right. The previous full page is preserved at `profile.html`; its existing sections, publications, university emblems and project film remain there. A new Homepage link precedes the previous Home link in both navigation bars. Legacy root hashes redirect to the matching full-page section.

## Publication news and profile links, 2026-12-04

Both pages now show all four verified journal publications in News, ordered by their online publication month. Each news line links to the paper DOI and distinguishes first-author papers from co-authored papers. Exact online dates are stored in `profile.json`; the evidence is recorded in the local skill's publication audit. The profile rail adds a research focus line and location, email and GitHub icons. A Google Scholar link is shown only after the personal profile URL has been verified.

## Portrait and CV update, 2026-12-06

The portrait uses a closer crop so the original image's white rectangular margin is not visible inside the circular frame. The person's face and original image file are unchanged. CV / PDF links were removed from both pages, and the PDF is absent from the published `dist/` directory. Local source documents remain in the private skill data.

## Google Scholar profile, 2026-12-07

The site owner supplied a newly public Google Scholar author profile. `profile.json` stores its concise `citations?user=Frz6EIIAAAAJ` URL. Both pages display a Google Scholar link in the profile rail; the full profile also links to it in Contact. The site does not copy citation metrics into static content.
