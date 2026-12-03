# -*- coding: utf-8 -*-
"""Build the bilingual static homepage using only the Python standard library."""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent
D = json.loads((ROOT / 'profile.json').read_text())
OUT = ROOT / 'dist'
OUT.mkdir(exist_ok=True)

def t(en, zh):
    return f'<span data-l="en">{en}</span><span data-l="zh">{zh}</span>'

def bib(p):
    authors = ' and '.join(a.rsplit(' ', 1)[1] + ', ' + a.rsplit(' ', 1)[0] for a in p['authors'])
    return (f"@article{{{p['id']},\n  title = {{{p['title']}}},\n  author = {{{authors}}},\n"
            f"  journal = {{{p['journal']}}},\n  year = {{{p['year']}}},\n"
            f"  volume = {{{p['volume']}}},\n  pages = {{{p['pages'].replace('–', '--')}}},\n"
            f"  doi = {{{p['doi']}}}\n}}")

def paper(p):
    authors = ', '.join('<strong>Wei Shan</strong>' if a == 'Wei Shan' else e(a) for a in p['authors'])
    tag = '<span class="author-tag">' + t('First author', '第一作者') + '</span>' if p['first_author'] else ''
    return f'''<article class="paper" data-first="{str(p['first_author']).lower()}">
      <div class="paper-year">{p['year']}</div><div class="paper-body">
      <div class="paper-meta"><span>{e(p['journal'])}</span>{tag}</div>
      <h3><a href="https://doi.org/{p['doi']}" target="_blank" rel="noopener noreferrer">{e(p['title'])}</a></h3>
      <p class="authors">{authors}.</p>
      <p class="citation-meta">{p['volume']}, {p['pages']} ({p['year']}).</p>
      <div class="paper-links"><a href="https://doi.org/{p['doi']}" target="_blank" rel="noopener noreferrer">DOI</a>
      <details><summary>BibTeX</summary><div class="bib-panel"><pre>{e(bib(p))}</pre><button class="copy-bib" type="button">{t('Copy citation', '复制引用')}</button></div></details></div>
      </div></article>'''

education = [
 ('2024.09 — '+t('present','至今'), 'South China University of Technology', '华南理工大学',
  'Ph.D. student in Information and Communication Engineering', '信息与通信工程 · 博士在读',
  'School of Future Technology · Advisor: Prof. Cen Chen', '未来技术学院 · 导师：陈岑教授'),
 ('2021.09 — 2024.07', 'Southern University of Science and Technology', '南方科技大学',
  'Biology · Brain Science and Cognition', '生物学 · 脑科学与认知方向', 'School of Medicine', '医学院'),
 ('2016.09 — 2021.07', 'Central South University', '中南大学',
  'Biomedical Engineering', '生物医学工程', 'Xiangya School of Basic Medical Sciences', '湘雅基础医学院')
]
experience = [
 ('2024.09 — 2025.07', 'Richinfo Technology', '彩讯科技股份有限公司',
  'Algorithm Intern · AI Product R&D', '算法实习生 · AI 产研部',
  'Worked on knowledge bases, AI agent product design, prompt engineering, and large-model deployment and fine-tuning.',
  '参与知识库构建、AI 智能体产品设计、提示词工程，以及大模型部署与微调相关工作。'),
 ('2022.09 — 2023.03', 'Shenzhen Kangning Hospital', '深圳市康宁医院',
  'Data Analyst', '数据分析员',
  'Worked with UK Biobank and population health data, including data cleaning, regression, survival analysis, and research visualization.',
  '开展 UK Biobank 与人群健康数据分析，包括数据清洗、回归分析、生存分析与科研可视化。'),
 ('2018.08 — 2019.10', 'Hunan Shihua Changxing Network Technology', '湖南视华畅行网络科技有限公司',
  'Executive Director & General Manager', '执行董事兼总经理',
  'Worked on an online tourism and VR project, product development, and business operations.',
  '参与互联网旅游与 VR 项目开发、产品设计和运营。')
]

def timeline(rows):
    return ''.join(f'<div class="timeline-row"><div class="date">{r[0]}</div><div><h3>{t(r[1],r[2])}</h3><p class="role">{t(r[3],r[4])}</p><p class="detail">{t(r[5],r[6])}</p></div></div>' for r in rows)

