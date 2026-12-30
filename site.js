const lang = document.querySelector('#lang');
const labels = document.querySelectorAll('[data-en]');
labels.forEach(el => el.dataset.zh = el.textContent);
function render(en) {
  document.documentElement.lang = en ? 'en' : 'zh-Hans';
  labels.forEach(el => el.textContent = en ? el.dataset.en : el.dataset.zh);
  lang.textContent = en ? '中文' : 'English';
}
render(!navigator.language.startsWith('zh'));
lang.onclick = () => render(document.documentElement.lang !== 'en');
const tabs = document.querySelectorAll('.tabs button');
tabs.forEach((button,index) => button.onclick = () => {
  document.querySelector('#unit').className = ['', 'wide', 'wide vinyl'][index];
  tabs.forEach(el => el.setAttribute('aria-pressed',el===button));
});
