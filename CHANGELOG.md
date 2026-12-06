# Changelog

**English** · [Português](#português)

## 0.4.0

### Added
- New **Storage** page: identifies NVMe/SATA SSDs and HDDs (health; temperature and wear with administrator rights), shows TRIM, scheduled optimization and disk power settings (read-only), and includes a live disk monitor with the processes reading and writing the most.
- **Steam download diagnosis**: names a disk, CPU or network bottleneck using fixed thresholds; a full write cache or thermal throttling is reported only when the data shows it.
- **Safe ReTrim** (never defragments) and a bounded **disk measurement** with before/after comparison. New reversible items: keep TRIM enabled and keep weekly drive optimization.

## 0.3.3

### Fixed
- **Temp file cleanup** was slow and left files behind: files are now handled in batches, with progress and a result counted from what actually left the disk.
- New option to **delete permanently** instead of using the Recycle Bin (which keeps using disk space until emptied).

## 0.3.2

### Changed
- About **40% less memory** at startup (241 → 145 MB on our test laptop) and ~10% faster launch; smaller installer (60 → 46 MB). The portable exe is larger (151 MB).
- Updater: the downloaded installer is locked and its SHA-256 re-checked right before it runs.

## 0.3.1

### Fixed
- The **Apps** page showed no apps ("Object reference not set to an instance of an object") since 0.2.0. Fixed, with a regression test.

## 0.3.0

### Added
- **Power plans:** use the High performance plan, or create and use Ultimate Performance (advanced). Both are reversible — undo returns to your exact previous plan and removes the copy Vialum created. Not offered on laptops or Modern Standby PCs.

### Fixed
- "Show incompatible" and the Settings switches now respond to screen readers and automation too.

## 0.2.0 — 2026-11-29

### Added
- **Full English and Brazilian Portuguese** interface, detected from the Windows display language on first run (English for other languages) and switchable live in Settings.
- **Storage** optimizations: Storage Sense, hibernation, reserved storage and CompactOS — all reversible.
- **Network:** limit background update downloads (documented Delivery Optimization policy).
- **System maintenance** in Cleanup: component store cleanup (without `/ResetBase`) and Delivery Optimization cache, analyzed first and labelled Permanent.
- **Installer** (Start menu shortcut, optional desktop shortcut, clean uninstall that asks before deleting your history).
- **In-app updates:** checks this repository's latest release at most once a day (can be turned off), downloads the installer and verifies its SHA-256 before running it.

### Changed
- Window buttons (minimize, maximize, close) are drawn by the app when Windows transparency effects are off.
- Optimization details can be opened with the keyboard and screen readers.

## 0.1.0 — preview (2026-11-29)

- First public version: preview before applying, 35 documented and reversible optimizations, history with exact undo, verified restore point, network diagnostics, storage and cleanup tools, essential programs through winget.

---

## Português

### 0.4.0
- Nova página **Armazenamento**: identifica SSDs NVMe/SATA e HDDs (saúde; temperatura e desgaste com administrador), mostra TRIM, otimização agendada e energia do disco (só leitura), e tem monitor de disco ao vivo com os processos que mais leem e gravam.
- **Diagnóstico de downloads da Steam**: aponta gargalo de disco, CPU ou rede por limiares fixos; cache de gravação cheio e limitação térmica só quando os dados mostram.
- **ReTrim seguro** (nunca desfragmenta) e **medição de disco** limitada com comparação antes/depois. Novos itens reversíveis: manter o TRIM ativado e a otimização semanal de unidades.

### 0.3.3
- **Limpeza de temporários** era lenta e deixava arquivos para trás: agora trabalha em lotes, mostra o progresso e conta o resultado pelo que realmente saiu do disco.
- Nova opção para **excluir permanentemente** em vez de mandar para a Lixeira (que continua ocupando espaço até ser esvaziada).

### 0.3.2
- Cerca de **40% menos memória** ao abrir (241 → 145 MB no notebook de teste) e abertura ~10% mais rápida; instalador menor (60 → 46 MB). O exe portátil ficou maior (151 MB).
- Atualizador: o instalador baixado é travado e o SHA-256 é conferido de novo logo antes de executar.

### 0.3.1
- A página **Aplicativos** não listava nenhum app desde a 0.2.0 (erro "Object reference not set to an instance of an object"). Corrigido, com teste de regressão.

### 0.3.0
- **Planos de energia:** usar o Alto desempenho, ou criar e usar o Desempenho Máximo (avançado), ambos com desfazer exato para o plano anterior. Não oferecidos em notebooks nem em PCs com Modern Standby.
- "Mostrar incompatíveis" e os interruptores de Configurações agora respondem também a leitores de tela.

### 0.2.0 — 29/11/2026
- **Interface completa em português do Brasil e inglês**, detectada pelo idioma do Windows na primeira execução e trocável na hora em Configurações.
- Otimizações de **armazenamento** (Sensor de Armazenamento, hibernação, armazenamento reservado, CompactOS) e de **rede** (limite para downloads de atualizações em segundo plano), todas reversíveis.
- **Manutenção do sistema** na Limpeza, com análise prévia e selo Permanente.
- **Instalador** com desinstalação limpa e **atualizações no app** com conferência de SHA-256.
- Botões da janela desenhados pelo app quando a transparência do Windows está desligada; detalhes das otimizações acessíveis por teclado e leitor de tela.

### 0.1.0 — prévia (29/11/2026)
- Primeira versão pública: simulação antes de aplicar, 35 otimizações documentadas e reversíveis, histórico com desfazer exato, ponto de restauração verificado, diagnóstico de rede, armazenamento e limpeza, programas essenciais via winget.