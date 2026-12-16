# -*- coding: utf-8 -*-
"""Build the bilingual static homepage using only the Python standard library."""
import json
from datetime import date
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

def icon(name):
    paths = {
        'pin': '<path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
        'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        'github': '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.9a3.4 3.4 0 0 0-.9-2.7c3-.3 6.1-1.5 6.1-6.8a5.3 5.3 0 0 0-1.5-3.7 4.9 4.9 0 0 0-.1-3.7S17.4 1.8 16 3.3a13 13 0 0 0-7 0C7.6 1.8 5.4 2.2 5.4 2.2a4.9 4.9 0 0 0-.1 3.7A5.3 5.3 0 0 0 3.8 9.6c0 5.3 3.1 6.5 6.1 6.8A3.4 3.4 0 0 0 9 19v3"/>',
        'scholar': '<path d="m2 10 10-5 10 5-10 5-10-5Z"/><path d="M6 12.5V17c3.5 2 8.5 2 12 0v-4.5M22 10v7"/>',
    }
    return f'<svg class="profile-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'

MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')
PAPER_NEWS = {
    'shan2024obesity': (
        'My first-author paper on overweight and obesity among people with severe mental disorders was published online in {journal}.',
        '我以第一作者完成的严重精神障碍人群超重与肥胖研究在线发表于 {journal}。'),
    'luo2025ventilation': (
        'Our co-authored paper on window ventilation and depressive symptoms was published online in {journal} (2025 volume).',
        '我参与合作的开窗通风与抑郁症状研究在线发表于 {journal}（正式卷期为 2025 年）。'),
    'zhu2024metals': (
        'Our co-authored paper on mixed-metal exposure and sleep was published online in {journal}.',
        '我参与合作的混合金属暴露与睡眠研究在线发表于 {journal}。'),
    'shan2024insomnia': (
        'My first-author paper on insomnia, depression, and anxiety was published online in {journal}.',
        '我以第一作者完成的失眠、抑郁与焦虑研究在线发表于 {journal}。'),
}

def month_label(when):
    day = date.fromisoformat(when if len(when) == 10 else when + '-01')
    month_en = f'{MONTHS[day.month - 1]} {day.year}'
    month_zh = f'{day.year} 年 {day.month} 月'
    return f'<time datetime="{when}">{t(month_en, month_zh)}</time>'

def news_item(when, en, zh, extra=''):
    news_class = ' class="news-award-item"' if extra else ''
    return f'<li{news_class}>{month_label(when)}<span>{t(en, zh)}</span>{extra}</li>'

def paper_news(p):
    doi = e(p['doi'])
    journal = f'<a href="https://doi.org/{doi}" target="_blank" rel="noopener noreferrer" title="{e(p["title"])}"><em>{e(p["journal"])}</em></a>'
    en, zh = PAPER_NEWS[p['id']]
    return news_item(p['online_publication_date'], en.format(journal=journal), zh.format(journal=journal))