nav = ''.join(f'<a href="#{i}">{t(en,zh)}</a>' for i,en,zh in [('about','About','关于'),('work','Work','成果'),('publications','Publications','论文'),('contact','Contact','联系')])
email = e(D['email'])
a = D['achievement']
social = ''.join(f'<a href="{e(D[k])}" target="_blank" rel="noopener noreferrer">{label}</a>' for k,label in [('github','GitHub'),('scholar','Google Scholar')] if D.get(k))
head = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Wei Shan · 单威 | Embodied Intelligence</title>
<meta name="description" content="Wei Shan (单威), Ph.D. student at South China University of Technology. Embodied intelligence, robot learning, and the SLA-TriMix team’s third-place result at NeurIPS 2026 RoboSyn-Challenge.">
<meta name="theme-color" content="#152c42"><meta property="og:title" content="Wei Shan · 单威 | Embodied Intelligence">
<meta property="og:description" content="Research in embodied intelligence and robot learning. Third worldwide at NeurIPS 2026 RoboSyn-Challenge.">
<meta property="og:type" content="website"><meta property="og:url" content="https://blacktreeboom.github.io/">
<meta property="og:image" content="https://blacktreeboom.github.io/assets/sla-trimix-poster.jpg">
<link rel="canonical" href="https://blacktreeboom.github.io/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="preload" href="assets/fonts/manrope.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="styles.css?v=20261203-design2"><script src="app.js?v=20261203-design2" defer></script></head>'''
html = head + f'''<body data-language="en"><a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="header-inner"><a class="wordmark" href="#about" aria-label="Wei Shan homepage"><span class="monogram" aria-hidden="true">ws.</span><span>Wei Shan</span></a><nav aria-label="Main navigation">{nav}</nav><div class="header-actions"><div class="language-switch" role="group" aria-label="Choose language"><button type="button" data-language-choice="en" aria-label="Switch to English" aria-pressed="true">EN</button><button type="button" data-language-choice="zh" aria-label="切换为中文" aria-pressed="false">中文</button></div><a class="cv-link" href="assets/wei-shan-cv.pdf" target="_blank" rel="noopener">{t('Download CV','下载简历')}</a></div></div></header>
<main id="main"><section id="about" class="hero wrap"><div class="hero-copy"><h1>Wei Shan <span lang="zh-CN">单威</span></h1>
<p class="position">{t('Ph.D. student at South China University of Technology','华南理工大学 · 博士研究生')}</p>
<h2 class="hero-title">{t('Intelligence, grounded<br>in the real world.', '让智能，<br>走进真实世界。')}</h2>
<p class="hero-description">{t('I study how robots connect perception, planning, and action—and how to make their behavior more reliable.', '我研究机器人如何连接感知、规划与行动，<br class="desktop-break">探索更可靠的具身智能。')}</p>
<div class="hero-links"><a class="primary-link" href="#work">{t('Explore my work','了解研究成果')}</a><a href="mailto:{email}">{t('Get in touch','联系我')}</a></div></div>
<figure class="portrait-block"><div class="portrait-frame"><img class="portrait" src="assets/wei-shan.jpg" width="452" height="533" alt="Portrait of Wei Shan / 单威" fetchpriority="high"></div><figcaption><span>{t('School of Future Technology','未来技术学院')}</span><span>{t('Guangzhou, China','中国 · 广州')}</span></figcaption></figure>
<div class="hero-foot"><span>{t('Embodied AI','具身智能')}</span><span>{t('Robot learning','机器人学习')}</span><span>{t('Across disciplines','跨学科研究')}</span></div></section>
<section id="work" class="feature-section" aria-labelledby="work-title"><div class="featured wrap"><div class="feature-copy"><h2 id="work-title">SLA-TriMix</h2><p class="feature-context">NeurIPS 2026 RoboSyn-Challenge</p><p class="award-result"><svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M10 3h12v9a6 6 0 0 1-12 0V3Zm0 2H5v5a6 6 0 0 0 6 6M22 5h5v5a6 6 0 0 1-6 6M16 18v7M10 28h12M12 25h8"/></svg>{t('Third place worldwide','全球第三名')}</p><p class="feature-description">{t('Real-guided synthetic data generation and three-stage training for bimanual manipulation.', '真实数据引导的合成数据生成，<br>与面向双臂操作的三阶段训练。')}</p><p class="workshop-note">{t('Our report is registered as a<br>NeurIPS 2026 workshop contribution.', '团队报告已登记为<br>NeurIPS 2026 workshop contribution。')}</p><a class="feature-link" href="{e(a['competition_url'])}" target="_blank" rel="noopener">{t('Competition website','比赛官网')}</a></div>
<figure class="film"><div class="video-shell"><video id="project-video" controls playsinline preload="none" poster="{e(a['poster'])}" data-manifest="{e(a['video'])}" aria-label="SLA-TriMix promotional video"></video><button id="film-play" class="film-play" type="button" hidden><span class="play-label"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 11 7-11 7V5Z" fill="currentColor"/></svg>{t('Watch the film','播放宣传片')}</span></button></div><figcaption><span>{t('SLA-TriMix · Project film','SLA-TriMix · 项目宣传片')}</span><span>02:44</span></figcaption><p id="video-status" class="video-status" role="status" aria-live="polite"></p><noscript><p>Enable JavaScript to play the film.</p></noscript></figure></div></section>
<section class="research-section wrap" id="research"><div class="section-heading"><h2>{t('A path across disciplines.','跨越学科，走向具身。')}</h2><p>{t('From biomedical engineering and cognition to embodied intelligence.', '从生物医学工程、脑科学与认知，<br>到具身智能。')}</p></div><div class="research-grid"><div class="bio"><p>{t('I am a Ph.D. student in Information and Communication Engineering at the <a href="https://www2.scut.edu.cn/ft/" target="_blank" rel="noopener">School of Future Technology</a>, <a href="https://www.scut.edu.cn/" target="_blank" rel="noopener">South China University of Technology</a>, advised by <a href="https://scholar.google.com/citations?user=pPsNBWUAAAAJ" target="_blank" rel="noopener">Prof. Cen Chen</a>.', '我目前就读于华南理工大学<a href="https://www2.scut.edu.cn/ft/" target="_blank" rel="noopener">未来技术学院</a>，攻读信息与通信工程博士学位，导师为<a href="https://scholar.google.com/citations?user=pPsNBWUAAAAJ" target="_blank" rel="noopener">陈岑教授</a>。')}</p><p>{t('My background spans biomedical engineering, brain science and cognition, and population health. I am interested in intelligent systems that can respond to the complexity of the physical world and serve real human needs.', '我的学术背景涉及生物医学工程、脑科学与认知，以及人群健康研究。我希望智能系统能够应对物理世界的复杂性，并服务于真实的人类需求。')}</p></div><div class="research-list"><article><h3>{t('Reliable robot behavior','可靠的机器人行为')}</h3><p>{t('Using visual feedback to monitor execution, recognize failures, and recover during long-horizon tasks.', '利用视觉反馈监测执行过程，在长程任务中识别失败并恢复。')}</p></article><article><h3>{t('Planning & skill orchestration','规划与技能协同')}</h3><p>{t('Connecting semantic plans with heterogeneous robot skills through adaptive execution and replanning.', '通过适应性执行与重规划，将语义计划连接到异构机器人技能。')}</p></article><article><h3>{t('Physical understanding & memory','物理理解与经验记忆')}</h3><p>{t('Learning from observations and interaction experience to support future manipulation.', '利用观测与交互经验理解物理世界，为后续机器人操作提供支持。')}</p></article></div></div></section>
<section id="publications" class="publications-section"><div class="publication-layout wrap"><div class="section-heading"><div><h2>{t('Selected publications','代表论文')}</h2><p>{t('Earlier work in population and mental health.','此前在人群健康与精神健康领域的研究。')}</p></div><a class="subtle-link" href="assets/publications.bib" download>{t('Download BibTeX','下载 BibTeX')}</a></div><div class="publication-main"><div class="filters" role="group" aria-label="Filter publications"><button type="button" data-filter="all" aria-pressed="true">{t('All publications','全部论文')}</button><button type="button" data-filter="first" aria-pressed="false">{t('First author','第一作者')}</button><span id="paper-count" aria-live="polite">{len(D['publications'])} papers</span></div><div class="papers">{''.join(paper(p) for p in D['publications'])}</div></div></div></section>
<div class="journey wrap"><section id="education"><div class="section-heading"><h2>{t('Education','教育背景')}</h2></div>{timeline(education)}</section><section id="experience"><div class="section-heading"><h2>{t('Experience','实践经历')}</h2></div>{timeline(experience)}</section></div>
<section id="honors" class="honors-section wrap"><h2>{t('Selected honors','部分荣誉')}</h2><ul class="honors"><li><strong>{t('Third place worldwide','全球第三名')}</strong><span>NeurIPS 2026 RoboSyn-Challenge</span></li><li><strong>{t('Outstanding Graduate','优秀毕业生')}</strong><span>{t('Southern University of Science and Technology','南方科技大学')}</span></li><li><strong>{t('First Prize','一等奖')}</strong><span>{t('Human Anatomy Drawing Competition, Central South University','中南大学人体解剖学绘图大赛')}</span></li><li><strong>{t('Second Prize','二等奖')}</strong><span>{t('University-level “Internet+” Innovation and Entrepreneurship Competition','“互联网+”大学生创新创业大赛 · 校级')}</span></li></ul></section>
<section id="contact" class="contact-section"><div class="contact wrap"><div><h2>{t('Let’s exchange ideas.','一起交流新的想法。')}</h2><p>{t('For research conversations and collaboration.','欢迎学术交流与科研合作。')}</p><a class="contact-email" href="mailto:{email}">{email}</a></div><div class="contact-actions"><button id="copy-email" type="button">{t('Copy email','复制邮箱')}</button><div>{social}<a href="assets/wei-shan-cv.pdf" target="_blank" rel="noopener">CV / PDF</a></div></div></div></section>
<footer class="wrap"><span>© 2026 Wei Shan · 单威</span><span>{t('Updated December 2026','更新于 2026 年 12 月')}</span><a href="#about">{t('Back to top','回到顶部')}</a></footer></main><div id="toast" role="status" aria-live="polite"></div></body></html>'''
(OUT / 'index.html').write_text(html)
(OUT / 'assets/publications.bib').write_text('\n\n'.join(bib(p) for p in D['publications'])+'\n')
(OUT / '.nojekyll').write_text('')
print('Built bilingual homepage with SLA-TriMix project and video.')
