'use strict';
const languageButtons = [...document.querySelectorAll('[data-language-choice]')];
let language = 'en';
let selectedFilter = 'all';
let toastTimer;
function updateCount() {
  const count = [...document.querySelectorAll('.paper')].filter(p => !p.hidden).length;
  document.getElementById('paper-count').textContent = language === 'zh' ? `${count} 篇论文` : `${count} papers`;
}
function setLanguage(lang) {
  language = lang === 'zh' ? 'zh' : 'en';
  document.body.dataset.language = language;
  document.documentElement.lang = language === 'zh' ? 'zh-CN' : 'en';
  languageButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.languageChoice === language)));
  document.title = language === 'zh' ? '单威 · Wei Shan | 个人学术主页' : 'Wei Shan · 单威 | Embodied Intelligence';
  updateCount();
  updateActiveNav();
}
// Every fresh visit starts in English. Language changes are explicit and page-local.
languageButtons.forEach(button => button.addEventListener('click', () => setLanguage(button.dataset.languageChoice)));
document.querySelectorAll('[data-filter]').forEach(button => button.addEventListener('click', () => {
  selectedFilter = button.dataset.filter;
  document.querySelectorAll('[data-filter]').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
  document.querySelectorAll('.paper').forEach(p => { p.hidden = selectedFilter === 'first' && p.dataset.first !== 'true'; });
  updateCount();
}));
function toast(message) {
  const el = document.getElementById('toast');
  el.textContent = message;
  el.classList.add('visible');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('visible'), 2400);
}
async function copyText(text, source) {
  try {
    await navigator.clipboard.writeText(text);
    toast(language === 'zh' ? '已复制到剪贴板' : 'Copied to clipboard');
  } catch (_) {
    if (source) {
      const range = document.createRange();
      range.selectNodeContents(source);
      const selection = window.getSelection();
      selection.removeAllRanges(); selection.addRange(range);
    }
    toast(language === 'zh' ? '请选中文字后复制' : 'Select and copy the text manually');
  }
}
document.getElementById('copy-email').addEventListener('click', () => {
  const link = document.querySelector('.contact a');
  copyText(link.textContent, link);
});
document.querySelectorAll('.copy-bib').forEach(button => button.addEventListener('click', () => {
  const pre = button.previousElementSibling;
  copyText(pre.textContent, pre);
}));
const navLinks = [...document.querySelectorAll('nav a')];
let scrollScheduled = false;
function updateActiveNav() {
  let current = navLinks.find(link => link.hash) || navLinks[0];
  navLinks.forEach(link => {
    const section = link.hash ? document.getElementById(link.hash.slice(1)) : null;
    if (section && section.getBoundingClientRect().top <= 140) current = link;
  });
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
    current = navLinks[navLinks.length - 1];
  }
  navLinks.forEach(link => {
    const active = link === current;
    link.classList.toggle('active', active);
    if (active) link.setAttribute('aria-current', 'location'); else link.removeAttribute('aria-current');
  });
  scrollScheduled = false;
}
window.addEventListener('scroll', () => {
  if (!scrollScheduled) { scrollScheduled = true; requestAnimationFrame(updateActiveNav); }
}, { passive: true });
window.addEventListener('resize', updateActiveNav);
setLanguage('en');

// Fetch small static assets only after the visitor requests the complete film.
const film = document.getElementById('project-video');
const filmButton = document.getElementById('film-play');
const filmStatus = document.getElementById('video-status');
const initialFilmLabel = filmButton.innerHTML;
let filmReady = false;
let filmObjectUrl;
film.controls = false;
film.setAttribute('aria-hidden', 'true');
filmButton.hidden = false;
filmButton.addEventListener('click', async () => {
  filmButton.disabled = true;
  filmStatus.textContent = '';
  try {
    if (!filmReady) {
      const manifestUrl = new URL(film.dataset.manifest, document.baseURI);
      const manifestResponse = await fetch(manifestUrl, { cache: 'no-cache' });
      if (!manifestResponse.ok) throw new Error('Video manifest unavailable');
      const manifest = await manifestResponse.json();
      const pieces = new Array(manifest.parts.length);
      let next = 0;
      let loaded = 0;
      const progress = () => {
        const percent = Math.round(loaded / manifest.bytes * 100);
        filmButton.innerHTML = `<span>${language === 'zh' ? '正在加载视频' : 'Loading film'} ${percent}%</span>`;
      };
      progress();
      const worker = async () => {
        while (next < manifest.parts.length) {
          const index = next++;
          const response = await fetch(new URL(manifest.parts[index], manifestUrl));
          if (!response.ok) throw new Error('Video part unavailable');
          pieces[index] = await response.arrayBuffer();
          loaded += pieces[index].byteLength;
          progress();
        }
      };
      await Promise.all(Array.from({ length: Math.min(4, pieces.length) }, worker));
      if (loaded !== manifest.bytes) throw new Error('Incomplete video');
      filmObjectUrl = URL.createObjectURL(new Blob(pieces, { type: manifest.mime }));
      film.src = filmObjectUrl;
      filmReady = true;
      film.controls = true;
      film.removeAttribute('aria-hidden');
    }
    try {
      await film.play();
      filmButton.hidden = true;
    } catch (_) {
      filmButton.innerHTML = initialFilmLabel;
      filmStatus.textContent = language === 'zh' ? '视频已准备好，请点击播放。' : 'The film is ready. Press play to start.';
    }
  } catch (_) {
    filmButton.innerHTML = initialFilmLabel;
    filmStatus.textContent = language === 'zh' ? '视频暂时未能加载，请检查网络后重试。' : 'The film could not load. Check your connection and try again.';
  } finally {
    filmButton.disabled = false;
  }
});
window.addEventListener('pagehide', event => {
  if (!event.persisted && filmObjectUrl) URL.revokeObjectURL(filmObjectUrl);
});
