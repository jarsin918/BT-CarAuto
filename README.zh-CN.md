<p align="center">
  <a href="https://jarsin918.github.io/BT-CarAuto/"><img src="logo.webp" width="156" height="156" alt="BT CarAuto"></a>
</p>
<h1 align="center">BT CarAuto</h1>

[English](README.md) · **简体中文**　|　[官网](https://jarsin918.github.io/BT-CarAuto/zh.html) · [实车图集](https://jarsin918.github.io/BT-CarAuto/zh.html#photos) · [反馈问题](https://github.com/jarsin918/BT-CarAuto/issues) · [▶ 观看中文介绍视频 · 1:38](https://jarsin918.github.io/BT-CarAuto/zh.html#video) · [FAQ](#faq) · [☕ 请我喝杯咖啡](#coffee)

**同一首歌，换个车内氛围。** 照常用手机连蓝牙听歌，让车机显示大幅专辑封面、跟着音乐变换的背景色和播放进度。你可以在车机上切歌、暂停，还能在封面旁看到下一步转向。**车机无需支持 Android Auto。**

## 下载两个 APK，手机和车机各装一个

**两个都要下载。** 两端请使用同一版本（v4.8.3）。只装一个，手机和车机就无法互相同步。

| 下载 | 装在哪里 | 负责什么 |
| --- | --- | --- |
| **[① 下载手机端 APK](https://github.com/jarsin918/BT-CarAuto/releases/download/v4.8.3/BT-CarAuto-Phone-4.8.3.apk)** | Android 手机 | 从手机音乐和导航应用获取歌曲信息、封面和转向提示，发送给车机 |
| **[② 下载车机端 APK](https://github.com/jarsin918/BT-CarAuto/releases/download/v4.8.3/BT-CarAuto-Car-4.8.3.apk)** | Android 车机 | 显示封面、播放进度和导航提示，把播放控制指令传回手机 |

也可以打开[发布页](https://github.com/jarsin918/BT-CarAuto/releases/tag/v4.8.3)，在 **Assets** 中下载文件名带 **Phone** 和 **Car** 的两个 APK。**Source code** 是网站文件，**SHA256SUMS.txt** 用于校验安装包，两者都无需安装。

## [▶ 观看中文介绍视频 · 1:38](https://jarsin918.github.io/BT-CarAuto/zh.html#video)

[<img src="videos/intro-zh.jpg" width="220" alt="观看中文介绍视频 · 1:38">](https://jarsin918.github.io/BT-CarAuto/zh.html#video)

[English](https://jarsin918.github.io/BT-CarAuto/#video) · [简体中文](https://jarsin918.github.io/BT-CarAuto/zh.html#video)

## 同一辆车，同一块屏幕

| 安装前 · 原车播放器 | 安装后 · BT CarAuto |
| :---: | :---: |
| ![原车播放器界面](photos/stock.webp) | ![三张专辑封面与蓝色背景](photos/covers.webp) |
| **夜间大封面** | **导航与音乐分屏** |
| ![夜间大封面和波浪进度条](photos/classic.webp) | ![左侧导航提示与右侧音乐封面](photos/directions.webp) |

以上为开发者实车照片。[查看全部六种实拍效果](https://jarsin918.github.io/BT-CarAuto/zh.html#photos)，包括立体封面、霓虹边框和最近播放。

## 已经能用蓝牙听歌，为什么还要装？

蓝牙已经能把声音送到车里。BT CarAuto 把手机上的歌曲信息和导航提示也带到车机上。你可以继续用熟悉的音乐 App 和歌单，按自己的喜好换车机布局。

| 你可能遇到的问题 | BT CarAuto 怎么解决 |
| --- | --- |
| 车机没有 Android Auto，或者找不到支持它的 USB 接口 | 在兼容的 Android 车机上直接安装车机端，通过蓝牙与手机配对。 |
| 🔌 有线 Android Auto，USB 线一碰就断 | 日常听歌、切歌和查看转向提示都走蓝牙，线可以只用来充电。 |
| 🐢 车机配置低，运行完整版音乐 App 很卡 | 手机运行音乐 App，车机负责显示和控制，无需在车机上再装一份播放器。 |
| 🔥 长期开热点，手机发热又耗电 | 日常蓝牙同步无需热点或 Wi-Fi。在线听歌和导航可以继续用手机流量。 |
| 💸 想无线连接，还得买盒子 | 兼容车机无需另购无线转接器、CarPlay Box 或 Android AI Box。 |

## 我的车机能用吗？

- **系统**　手机和车机均需 Android 6.0 或以上，并能安装 APK。无法安装 APK 的原厂屏幕不适用。
- **内存**　车机日常蓝牙使用的最低配置为 1 GB RAM。流畅度受固件、后台应用和所选特效影响。
- **蓝牙**　支持大多数允许应用通过蓝牙传输数据的 Android 车机。能用蓝牙听歌，不一定能同步封面和导航提示。配对后，打开 BT CarAuto，运行**双端传图测试**即可检查连接。

## 第一次连接

1. 停好车，分别安装并打开手机端和车机端。
2. 在系统蓝牙设置中配对手机和车机，再到 BT CarAuto 中选择已配对的设备。
3. 跟随向导完成授权。在手机上允许通知访问，以便同步歌曲信息和导航提示。
4. 在手机上播放一首歌，检查车机上的歌名和封面，再试试暂停、切歌。
5. 在手机上启动 Google Maps 或 Waze 导航，查看车机是否显示下一步转向、距离和路名。

<a id="faq"></a>

## 常见问题与应用限制

**手机提示「受限设置」，无法开启通知访问？**

通知访问可能涉及私人信息。仅在确认安装包来源并信任开发者后操作。部分 Android 13 及以上手机可进入「设置 → 应用 → BT CarAuto 手机端 → 右上角 ⋮ → 允许受限设置」，再回到向导开启通知访问。菜单因机型而异。 [Android 官方说明](https://support.google.com/android/answer/12623953)

**为什么锁屏后音乐还在播，车机却不更新？**

解锁手机并打开 BT CarAuto。如果同步恢复，请检查手机端的电池和后台运行设置，确认系统没有暂停该应用。允许后台运行可能增加耗电。

**为什么能听歌，却没有专辑封面？**

蓝牙音频和封面传输使用不同的连接。先确认两端版本一致、应用已连接、手机已允许通知访问，再运行双端传图测试。若测试通过，换一首手机通知栏里有封面的歌试试。

**所有音乐 App 都能显示下一首、拖动进度或切歌吗？**

可用功能取决于播放器。部分应用只提供当前歌曲的信息，下一首可能显示问号。如果手机通知栏也无法切歌或拖动进度，车机上的相应操作可能同样受限。

**蓝牙能显示完整地图吗？为什么有些视频投屏是黑屏？**

蓝牙传送转向提示、距离和路名。显示完整地图需要两端连接可互通的 Wi-Fi 或热点，并在手机上授权共享屏幕。如果手机桌面能显示，只有某个视频黑屏，可能是该应用限制了屏幕共享。请停车后再测试视频。手机需支持 H.264 编码，车机需支持 H.264 解码。使用车机端临时热点还需 Android 8.0 或以上及固件支持。

**只装一个 APK 可以同步吗？**

需要两个。Phone 装在 Android 手机上，Car 装在 Android 车机上，版本要一致。车机需允许安装 APK，并向应用开放兼容的蓝牙数据连接。

**从测试版升级，为什么提示无法安装？**

v4.8.3 正式版更换了签名。如果无法覆盖安装，请先备份设置再卸载旧版，卸载会清除本地数据。根据[发布说明](https://github.com/jarsin918/BT-CarAuto/releases/tag/v4.8.3)，新签名安装包已完成校验，尚未重新实车验证。

<a id="coffee"></a>

## ☕ 请我喝杯咖啡

如果 BT CarAuto 让你更享受开车听歌的时间，欢迎请我喝杯咖啡。支持完全自愿，不影响下载或使用。

| [Wise · @jarsinn ↗](https://wise.com/pay/me/jarsinn) | Touch ’n Go · DuitNow QR |
| :---: | :---: |
| [<img src="support/wise.png" width="210" alt="Wise QR @jarsinn">](https://wise.com/pay/me/jarsinn) | [<img src="support/duitnow.png" width="210" alt="DuitNow QR NG JAR SIN">](support/duitnow.png) |
| [打开 Wise](https://wise.com/pay/me/jarsinn) | NG JAR SIN |

确认付款前请核对收款人。

## 实车改造与使用攻略

- [我如何拯救自己的 1GB RAM 老安卓车机](https://jarsin918.github.io/BT-CarAuto/guides/1gb-ram-android-head-unit-zh.html)
- [蓝牙有声音，车机却没封面。我是怎么查的？](https://jarsin918.github.io/BT-CarAuto/guides/bluetooth-album-art-android-head-unit-zh.html)
- [Android Auto 一碰线就断？我为什么把日常显示改走蓝牙](https://jarsin918.github.io/BT-CarAuto/guides/android-auto-disconnecting-bluetooth-zh.html)
- [老车机没有 Android Auto，先试哪种免费方案？](https://jarsin918.github.io/BT-CarAuto/guides/free-android-auto-alternatives-zh.html)
- [不开手机热点，安卓车机还能听歌、看导航吗？](https://jarsin918.github.io/BT-CarAuto/guides/android-head-unit-without-wifi-zh.html)
- [BT CarAuto 和 Android Auto，哪一个适合你？](https://jarsin918.github.io/BT-CarAuto/guides/bt-carauto-vs-android-auto-zh.html)
- [老安卓车机太卡，该换主机了吗？](https://jarsin918.github.io/BT-CarAuto/guides/android-player-upgrade-guide-zh.html)

## 反馈与说明

[提交问题](https://github.com/jarsin918/BT-CarAuto/issues)时，请注明手机和车机型号、Android 版本、两端 App 版本、复现步骤及传图测试结果。公开截图和日志请遮住位置、手机号、蓝牙地址等个人信息，请勿上传未经脱敏的实车报告。

BT CarAuto（`jarsin918/BT-CarAuto`）为独立项目，与 Google Play 上名为“CarAuto BT”的其他应用无关。此仓库提供官网和安装包下载，应用源码未公开。 [第三方声明](NOTICE.txt)
