<p align="center">
  <img src="assets/cover-en.png" alt="Vialum — Optimize Windows. Stay in control." width="100%">
</p>

<p align="center">
  <b>English</b> · <a href="README.pt-BR.md">Português (Brasil)</a>
</p>

<p align="center">
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases"><img alt="Latest version" src="https://img.shields.io/github/v/release/yarlleyzin/vialum-downloads?include_prereleases&label=version&color=C6F35B&labelColor=0B1A1D&style=for-the-badge"></a>
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/yarlleyzin/vialum-downloads/total?label=downloads&color=58D6A8&labelColor=0B1A1D&style=for-the-badge"></a>
  <img alt="Windows 10 and 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-8DBDFF?labelColor=0B1A1D&style=for-the-badge&logo=windows11&logoColor=white">
  <img alt="Languages" src="https://img.shields.io/badge/languages-EN%20%7C%20PT--BR-C6F35B?labelColor=0B1A1D&style=for-the-badge">
  <img alt="Telemetry" src="https://img.shields.io/badge/telemetry-none-58D6A8?labelColor=0B1A1D&style=for-the-badge">
</p>

<p align="center">
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases/latest"><b>⬇ Download Vialum</b></a>
  &nbsp;·&nbsp; <a href="https://yarlleyzin.github.io/vialum-downloads/">Website</a>
  &nbsp;·&nbsp; <a href="#features">Features</a>
  &nbsp;·&nbsp; <a href="#installation">Installation</a>
  &nbsp;·&nbsp; <a href="#safety-and-reversibility">Safety</a>
  &nbsp;·&nbsp; <a href="#faq">FAQ</a>
</p>


<!-- latest:start -->
<p align="center"><b>Latest version: <a href="https://github.com/yarlleyzin/vialum-downloads/releases/tag/v0.3.2">v0.3.2</a></b><br>
<a href="https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum-Setup-0.3.2.exe">⬇ Installer (Vialum-Setup-0.3.2.exe)</a> · <a href="https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum.exe">⬇ Portable (Vialum.exe)</a> · <a href="https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/SHA256SUMS.txt">SHA256SUMS.txt</a></p>
<!-- latest:end -->

---

**Vialum** is a Windows 11 and 10 optimizer built on one rule: **nothing changes until you've seen it.** Every tweak shows what it changes, why, the evidence behind it, the risks and how to undo it. The original value is saved before anything is written, and undo restores exactly what was there.

No "+50% FPS" promises, no registry "cleaners", and Windows security stays on.

<p align="center"><a href="https://yarlleyzin.github.io/vialum-downloads/#video-title">▶ Watch the 55-second video</a></p> alt="Selecting optimizations, previewing the changes, choosing a restore point and the history" width="88%"></p>

## Why Vialum

| | |
|---|---|
| 🔍 **Transparent** | A dry run reads your PC's real state and lists every key with its current value → new value, side effects and official source. |
| ↩️ **Reversible** | Each change is journaled before it happens and verified after. Undo one item or a whole session, restoring the real original value. |
| 🛡️ **Safe by design** | A verified Windows restore point first; the interface runs without admin rights; Defender, Firewall, Windows Update, UAC and anti-cheat protections are never touched. |
| 📏 **Honest** | Benchmarks separate real improvement from noise. Tweaks without evidence are left out on purpose — and the app explains why. |

## Features

