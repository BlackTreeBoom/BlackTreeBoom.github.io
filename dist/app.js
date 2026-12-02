'use strict';
const toggle = document.getElementById('language-toggle');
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
  toggle.textContent = language === 'en' ? '中文' : 'EN';
  toggle.setAttribute('aria-label', language === 'en' ? '切换为中文' : 'Switch to English');
  document.title = language === 'zh' ? '单威 · Wei Shan | 个人学术主页' : 'Wei Shan · 单威 | Embodied Intelligence';
  updateCount();
  try { localStorage.setItem('wei-shan-language', language); } catch (_) {}
}
try { setLanguage(localStorage.getItem('wei-shan-language') || 'en'); } catch (_) { setLanguage('en'); }
toggle.addEventListener('click', () => setLanguage(language === 'en' ? 'zh' : 'en'));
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
  let current = navLinks[0];
  navLinks.forEach(link => {
    const section = document.querySelector(link.hash);
    if (section && section.getBoundingClientRect().top <= 140) current = link;
  });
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
updateActiveNav();
