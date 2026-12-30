<p align="center">
  <a href="https://jarsin918.github.io/BT-CarAuto/"><img src="logo.webp" width="156" height="156" alt="BT CarAuto"></a>
</p>
<h1 align="center">BT CarAuto</h1>

**English** · [简体中文](README.zh-CN.md)　|　[Website](https://jarsin918.github.io/BT-CarAuto/) · [In-car photos](https://jarsin918.github.io/BT-CarAuto/#photos) · [Report an issue](https://github.com/jarsin918/BT-CarAuto/issues) · [▶ Watch the English intro · 1:40](https://jarsin918.github.io/BT-CarAuto/#video) · [FAQ](#faq) · [☕ Buy me a coffee](#coffee)

**Same playlist, a new mood.** Keep playing music from your phone over Bluetooth. Give your dash full-size album art, backgrounds that pick up the colors of each cover, and a live progress bar. Pause, skip tracks and see your next turn alongside the music. **Your head unit doesn’t need Android Auto.**

## Download both APKs, one for each device

**You need both apps to sync.** Install the same version (v4.8.3) on both devices.

| Download | Install on | What it does |
| --- | --- | --- |
| **[① Download Phone APK](https://github.com/jarsin918/BT-CarAuto/releases/download/v4.8.3/BT-CarAuto-Phone-4.8.3.apk)** | Android phone | Sends track details, artwork and turn prompts from your music and navigation apps to the dash. |
| **[② Download Car APK](https://github.com/jarsin918/BT-CarAuto/releases/download/v4.8.3/BT-CarAuto-Car-4.8.3.apk)** | Android head unit | Displays artwork, playback progress and directions, and sends playback commands back to your phone. |

You can also open the [release page](https://github.com/jarsin918/BT-CarAuto/releases/tag/v4.8.3) and download the **Phone** and **Car** APKs under **Assets**. The **Source code** archives contain the website. **SHA256SUMS.txt** contains file checksums. Neither is an installer.

## [▶ Watch the English intro · 1:40](https://jarsin918.github.io/BT-CarAuto/#video)

[<img src="videos/intro-en.jpg" width="220" alt="Watch the English intro · 1:40">](https://jarsin918.github.io/BT-CarAuto/#video)

[English](https://jarsin918.github.io/BT-CarAuto/#video) · [简体中文](https://jarsin918.github.io/BT-CarAuto/zh.html#video)

## Same car, same screen

| Before · Original player | After · BT CarAuto |
| :---: | :---: |
| ![Original player](photos/stock.webp) | ![Three covers against a blue background](photos/covers.webp) |
| **Large artwork at night** | **Directions and music** |
| ![Large cover and wave progress bar](photos/classic.webp) | ![Turn prompts on the left and music on the right](photos/directions.webp) |

These photos are from the developer’s car. [Explore all six in-car views](https://jarsin918.github.io/BT-CarAuto/#photos), including 3D covers, neon frames and recently played tracks.

## I already play music over Bluetooth. What do I gain?

Bluetooth brings the sound into your car. BT CarAuto brings track details and directions to the screen too. Keep your favorite music app and playlists, and choose how the dashboard looks.

| What gets in the way | How BT CarAuto helps |
| --- | --- |
| No Android Auto support or compatible USB port | Install the Car app directly on a compatible Android head unit and pair it with your phone over Bluetooth. |
| 🔌 Wired Android Auto disconnects when the cable moves | Music, playback controls and turn prompts work over Bluetooth. Keep the cable for charging. |
| 🐢 A full music app slows down the head unit | Your phone runs the music app. The head unit handles the display and controls without a second full player. |
| 🔥 Running a hotspot heats up the phone and drains the battery | Everyday Bluetooth sync works without Wi-Fi or a hotspot. Streaming and navigation can use your phone’s mobile data. |
| 💸 Going wireless means buying extra hardware | Compatible head units don’t need a wireless adapter, CarPlay Box or Android AI Box. |

## Will it work in my car?

- **System** — Both devices need Android 6.0 or later and must allow APK installation. Factory screens that block APK installation are unsupported.
- **Memory** — The minimum for everyday Bluetooth use is 1 GB of RAM on the head unit. Performance depends on firmware, background apps and visual effects.
- **Bluetooth** — BT CarAuto works with most Android head units that let apps send data over Bluetooth. Music can play even if artwork and directions can’t sync. After pairing, run the **image transfer test** in BT CarAuto to check the connection.

## First connection

1. Park the car. Install and open the Phone app on your phone and the Car app on the head unit.
2. Pair the devices in system Bluetooth settings, then select the paired device in BT CarAuto.
3. Follow the setup prompts. Allow notification access on your phone to sync track details and directions.
4. Play a song on your phone. Look for the title and artwork on the dash, then try pausing and skipping.
5. Start navigation in Google Maps or Waze on your phone. Check the dash for the next turn, distance and road name.

<a id="faq"></a>

## FAQs and app limitations

**Android blocks notification access with a “Restricted setting” message. What can I do?**

Notification access can expose private information. Proceed only if you trust the developer and have verified the APK source. On some Android 13+ phones, go to Settings → Apps → BT CarAuto (Phone) → ⋮ → Allow restricted settings. Return to setup to enable notification access. Menus vary by device. [Android Help](https://support.google.com/android/answer/12623953)

**Music keeps playing, but the dash stops updating when I lock my phone. Why?**

Unlock the phone and reopen BT CarAuto. If sync resumes, check whether battery or background restrictions are pausing the Phone app. Allowing background activity may increase battery use.

**Why can I hear music but see no artwork?**

Audio and artwork use separate connections. Check that the app versions match, both apps are connected and notification access is enabled. Run the image transfer test. If it passes, try a song with visible artwork in the phone’s media notification.

**Can every music app preview the next song, seek and skip tracks?**

Features depend on the player. Some apps share only the current track, so the next cover may show a question mark. If the phone’s media notification lacks seek or skip controls, those actions may also be unavailable on the dash.

**Can Bluetooth show the full map? Why do some videos go black?**

Bluetooth carries turn prompts, distances and road names. A full map requires a shared Wi-Fi network or hotspot and screen-sharing permission. If the home screen mirrors but one video goes black, that app may restrict screen sharing. Test video only while parked. The phone must encode H.264 and the head unit must decode it. The Car app’s temporary hotspot requires Android 8.0 or later and compatible firmware.

**Can I sync with just one APK?**

Install Phone on the Android phone and Car on the Android head unit. Use matching versions. The head unit must allow APK installation and provide a compatible Bluetooth data connection.

**Why won’t the release install over a test build?**

The v4.8.3 release uses a new signing key. If you can’t install over a test build, back up settings before uninstalling it. Uninstalling clears local data. The [release notes](https://github.com/jarsin918/BT-CarAuto/releases/tag/v4.8.3) confirm that package checks passed and the newly signed build still awaits another in-car test.

<a id="coffee"></a>

## ☕ Buy me a coffee

If BT CarAuto makes your drives more enjoyable, you can buy me a coffee. Support is optional and never required to download or use the apps.

| [Wise · @jarsinn ↗](https://wise.com/pay/me/jarsinn) | Touch ’n Go · DuitNow QR |
| :---: | :---: |
| [<img src="support/wise.png" width="210" alt="Wise QR @jarsinn">](https://wise.com/pay/me/jarsinn) | [<img src="support/duitnow.png" width="210" alt="DuitNow QR NG JAR SIN">](support/duitnow.png) |
| [Open Wise](https://wise.com/pay/me/jarsinn) | NG JAR SIN |

Check the recipient before confirming your payment.

## Real-car guides

- [How I Revived My Old Android Head Unit with 1 GB of RAM](https://jarsin918.github.io/BT-CarAuto/guides/1gb-ram-android-head-unit.html)
- [Bluetooth Music Played, but Where Was the Album Art?](https://jarsin918.github.io/BT-CarAuto/guides/bluetooth-album-art-android-head-unit.html)
- [Android Auto Drops When the Cable Moves? Why I Built a Bluetooth Dashboard](https://jarsin918.github.io/BT-CarAuto/guides/android-auto-disconnecting-bluetooth.html)
- [No Android Auto? What to Try for Free on an Older Head Unit](https://jarsin918.github.io/BT-CarAuto/guides/free-android-auto-alternatives.html)
- [Can I Use My Android Head Unit Without a Phone Hotspot?](https://jarsin918.github.io/BT-CarAuto/guides/android-head-unit-without-wifi.html)
- [BT CarAuto vs Android Auto. Which Fits Your Drive?](https://jarsin918.github.io/BT-CarAuto/guides/bt-carauto-vs-android-auto.html)
- [Slow Android Head Unit? Four Checks Before You Replace It](https://jarsin918.github.io/BT-CarAuto/guides/android-player-upgrade-guide.html)

## Feedback and notices

When [reporting an issue](https://github.com/jarsin918/BT-CarAuto/issues), include device models, Android versions, both app versions, steps to reproduce and the image transfer test result. Remove locations, phone numbers and Bluetooth addresses from screenshots and logs. Keep unredacted vehicle reports private.

BT CarAuto by `jarsin918` is an independent project and is not affiliated with the unrelated “CarAuto BT” app on Google Play. This repository hosts the website and release downloads. Application source is private. [Third-party notices](NOTICE.txt)