| Area | What you get |
|---|---|
| **Optimizations** | 37 documented tweaks across performance, gaming, network, storage, privacy, interface and AI, each with risk, evidence, compatibility, admin and restart requirements. Profiles pre-select items for review — they never apply anything. |
| **Preview** | A full simulation of what would change on your PC, read from the live system. Nothing is written. |
| **Gaming** | Game Mode, hardware-accelerated GPU scheduling, optimizations for windowed games, background recording, pointer precision. No FPS claims. |
| **Power plans** | High performance or Ultimate Performance on desktops, with exact undo to your previous plan. Not offered on laptops or Modern Standby PCs, where Windows supports only Balanced. |
| **Network** | Latency, jitter and packet loss to your router and the internet; your DNS response time compared with Cloudflare, Google and Quad9; documented policies that keep update traffic from saturating your upload. |
| **Storage & cleanup** | Storage Sense, hibernation, reserved storage and CompactOS (all reversible); cleanup with a size preview; system maintenance clearly labelled **Permanent**. |
| **Essential programs** | Brave, Steam, 7-Zip, WinRAR, qBittorrent, Discord, VLC, Radmin VPN, every Visual C++ 2005–2022 runtime, DirectX and .NET — through the official winget source with hash verification. |
| **Startup & apps** | Enable or disable startup programs the same way Task Manager does; remove Store apps selectively while Store, Xbox/Game Pass and security components stay protected. |
| **Benchmarks** | Idle CPU and memory before/after with noise analysis: proven improvement, within the margin, inconclusive or regression. |
| **History** | Tamper-evident journal, undo by item or session, detection of changes made by other programs, exportable report. |
| **System** | Secure Boot, TPM, VBS/HVCI, BitLocker, UAC and Microsoft Defender status — read-only. |
| **Languages & updates** | Full English and Brazilian Portuguese, detected from Windows and switchable live. Built-in update check with SHA-256 verification. |

<details>
<summary><b>📸 Screenshots</b></summary>
<br>

| Optimization details | Preview of changes |
|---|---|
| <img src="assets/screens/en-details.png" alt="Optimization details"> | <img src="assets/screens/en-simulate.png" alt="Preview of changes"> |

| Restore point before applying | History and undo |
|---|---|
| <img src="assets/screens/en-restore-point.png" alt="Restore point options"> | <img src="assets/screens/en-history.png" alt="History"> |

| Network diagnostics | System maintenance (permanent, analyzed first) |
|---|---|
| <img src="assets/screens/en-network.png" alt="Network page"> | <img src="assets/screens/en-maintenance.png" alt="System maintenance"> |

<sub>Personal data (IP addresses, user paths) is masked in these screenshots.</sub>
</details>

## How optimizations work

1. **Choose** — tick individual items (or start from a profile). Each one lists its benefit, evidence, side effects, risk and compatibility with your PC.
2. **Preview** — Vialum reads the current values and shows exactly what will change.
3. **Protect** — it offers a Windows restore point (created through the official API and verified) and journals every original value.
4. **Apply & verify** — each change is checked after it's written. If one fails, that optimization is rolled back automatically.
5. **Undo anytime** — from History, item by item or by session.

Every optimization is a documented Windows setting or policy (or an official Windows tool such as `powercfg`, `DISM` or `compact` with fixed arguments). The full catalog with sources is shown inside the app.

## Safety and reversibility

- **Explicit consent.** Review, risks, restart needs and a final confirmation before any change. Machine-wide changes require administrator approval from Windows (UAC).
- **Restore point first.** Created and verified before applying; skipping it is your choice and is blocked for high-risk changes. Windows allows one restore point every 24 h by default — Vialum tells you when Windows didn't create a new one and lets you decide.
- **Exact undo.** The real original value is restored, not a guessed default. If another program changed the value in the meantime, Vialum shows the conflict instead of overwriting it.
- **Least privilege.** The interface runs unprivileged. A separate administrative component only accepts items from the built-in catalog — never commands, paths or values.
- **Never touched:** Microsoft Defender, Firewall, Windows Update, UAC, Secure Boot, TPM, BitLocker, VBS/HVCI, the page file and anti-cheat protections.
- **Permanent actions are separate.** The few that can't be undone (component store cleanup, Delivery Optimization cache) are analyzed first, labelled **Permanent** and need confirmation.

## Requirements

| | |
|---|---|
| System | Windows 11 (recommended) or Windows 10 version 2004 or later |
| Architecture | 64-bit (x64) |
| Runtime | None — the app is self-contained |
| Price | Free |

## Installation

<!-- latest-install:start -->
Current release: **v0.3.2** — [installer](https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum-Setup-0.3.2.exe) · [portable](https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum.exe) · [SHA256SUMS.txt](https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/SHA256SUMS.txt)
<!-- latest-install:end -->