education = [
 ('2024.09 — '+t('present','至今'), 'South China University of Technology', '华南理工大学',
  'Ph.D. student in Information and Communication Engineering', '信息与通信工程 · 博士在读',
  'School of Future Technology · Advisor: Prof. Cen Chen', '未来技术学院 · 导师：陈岑教授',
  'assets/university-logos/scut.png', 'https://www.scut.edu.cn/'),
 ('2021.09 — 2024.07', 'Southern University of Science and Technology', '南方科技大学',
  'Biology · Brain Science and Cognition', '生物学 · 脑科学与认知方向', 'School of Medicine', '医学院',
  'assets/university-logos/sustech.png', 'https://www.sustech.edu.cn/'),
 ('2016.09 — 2021.07', 'Central South University', '中南大学',
  'Biomedical Engineering', '生物医学工程', 'Xiangya School of Basic Medical Sciences', '湘雅基础医学院',
  'assets/university-logos/csu.png', 'https://www.csu.edu.cn/')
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

def education_row(row):
    date, name_en, name_zh, degree_en, degree_zh, detail_en, detail_zh, logo, url = row
    return f'''<article class="education-row">
      <div class="education-logo"><img src="{e(logo)}" width="76" height="76" alt="" loading="lazy"></div>
      <div class="education-copy"><p class="education-date">{date}</p>
      <h3><a href="{e(url)}" target="_blank" rel="noopener noreferrer">{t(name_en,name_zh)}</a></h3>
      <p class="education-degree">{t(degree_en,degree_zh)}</p>
      <p class="education-detail">{t(detail_en,detail_zh)}</p></div>
    </article>'''

nav = f'<a href="index.html">{t("Homepage","主页")}</a>' + ''.join(f'<a href="#{i}">{t(en,zh)}</a>' for i,en,zh in [('home','Home','首页'),('education','Education','教育'),('work','Work','项目'),('publications','Publications','论文'),('contact','Contact','联系')])
email = e(D['email'])
a = D['achievement']
team = e(a['team'])
scholarship = D['scholarship']
social = ''.join(f'<a href="{e(D[k])}" target="_blank" rel="noopener noreferrer">{label}</a>' for k,label in [('github','GitHub'),('scholar','Google Scholar')] if D.get(k))
profile_social = f'<a href="{e(D["github"])}" target="_blank" rel="noopener noreferrer">{icon("github")}<span>GitHub</span></a>'
if D.get('scholar'):
    profile_social += f'<a href="{e(D["scholar"])}" target="_blank" rel="noopener noreferrer">{icon("scholar")}<span>Google Scholar</span></a>'

news_rows = [
    ('2026-12', 2, f'Our team, {team}, placed third worldwide in the NeurIPS 2026 RoboSyn-Challenge finals.', f'我们所在的 {team} 团队在 NeurIPS 2026 RoboSyn-Challenge 决赛中排名全球第三。'),
    ('2026-12', 1, 'The SLA-TriMix report was registered as a NeurIPS 2026 workshop contribution.', 'SLA-TriMix 报告已登记为 NeurIPS 2026 workshop contribution。'),
    ('2024-09', 0, 'I began doctoral study at South China University of Technology.', '我开始在华南理工大学攻读博士学位。'),
]
for publication in D['publications']:
    news_rows.append((publication['online_publication_date'], 1, publication))
news_rows.sort(key=lambda row: (row[0][:7], row[1]), reverse=True)
award_preview = f'''<a class="award-preview" href="{e(a['certificate'])}" target="_blank" rel="noopener noreferrer" aria-label="View {team} RoboSynChallenge {e(a['prize'])} certificate (PDF) / 查看 {team} 团队 RoboSynChallenge 二等奖证书（PDF）">
<span class="award-preview-image"><img src="{e(a['certificate_preview'])}" width="1817" height="1280" alt="" loading="lazy" decoding="async"></span>
<span class="award-preview-caption">{t(e(a['prize']) + ' · PDF','二等奖证书 · PDF')} <span aria-hidden="true">↗</span></span></a>'''
news_html = ''.join(
    paper_news(row[2]) if len(row) == 3 else
    news_item(row[0], row[2], row[3], award_preview if row[1] == 2 else '')
    for row in news_rows
)
head = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Wei Shan · 单威 | Embodied Intelligence</title>
<meta name="description" content="Wei Shan (单威), Ph.D. student at South China University of Technology. Embodied intelligence, robot learning, and the SLA-TriMix team’s third-place result at NeurIPS 2026 RoboSyn-Challenge.">
<meta name="theme-color" content="#152c42"><meta property="og:title" content="Wei Shan · 单威 | Embodied Intelligence">
<meta property="og:description" content="Research in embodied intelligence and robot learning. Third worldwide at NeurIPS 2026 RoboSyn-Challenge.">
<meta property="og:type" content="website"><meta property="og:url" content="https://blacktreeboom.github.io/">
<meta property="og:image" content="https://blacktreeboom.github.io/assets/sla-trimix-poster.jpg">
<link rel="canonical" href="https://blacktreeboom.github.io/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="preload" href="assets/fonts/manrope.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="styles.css?v=20261216-certificate1"><script src="app.js?v=20261206-portrait1" defer></script></head>'''
html = head + f'''<body data-language="en"><a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="header-inner"><a class="wordmark" href="#home" aria-label="Wei Shan homepage"><span class="monogram" aria-hidden="true">ws.</span><span>Wei Shan</span></a><nav aria-label="Main navigation">{nav}</nav><div class="header-actions"><div class="language-switch" role="group" aria-label="Choose language"><button type="button" data-language-choice="en" aria-label="Switch to English" aria-pressed="true">EN</button><button type="button" data-language-choice="zh" aria-label="切换为中文" aria-pressed="false">中文</button></div></div></div></header>
<main id="main"><section id="home" class="home-section wrap" aria-label="Homepage"><aside class="profile-rail">
<figure class="profile-photo"><img src="assets/wei-shan.jpg" width="452" height="533" alt="Portrait of Wei Shan / 单威" fetchpriority="high"></figure>
<div class="profile-name"><h1>{t('Wei Shan','单威')}</h1><span>{t('单威','Wei Shan')}</span></div>
<p class="profile-role">{t('Ph.D. student','博士研究生')}</p>
<p class="profile-focus">{t('Focusing on Embodied AI and robot learning.','专注于具身智能与机器人学习。')}</p>
<p class="profile-place">{icon('pin')}<span>{t('Guangzhou, China','中国 · 广州')}</span></p>
<div class="profile-links"><a href="mailto:{email}">{icon('mail')}<span>{t('Email','邮箱')}</span></a>{profile_social}</div>
<div class="profile-scholarship"><span class="scholarship-mark">CSC</span>
<span>{t(e(scholarship['name_en']), e(scholarship['name_zh']))}{month_label(scholarship['month'])}</span></div>
</aside><div class="home-main"><div class="home-intro"><h2>{t('About me','关于我')}</h2>
<p>{t('I am a Ph.D. student in Information and Communication Engineering at the <a href="https://www2.scut.edu.cn/ft/" target="_blank" rel="noopener">School of Future Technology</a>, <a href="https://www.scut.edu.cn/" target="_blank" rel="noopener">South China University of Technology</a>, advised by <a href="https://scholar.google.com/citations?user=pPsNBWUAAAAJ" target="_blank" rel="noopener">Prof. Cen Chen</a>.', '我目前在<a href="https://www.scut.edu.cn/" target="_blank" rel="noopener">华南理工大学</a><a href="https://www2.scut.edu.cn/ft/" target="_blank" rel="noopener">未来技术学院</a>攻读信息与通信工程博士学位，导师是<a href="https://scholar.google.com/citations?user=pPsNBWUAAAAJ" target="_blank" rel="noopener">陈岑教授</a>。')}</p>
<p>{t('My path began in biomedical engineering at Central South University, continued through brain science and cognition at Southern University of Science and Technology, and now leads to embodied intelligence. I study how robots can connect perception, semantic planning, and action—and recover when real-world execution goes wrong.', '我从中南大学的生物医学工程出发，在南方科技大学学习脑科学与认知，目前研究具身智能。我关注机器人如何连接感知、语义规划与行动，以及如何在真实环境中发现失败并恢复执行。')}</p>
<p class="home-invitation">{t('I welcome conversations about robot learning and intelligent systems that serve real human needs.', '欢迎交流机器人学习，以及让智能系统服务真实需求的研究想法。')}</p></div>
<section class="home-news" id="news"><div class="news-heading"><h2>{t('Latest news','最新动态')}</h2><a href="#publications">{t('View all papers','查看全部论文')}</a></div><ul class="news-list">{news_html}</ul></section></div></section>
<section id="education" class="education-section"><div class="wrap"><div class="education-heading"><h2>{t('Education','教育经历')}</h2><p>{t('From biomedical engineering to cognition and embodied intelligence.', '从生物医学工程、脑科学与认知，走向具身智能。')}</p></div><div class="education-list">{''.join(education_row(row) for row in education)}</div></div></section>
<section id="work" class="feature-section" aria-labelledby="work-title"><div class="featured wrap"><div class="feature-copy"><h2 id="work-title">SLA-TriMix</h2><p class="feature-context">NeurIPS 2026 RoboSyn-Challenge</p><p class="award-result"><svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M10 3h12v9a6 6 0 0 1-12 0V3Zm0 2H5v5a6 6 0 0 0 6 6M22 5h5v5a6 6 0 0 1-6 6M16 18v7M10 28h12M12 25h8"/></svg>{t('Third place worldwide','全球第三名')}</p><p class="feature-description">{t('Real-guided synthetic data generation and three-stage training for bimanual manipulation.', '真实数据引导的合成数据生成，<br>与面向双臂操作的三阶段训练。')}</p><p class="workshop-note">{t('Our report is registered as a<br>NeurIPS 2026 workshop contribution.', '团队报告已登记为<br>NeurIPS 2026 workshop contribution。')}</p><a class="feature-link" href="{e(a['competition_url'])}" target="_blank" rel="noopener">{t('Competition website','比赛官网')}</a></div>
<figure class="film"><div class="video-shell"><video id="project-video" controls playsinline preload="none" poster="{e(a['poster'])}" data-manifest="{e(a['video'])}" aria-label="SLA-TriMix promotional video"></video><button id="film-play" class="film-play" type="button" hidden><span class="play-label"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 11 7-11 7V5Z" fill="currentColor"/></svg>{t('Watch the film','播放宣传片')}</span></button></div><figcaption><span>{t('SLA-TriMix · Project film','SLA-TriMix · 项目宣传片')}</span><span>02:44</span></figcaption><p id="video-status" class="video-status" role="status" aria-live="polite"></p><noscript><p>Enable JavaScript to play the film.</p></noscript></figure></div></section>
<section class="research-section wrap" id="research"><div class="section-heading"><h2>{t('Research interests','研究方向')}</h2><p>{t('Planning, execution, and recovery in the physical world.', '关注机器人在物理世界中的规划、执行与恢复。')}</p></div><div class="research-grid"><div class="bio"><p>{t('My current work asks how robots can turn high-level instructions into executable skills, coordinate different policies, and respond when a task does not unfold as expected.', '我关注机器人如何把高层指令转化为可执行技能，如何协同不同策略，以及任务不按预期发展时如何及时应对。')}</p><p>{t('I am particularly interested in visual feedback, long-horizon manipulation, and reliable decision-making across perception, planning, and control.', '我尤其关注视觉反馈、长程操作，以及贯通感知、规划与控制的可靠决策。')}</p></div><div class="research-list"><article><h3>{t('Reliable robot behavior','可靠的机器人行为')}</h3><p>{t('Using visual feedback to monitor execution, recognize failures, and recover during long-horizon tasks.', '利用视觉反馈监测执行过程，在长程任务中识别失败并恢复。')}</p></article><article><h3>{t('Planning & skill orchestration','规划与技能协同')}</h3><p>{t('Connecting semantic plans with heterogeneous robot skills through adaptive execution and replanning.', '通过适应性执行与重规划，将语义计划连接到异构机器人技能。')}</p></article><article><h3>{t('Physical understanding & memory','物理理解与经验记忆')}</h3><p>{t('Learning from observations and interaction experience to support future manipulation.', '利用观测与交互经验理解物理世界，为后续机器人操作提供支持。')}</p></article></div></div></section>
<section id="publications" class="publications-section"><div class="publication-layout wrap"><div class="section-heading"><div><h2>{t('Selected publications','代表论文')}</h2><p>{t('Earlier work in population and mental health.','此前在人群健康与精神健康领域的研究。')}</p></div><a class="subtle-link" href="assets/publications.bib" download>{t('Download BibTeX','下载 BibTeX')}</a></div><div class="publication-main"><div class="filters" role="group" aria-label="Filter publications"><button type="button" data-filter="all" aria-pressed="true">{t('All publications','全部论文')}</button><button type="button" data-filter="first" aria-pressed="false">{t('First author','第一作者')}</button><span id="paper-count" aria-live="polite">{len(D['publications'])} papers</span></div><div class="papers">{''.join(paper(p) for p in D['publications'])}</div></div></div></section>
<section id="experience" class="experience-section wrap"><div class="section-heading"><h2>{t('Experience','实践经历')}</h2></div><div class="experience-list">{timeline(experience)}</div></section>
<section id="honors" class="honors-section wrap"><h2>{t('Selected honors','部分荣誉')}</h2><ul class="honors"><li><strong>{t('Third place worldwide','全球第三名')}</strong><span>NeurIPS 2026 RoboSyn-Challenge</span></li><li><strong>{t('Outstanding Graduate','优秀毕业生')}</strong><span>{t('Southern University of Science and Technology','南方科技大学')}</span></li><li><strong>{t('First Prize','一等奖')}</strong><span>{t('Human Anatomy Drawing Competition, Central South University','中南大学人体解剖学绘图大赛')}</span></li><li><strong>{t('Second Prize','二等奖')}</strong><span>{t('University-level “Internet+” Innovation and Entrepreneurship Competition','“互联网+”大学生创新创业大赛 · 校级')}</span></li></ul></section>
<section id="contact" class="contact-section"><div class="contact wrap"><div><h2>{t('Let’s exchange ideas.','一起交流新的想法。')}</h2><p>{t('For research conversations and collaboration.','欢迎学术交流与科研合作。')}</p><a class="contact-email" href="mailto:{email}">{email}</a></div><div class="contact-actions"><button id="copy-email" type="button">{t('Copy email','复制邮箱')}</button><div>{social}</div></div></div></section>
<footer class="wrap"><span>© 2026 Wei Shan · 单威</span><span>{t('Updated December 2026','更新于 2026 年 12 月')}</span><a href="#home">{t('Back to top','回到顶部')}</a></footer></main><div id="toast" role="status" aria-live="polite"></div></body></html>'''
# Preserve the full existing page at profile.html. Its sections and local anchors stay intact.
profile_head = head.replace('content="https://blacktreeboom.github.io/"', 'content="https://blacktreeboom.github.io/profile.html"').replace('href="https://blacktreeboom.github.io/"', 'href="https://blacktreeboom.github.io/profile.html"')
profile_html = html.replace(head, profile_head, 1)
(OUT / 'profile.html').write_text(profile_html)

# The new first page reuses the verified profile/news content, so future copy edits
# in the full page flow into the standalone Homepage without drifting.
header = html[html.index('<header class="header">'):html.index('</header>') + len('</header>')]
header = header.replace('class="wordmark" href="#home"', 'class="wordmark" href="index.html"', 1)
header = header.replace('href="#', 'href="profile.html#')
header = header.replace('<a href="index.html">', '<a href="index.html" class="active" aria-current="page">', 1)
home = html[html.index('<section id="home"'):html.index('<section id="education"')]
home = home.replace('id="home"', 'id="homepage"', 1).replace('id="news"', 'id="landing-news"', 1).replace('href="#publications"', 'href="profile.html#publications"', 1)
landing_head = head.replace('app.js?v=20261206-portrait1', 'homepage.js?v=20261206-portrait1')
legacy_hashes = ('home', 'news', 'education', 'work', 'research', 'publications', 'experience', 'honors', 'contact')
legacy_redirect = '<script>if (/^#(' + '|'.join(legacy_hashes) + ')$/.test(location.hash)) location.replace("profile.html" + location.hash);</script>'
landing_head = landing_head.replace('</head>', legacy_redirect + '</head>')
landing_html = landing_head + f'''<body class="landing-page" data-language="en"><a class="skip" href="#main">Skip to content</a>
{header}<main id="main">{home}<footer class="wrap"><span>© 2026 Wei Shan · 单威</span><span>{t('Updated December 2026','更新于 2026 年 12 月')}</span><a href="#homepage">{t('Back to top','回到顶部')}</a></footer></main></body></html>'''
(OUT / 'index.html').write_text(landing_html)
(OUT / 'assets/publications.bib').write_text('\n\n'.join(bib(p) for p in D['publications'])+'\n')
(OUT / '.nojekyll').write_text('')
print('Built standalone bilingual Homepage and full profile with SLA-TriMix film.')
