const lang = document.querySelector('#lang');
const labels = document.querySelectorAll('[data-zh]');
labels.forEach(el => el.dataset.en = el.textContent);
function render(en) {
  selectIntro(en ? "en" : "zh");
  document.documentElement.lang = en ? 'en' : 'zh-Hans';
  labels.forEach(el => el.textContent = en ? el.dataset.en : el.dataset.zh);
  lang.textContent = en ? '简体中文' : 'English';
}

const intro = document.querySelector('#video video');
const versions = document.querySelectorAll('[data-video]');
function selectIntro(code) {
  versions.forEach(button => button.setAttribute('aria-pressed', button.dataset.video === code));
  const src = 'videos/intro-' + code;
  if (intro.getAttribute('src') === src + '.mp4?v=2') return;
  intro.pause();
  intro.poster = src + '.jpg';
  intro.src = src + '.mp4?v=2';
  intro.setAttribute('aria-label', code === 'zh' ? 'BT CarAuto 中文介绍' : 'BT CarAuto intro in English');
  document.querySelector('#video a').href = intro.src;
}
versions.forEach(button => button.onclick = () => selectIntro(button.dataset.video));
if (new URLSearchParams(location.search).get('lang') === 'zh') render(false);
lang.onclick = () => render(document.documentElement.lang !== 'en');
const tabs = document.querySelectorAll('.tabs button');
tabs.forEach((button,index) => button.onclick = () => {
  document.querySelector('#heroPhoto').hidden = index !== 0;
  document.querySelector('#unit').hidden = index === 0;
  document.querySelector('#unit').className = ['', 'wide', 'wide vinyl'][index-1] || '';
  tabs.forEach(el => el.setAttribute('aria-pressed',el===button));
});

const shots = document.querySelectorAll('.shot');
const choices = [...document.querySelectorAll('.choices button')];
const viewer = document.querySelector('#viewer');
let selected = 0;
function selectPhoto(index) {
  selected = index;
  choices.forEach((button,i) => button.setAttribute('aria-pressed', i === index));
  shots[1].querySelector('img').src = choices[index].querySelector('img').src;
  if (viewer.open) showPhoto(1);
}
function showPhoto(i) {
  viewer.querySelector('img').src = shots[i].querySelector('img').src;
  viewer.querySelector('strong').textContent = (i ? choices[selected] : shots[0]).textContent;
  if (!viewer.open) viewer.showModal();
}
choices.forEach((button,i) => button.onclick = () => selectPhoto(i));
shots.forEach((button,i) => button.onclick = () => showPhoto(i));
viewer.querySelector('button').onclick = () => viewer.close();
viewer.onclick = event => { if (event.target === viewer) viewer.close(); };
viewer.onkeydown = event => {
  if (['ArrowLeft','ArrowRight'].includes(event.key))
    selectPhoto((selected + (event.key === 'ArrowRight' ? 1 : -1) + choices.length) % choices.length);
};
