'use strict';
// Every fresh page load starts in English; the visitor explicitly selects Chinese.
const languageButtons = [...document.querySelectorAll('[data-language-choice]')];
function setLanguage(lang) {
  const language = lang === 'zh' ? 'zh' : 'en';
  document.body.dataset.language = language;
  document.documentElement.lang = language === 'zh' ? 'zh-CN' : 'en';
  document.title = language === 'zh' ? '单威 · Wei Shan | 个人学术主页' : 'Wei Shan · 单威 | Embodied Intelligence';
  languageButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.languageChoice === language)));
}
languageButtons.forEach(button => button.addEventListener('click', () => setLanguage(button.dataset.languageChoice)));

// Older shared root URLs used section hashes. Honor both direct visits and
// hash changes made while the standalone Homepage is already open.
function redirectLegacyHash() {
  if (/^#(home|news|education|work|research|publications|experience|honors|contact)$/.test(location.hash)) {
    location.replace(new URL('profile.html' + location.hash, location.href));
  }
}
window.addEventListener('hashchange', redirectLegacyHash);
redirectLegacyHash();