1. Download **`Vialum-Setup-X.Y.Z.exe`** from the [latest release](https://github.com/yarlleyzin/vialum-downloads/releases/latest). Prefer not to install? Use the portable **`Vialum.exe`** from the same page.
2. Verify the download (see below).
3. Run the installer. Vialum isn't code-signed yet, so Windows SmartScreen may warn: choose **More info → Run anyway** only if the hash matches. The SHA-256 confirms the file is exactly the one published here (integrity); it does not prove who built it — that is what a code-signing certificate does, and Vialum doesn't have one yet.

**Updating:** Vialum checks for new versions (at most once a day, can be turned off in Settings) and can download and verify the new installer for you. Installing over an existing version keeps your settings and history.
**Uninstalling:** Windows Settings › Apps. The uninstaller asks before deleting your data, because the change journal is needed to undo optimizations.

## Verify integrity (SHA-256)

Every release publishes `SHA256SUMS.txt`. In PowerShell:

```powershell
Get-FileHash .\Vialum-Setup-X.Y.Z.exe -Algorithm SHA256
```

The hash must match the line for that file in `SHA256SUMS.txt`. Copies from other sites, repackaged or "cracked" builds are not official.

## FAQ

<details><summary><b>Will Vialum increase my FPS?</b></summary><br>
It depends on your game and PC, and Vialum doesn't promise numbers. It applies tweaks with documented effects, like Game Mode and optimizations for windowed games, and lets you measure before and after.
</details>
<details><summary><b>Can I undo everything?</b></summary><br>
Every optimization can be undone from History. The few maintenance actions that can't be undone live in a separate area, labelled Permanent, and ask for confirmation.
</details>
<details><summary><b>Does Vialum disable Microsoft Defender?</b></summary><br>
No, never. The System page shows Defender's status (read-only) and can open Windows Security if you want to change something yourself.
</details>
<details><summary><b>Is it safe with anti-cheat games (Valorant, FACEIT, EAC)?</b></summary><br>
Vialum doesn't touch drivers, anti-cheat services, VBS/HVCI or code integrity.
</details>
<details><summary><b>Does it collect any data?</b></summary><br>
No telemetry. Settings, profiles, measurements and the journal stay in <code>%LOCALAPPDATA%\Vialum</code>. It only goes online for the essential-programs list, the network test you start, and the update check.
</details>
<details><summary><b>Is Vialum open source?</b></summary><br>
No. Vialum is free, proprietary software. This repository distributes the official installers, documentation and support; the source code is private.
</details>

## Known limitations

- **Preview software.** Apply and undo are covered by automated tests against a simulated system; validation on virtual machines (Windows 11 23H2/24H2/25H2 and Windows 10 22H2) is still in progress. Keep the restore point Vialum offers.
- **Not code-signed.** SmartScreen may warn. Always verify the SHA-256.
- **No universal gains.** Some tweaks are preferences rather than speed-ups; each one explains its expected benefit and side effects.
- **Portable size:** the portable `Vialum.exe` is ~150 MB because it isn't internally compressed — this keeps memory use about 40% lower. The installer is ~46 MB.

## Report a bug

Open an [issue](https://github.com/yarlleyzin/vialum-downloads/issues/new/choose) with your Vialum version (Settings › Updates), Windows edition and build, and — if possible — the report exported from History. **Remove personal data before posting.** Security issues: please use private reporting (see [SECURITY.md](SECURITY.md)).

## Changelog

See [CHANGELOG.md](CHANGELOG.md) and the [release notes](https://github.com/yarlleyzin/vialum-downloads/releases).

## License and credits

**Vialum is free, proprietary software.** Copyright © 2026 Yarlley Lucas. All rights reserved.
You may install and use official releases; redistribution, modification and reverse engineering are not permitted. See [LICENSE](LICENSE) and the [third-party notices](THIRD-PARTY-NOTICES.md).

<p align="center">
  Created by <b>Yarlley Lucas</b> · developed with <b>Claude</b> (Anthropic) as co-developer<br>
  <sub>Built with .NET and WPF · The Vialum mark is a spirit level: a system in balance.</sub>
</p>
