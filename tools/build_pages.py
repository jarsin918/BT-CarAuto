"""Run python tools/build_pages.py after editing index.html or its data-zh translations."""
import json
import re
import subprocess
from pathlib import Path
from html import escape

root = Path(__file__).resolve().parents[1]
base = 'https://jarsin918.github.io/BT-CarAuto/'
repo = 'https://github.com/jarsin918/BT-CarAuto'
source = (root/'index.html').read_text(encoding='utf8')
urls = [base, base+'zh.html']
for zh, url in enumerate(urls):
    code = ['en','zh'][zh]
    lang = ['en','zh-Hans'][zh]
    title = ['BT CarAuto – Bluetooth Music & Navigation for Android Head Units',
             'BT CarAuto 安卓车机播放器｜蓝牙同步专辑封面与导航提示'][zh]
    desc = ['Free Android phone and head unit apps for album art, playback controls and turn prompts over Bluetooth. No Android Auto required. Get both APKs and check compatibility.',
            'BT CarAuto 让兼容的安卓车机通过蓝牙显示手机音乐封面、播放进度和导航提示，无需 Android Auto。查看 1 GB 车机使用条件、实车照片、安装教程并免费下载手机端与车机端 APK。'][zh]
    video = base+'videos/intro-'+code
    data = {'@context':'https://schema.org','@graph':[
        {'@type':'SoftwareApplication','@id':url+'#app','name':'BT CarAuto',
         'url':url,'description':desc,'sameAs':repo,'image':base+'logo.webp',
         'screenshot':base+'photos/covers.webp','operatingSystem':'Android 6.0+',
         'applicationCategory':'MultimediaApplication','softwareVersion':re.search(r'BT CARAUTO &nbsp; / &nbsp; V([\d.]+)',source)[1],
         'downloadUrl':re.findall(r'href="(https://github.com/[^"]+\.apk)"',source),
         'offers':{'@type':'Offer','price':'0','priceCurrency':'USD','url':url+'#download'}},
        {'@type':'VideoObject','@id':url+'#video','inLanguage':lang,
         'name':['BT CarAuto for Android head units – English introduction','BT CarAuto 安卓车机中文介绍'][zh],
         'description':['See the original player and BT CarAuto on the same screen, then check Bluetooth compatibility and dashboard layouts.',
                        '对比原车播放器与 BT CarAuto 的实车效果，了解蓝牙连接条件和车机布局。'][zh],
         'about':{'@id':url+'#app'},'thumbnailUrl':video+'.jpg','contentUrl':video+'.mp4?v=2',
         'uploadDate':'2026-12-30T14:50:29+08:00','duration':['PT1M39.5S','PT1M38.233S'][zh]}]}
    assert len(data['@graph'][0]['downloadUrl']) == 2
    meta = f"""<!-- search -->
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{base}">
<link rel="alternate" hreflang="zh-Hans" href="{urls[1]}">
<link rel="alternate" hreflang="x-default" href="{base}">
<meta property="og:site_name" content="BT CarAuto">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}photos/covers.webp">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False,indent=2)}</script>
<!-- /search -->"""
    page = re.sub(r'<!-- search -->.*?<!-- /search -->',lambda _:meta,source,flags=re.S)
    if zh:
        page = re.sub(r' data-zh="([^"]*)">[^<]*<',lambda m:'>'+m[1]+'<',page)
        assert 'data-zh=' not in page
        page = page.replace('lang="en"','lang="zh-Hans"',1).replace('href="zh.html" id="lang" hreflang="zh-Hans">简体中文','href="./" id="lang" hreflang="en">English')
        page = page.replace('videos/intro-en','videos/intro-zh').replace('BT CarAuto intro in English','BT CarAuto 中文介绍')
        page = page.replace('guides/1gb-ram-android-head-unit.html','guides/1gb-ram-android-head-unit-zh.html')
        page = page.replace('guides/bluetooth-album-art-android-head-unit.html','guides/bluetooth-album-art-android-head-unit-zh.html')
        page = page.replace('guides/android-auto-disconnecting-bluetooth.html','guides/android-auto-disconnecting-bluetooth-zh.html')
        page = page.replace('guides/free-android-auto-alternatives.html','guides/free-android-auto-alternatives-zh.html')
        page = page.replace('guides/android-head-unit-without-wifi.html','guides/android-head-unit-without-wifi-zh.html')
        page = page.replace('guides/bt-carauto-vs-android-auto.html','guides/bt-carauto-vs-android-auto-zh.html')
        page = page.replace('guides/android-player-upgrade-guide.html','guides/android-player-upgrade-guide-zh.html')
        page = page.replace('BT CarAuto running on a 1GB RAM Android 8.1 head unit at night','BT CarAuto 在 1GB RAM Android 8.1 老车机上的夜间实拍')
        page = page.replace('Floating album covers displayed on an Android head unit over Bluetooth without a Wi-Fi hotspot','BT CarAuto 在安卓车机上通过蓝牙免热点显示的悬浮专辑封面')
        page = page.replace('BT CarAuto split view showing Google Maps turn prompts and album art over Bluetooth without a USB cable','BT CarAuto 通过蓝牙显示 Google Maps 转向提示与专辑封面分屏，无需 USB 线')
        page = page.replace('BT CarAuto three-cover gallery running on an older Android head unit without Android Auto','BT CarAuto 三张专辑封面画廊在老款无 Android Auto 安卓车机上的白天实拍')
        page = page.replace('BT CarAuto playing album art over Bluetooth on an Android head unit without WiFi or hotspot','BT CarAuto 在无 WiFi 无热点的安卓车机上通过蓝牙显示专辑封面')
        page = page.replace('BT CarAuto deep blue edge-blended album art compared against standard Android Auto','BT CarAuto 深蓝边缘融合专辑封面与标准 Android Auto 对比示意图')
        page = page.replace('BT CarAuto Polaroid cover layout on an upgraded aftermarket Android player at night','BT CarAuto 拍立得封面布局在升级后的后装安卓车机上夜间实拍')
        page = page.replace('data-video="zh" aria-pressed="false"','data-video="zh" aria-pressed="true"').replace('data-video="en" aria-pressed="true"','data-video="en" aria-pressed="false"')
        page = page.replace('Three album covers on an Android head unit','安卓车机上的三张专辑封面')
        page = page.replace('<!doctype html>','<!doctype html>\n<!-- Generated by tools/build_pages.py from index.html -->')
    (root/['index.html','zh.html'][zh]).write_text(page,encoding='utf8')
def git_lastmod(rel_path: str) -> str:
    try:
        out = subprocess.check_output(
            ['git', 'log', '-1', '--format=%cs', '--', rel_path],
            cwd=root, text=True
        ).strip()
        if out:
            return out
    except Exception:
        pass
    return '2026-12-30'

entries = [(base, git_lastmod('index.html')), (base + 'zh.html', git_lastmod('zh.html'))]
if (root / 'guides').exists():
    for p in sorted((root / 'guides').glob('*.html')):
        entries.append((base + 'guides/' + p.name, git_lastmod('guides/' + p.name)))
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
    ''.join(f'  <url><loc>{url}</loc><lastmod>{mod}</lastmod></url>\n' for url, mod in entries)+'</urlset>\n',encoding='utf8')
