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
      <p class="citation-meta">{e(p['journal'])} {p['volume']}, {p['pages']} ({p['year']}).</p>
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

nav = ''.join(f'<a href="#{i}">{t(en,zh)}</a>' for i,en,zh in [('about','About','简介'),('research','Research','研究'),('publications','Publications','论文'),('experience','Experience','经历')])
email = e(D['email'])
social = ''.join(f'<a href="{e(D[k])}" target="_blank" rel="noopener noreferrer">{label}</a>' for k,label in [('github','GitHub'),('scholar','Google Scholar')] if D.get(k))
head = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Wei Shan · 单威 | Embodied Intelligence</title>
<meta name="description" content="Wei Shan (单威), Ph.D. student at South China University of Technology. Research interests in embodied intelligence, robot learning, and reliable robotic manipulation.">
<meta name="theme-color" content="#176b60"><meta property="og:title" content="Wei Shan · 单威 | Academic Homepage">
<meta property="og:description" content="Embodied intelligence, robot learning, and interdisciplinary research at South China University of Technology.">
<meta property="og:type" content="website"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><script src="app.js" defer></script></head>'''
html = head + f'''<body data-language="en"><a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="header-inner"><a class="wordmark" href="#about">Wei Shan<span class="wordmark-zh">单威</span></a><nav aria-label="Main navigation">{nav}</nav><button id="language-toggle" class="language-toggle" type="button" aria-label="切换为中文">中文</button></div></header>
<div class="layout"><aside class="profile" aria-label="Profile"><img class="portrait" src="assets/wei-shan.jpg" width="452" height="533" alt="Portrait of Wei Shan / 单威">
<div class="profile-copy"><h1>Wei Shan <span lang="zh-CN">单威</span></h1><p class="position">{t('Ph.D. Student', '博士研究生')}</p><p class="affiliation">{t('School of Future Technology<br>South China University of Technology', '华南理工大学<br>未来技术学院')}</p>
<div class="profile-rule"></div><p class="location"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.5"/></svg>{t('Guangzhou, China','中国 · 广州')}</p>
<div class="profile-links"><a href="mailto:{email}">{t('Email', '电子邮箱')}</a>{social}<a href="assets/wei-shan-cv.pdf" target="_blank" rel="noopener">{t('Curriculum vitae', '学术简历')} <span class="file-label">PDF</span></a></div>
<a class="email-small" href="mailto:{email}">{email}</a><p class="profile-note">{t('Embodied intelligence<br>Robot learning · Physical understanding','具身智能<br>机器人学习 · 物理理解')}</p></div></aside>
<main id="main"><section id="about" class="about"><p class="eyebrow">{t('ABOUT ME','关于我')}</p>
<h2 class="intro-title">{t('From understanding minds<br>to embodied intelligence.', '从理解心智，<br>到具身智能。')}</h2>
<p>{t('I am a Ph.D. student in Information and Communication Engineering at the <a href="https://www2.scut.edu.cn/ft/" target="_blank" rel="noopener">School of Future Technology</a>, <a href="https://www.scut.edu.cn/" target="_blank" rel="noopener">South China University of Technology</a>, advised by <a href="https://scholar.google.com/citations?user=pPsNBWUAAAAJ" target="_blank" rel="noopener">Prof. Cen Chen</a>.', '我是华南理工大学<a href="https://www2.scut.edu.cn/ft/" target="_blank" rel="noopener">未来技术学院</a>信息与通信工程专业的博士研究生，导师为<a href="https://scholar.google.com/citations?user=pPsNBWUAAAAJ" target="_blank" rel="noopener">陈岑教授</a>。')}</p>
<p>{t('My research interests center on <strong>embodied intelligence and robot learning</strong>, especially reliable manipulation, the execution of vision-language-action policies, and physical understanding from visual feedback. I am interested in how robots can retain useful experience and use it in longer tasks.', '我的研究兴趣主要是<strong>具身智能与机器人学习</strong>，关注可靠操作、视觉语言动作策略的执行，以及基于视觉反馈的物理理解。我希望探索机器人如何保留有用的交互经验，并在长程任务中加以利用。')}</p>
<p>{t('My academic background spans biomedical engineering, brain science and cognition, and population health research. This interdisciplinary path shapes my interest in intelligent systems that can help address real human needs.', '我具有生物医学工程、脑科学与认知及人群健康研究的跨学科背景。这些经历促使我持续关注智能系统如何服务于真实的人类需求。')}</p>
<div class="interest-tags"><span>{t('Embodied AI','具身智能')}</span><span>{t('Robot Learning','机器人学习')}</span><span>{t('Brain-inspired Intelligence','类脑智能')}</span></div></section>
<section id="research"><div class="section-heading"><h2>{t('Research interests','研究兴趣')}</h2><span class="section-aside">{t('Current directions','当前探索方向')}</span></div>
<div class="research-list"><div><h3>{t('Reliable action execution','可靠的动作执行')}</h3><p>{t('Execution timing, visual feedback, and recovery for vision-language-action policies in long-horizon manipulation.', '研究长程操作中视觉语言动作策略的执行时机、视觉反馈与失败恢复。')}</p></div>
<div><h3>{t('Physical understanding & memory','物理理解与经验记忆')}</h3><p>{t('Estimating object properties from RGB-D observations and retaining interaction experience for future manipulation.', '通过 RGB-D 观测估计物体属性，并保留交互经验以支持后续操作。')}</p></div>
<div><h3>{t('Planning & skill orchestration','规划与技能协同')}</h3><p>{t('Connecting semantic plans with heterogeneous robot skills through execution monitoring and adaptive replanning.', '通过执行监测和适应性重规划，将语义计划连接到异构机器人技能。')}</p></div></div></section>
<section id="publications"><div class="section-heading"><h2>{t('Selected publications','代表论文')}</h2><a class="subtle-link" href="assets/publications.bib" download>BibTeX</a></div>
<p class="section-intro">{t('Earlier work in population health and mental health research.', '此前在人群健康与精神健康领域开展的研究工作。')}</p>
<div class="filters" role="group" aria-label="Filter publications"><button type="button" data-filter="all" aria-pressed="true">{t('All publications','全部论文')}</button><button type="button" data-filter="first" aria-pressed="false">{t('First author','第一作者')}</button><span id="paper-count" aria-live="polite">3 papers</span></div>
<div class="papers">{''.join(paper(p) for p in D['publications'])}</div></section>
<section id="education"><div class="section-heading"><h2>{t('Education','教育背景')}</h2></div>{timeline(education)}</section>
<section id="experience"><div class="section-heading"><h2>{t('Experience','实践经历')}</h2></div>{timeline(experience)}</section>
<section id="honors"><div class="section-heading"><h2>{t('Selected honors','部分荣誉')}</h2></div><ul class="honors"><li>{t('Outstanding Graduate, Southern University of Science and Technology', '南方科技大学优秀毕业生')}</li><li>{t('First Prize, Human Anatomy Drawing Competition, Central South University', '人体解剖学绘图大赛 · 中南大学一等奖')}</li><li>{t('Second Prize, University-level “Internet+” Innovation and Entrepreneurship Competition', '“互联网+”大学生创新创业大赛 · 校级二等奖')}</li></ul></section>
<section id="contact" class="contact"><div><p class="eyebrow">{t('GET IN TOUCH','联系我')}</p><h2>{t('Let’s exchange ideas.', '欢迎交流研究想法。')}</h2><p>{t('For academic discussions and research collaboration:', '学术交流与科研合作，请通过邮箱联系：')}</p><a href="mailto:{email}">{email}</a></div><button id="copy-email" class="copy-email" type="button">{t('Copy email','复制邮箱')}</button></section>
<footer><span>© 2026 Wei Shan · 单威</span><span>{t('Updated December 2026','更新于 2026 年 12 月')}</span></footer></main></div><div id="toast" role="status" aria-live="polite"></div></body></html>'''
(OUT / 'index.html').write_text(html)
(OUT / 'assets/publications.bib').write_text('\n\n'.join(bib(p) for p in D['publications'])+'\n')
(OUT / '.nojekyll').write_text('')
print('Built dist/index.html and publication bibliography.')
