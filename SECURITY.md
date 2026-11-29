# Security

**English** · [Português](#português)

## Reporting a vulnerability

Please use this repository's **private vulnerability reporting** (Security tab › *Report a vulnerability*). Don't open public issues for exploitable problems.

## Verify what you download

Only download Vialum from this repository's [releases](https://github.com/yarlleyzin/vialum-downloads/releases) or the [official website](https://yarlleyzin.github.io/vialum-downloads/). Every release publishes `SHA256SUMS.txt`:

```powershell
Get-FileHash .\Vialum-Setup-X.Y.Z.exe -Algorithm SHA256
```

Repackaged or "cracked" copies are not official and may contain malware. The in-app updater downloads only from this repository's latest release and verifies the SHA-256 before opening the installer.

## Vialum's commitments

- Never disables Microsoft Defender, Firewall, Windows Update, UAC, Secure Boot, TPM, BitLocker, VBS/HVCI or anti-cheat protections.
- The interface runs without admin rights; the administrative component only accepts items from the built-in catalog.
- Original values are saved before each change, results are verified, and undo is exact.
- No telemetry.

---

## Português

**Reportar uma vulnerabilidade:** use o **reporte privado de vulnerabilidades** deste repositório (aba Security › *Report a vulnerability*). Não abra issue pública para falhas exploráveis.

**Confira o que você baixa:** baixe o Vialum só pelas [versões deste repositório](https://github.com/yarlleyzin/vialum-downloads/releases) ou pelo [site oficial](https://yarlleyzin.github.io/vialum-downloads/pt-br/) e confira o SHA-256 com o `SHA256SUMS.txt` publicado em cada versão. Cópias reempacotadas ou "crackeadas" não são oficiais. A atualização dentro do app só baixa da versão mais recente deste repositório e confere o SHA-256 antes de abrir o instalador.

**Compromissos:** nunca desativa Defender, Firewall, Windows Update, UAC, Secure Boot, TPM, BitLocker, VBS/HVCI ou proteções de anti-cheat; interface sem privilégios; backup antes de cada alteração, verificação e desfazer exato; sem telemetria.