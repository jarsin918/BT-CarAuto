# BT CarAuto

[简体中文](README.md) · **English**　|　[Website](https://jarsin918.github.io/BT-CarAuto/) · [In-car photos](https://jarsin918.github.io/BT-CarAuto/#photos) · [Report an issue](https://github.com/jarsin918/BT-CarAuto/issues)

**Same playlist, a new mood.** Keep playing music from your phone over Bluetooth. Give your dash full-size album art, backgrounds that pick up the colors of each cover, and a live progress bar. Pause, skip tracks and see your next turn alongside the music. **Your head unit doesn’t need Android Auto.**

## Download both APKs, one for each device

**You need both apps to sync.** Install the same version (v4.8.3) on both devices.

| Download | Install on | What it does |
| --- | --- | --- |
| **[① Download Phone APK](https://github.com/jarsin918/BT-CarAuto/releases/download/v4.8.3/BT-CarAuto-Phone-4.8.3.apk)** | Android phone | Sends track details, artwork and turn prompts from your music and navigation apps to the dash. |
| **[② Download Car APK](https://github.com/jarsin918/BT-CarAuto/releases/download/v4.8.3/BT-CarAuto-Car-4.8.3.apk)** | Android head unit | Displays artwork, playback progress and directions, and sends playback commands back to your phone. |

You can also open the [release page](https://github.com/jarsin918/BT-CarAuto/releases/tag/v4.8.3) and download the **Phone** and **Car** APKs under **Assets**. The **Source code** archives contain the website. **SHA256SUMS.txt** contains file checksums. Neither is an installer.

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
- **Bluetooth** — Most head units that expose standard Bluetooth serial connections (SPP/RFCOMM) to apps are supported, along with compatible Topway GOC models. Bluetooth audio can work even when the head unit blocks artwork and navigation data. Run the built-in **image transfer test** after pairing to check the data connection.

## First connection

1. Park the car. Install and open the Phone app on your phone and the Car app on the head unit.
2. Pair the devices in system Bluetooth settings, then select the paired device in BT CarAuto.
3. Follow the setup prompts. Allow notification access on your phone to sync track details and directions.
4. Play a song on your phone. Look for the title and artwork on the dash, then try pausing and skipping.
5. Start navigation in Google Maps or Waze on your phone. Check the dash for the next turn, distance and road name.

## Frequently asked questions

**Why can I hear music but see no artwork?**

Check that the app versions match, the apps are connected and notification access is enabled on the phone. Run the image transfer test. If it passes, try a track with visible artwork in your phone’s media notification. The information available varies by player.

**Can I see the full map over Bluetooth?**

Bluetooth carries turn prompts. For the full phone map, use wireless screen mirroring. Connect both devices to a Wi-Fi network or hotspot that allows them to communicate, then grant screen-sharing permission on your phone. The phone must encode H.264 and the head unit must decode it. The Car app’s temporary hotspot requires Android 8.0 or later and compatible firmware.

**What if I’m upgrading from a test build?**

The v4.8.3 release uses a new signing key. If you can’t install over a test build, back up settings before uninstalling it. Uninstalling clears local data. The [release notes](https://github.com/jarsin918/BT-CarAuto/releases/tag/v4.8.3) confirm that package checks passed and the newly signed build still awaits another in-car test.

## Feedback and notices

When [reporting an issue](https://github.com/jarsin918/BT-CarAuto/issues), include device models, Android versions, both app versions, steps to reproduce and the image transfer test result. Remove locations, phone numbers and Bluetooth addresses from screenshots and logs. Keep unredacted vehicle reports private.

This repository hosts the website and release downloads. Application source is private. [Third-party notices](NOTICE.txt)
