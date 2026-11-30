<p align="center">
  <img src="assets/cover-pt.png" alt="Vialum — Otimize o Windows. Com controle." width="100%">
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Português (Brasil)</b>
</p>

<p align="center">
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases"><img alt="Versão mais recente" src="https://img.shields.io/github/v/release/yarlleyzin/vialum-downloads?include_prereleases&label=vers%C3%A3o&color=C6F35B&labelColor=0B1A1D&style=for-the-badge"></a>
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/yarlleyzin/vialum-downloads/total?label=downloads&color=58D6A8&labelColor=0B1A1D&style=for-the-badge"></a>
  <img alt="Windows 10 e 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-8DBDFF?labelColor=0B1A1D&style=for-the-badge&logo=windows11&logoColor=white">
  <img alt="Idiomas" src="https://img.shields.io/badge/idiomas-PT--BR%20%7C%20EN-C6F35B?labelColor=0B1A1D&style=for-the-badge">
  <img alt="Telemetria" src="https://img.shields.io/badge/telemetria-nenhuma-58D6A8?labelColor=0B1A1D&style=for-the-badge">
</p>

<p align="center">
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases/latest"><b>⬇ Baixar o Vialum</b></a>
  &nbsp;·&nbsp; <a href="https://yarlleyzin.github.io/vialum-downloads/pt-br/">Site</a>
  &nbsp;·&nbsp; <a href="#funcionalidades">Funcionalidades</a>
  &nbsp;·&nbsp; <a href="#instalação">Instalação</a>
  &nbsp;·&nbsp; <a href="#segurança-e-reversão">Segurança</a>
  &nbsp;·&nbsp; <a href="#perguntas-frequentes">Dúvidas</a>
</p>


<!-- latest:start -->
<p align="center"><b>Versão mais recente: <a href="https://github.com/yarlleyzin/vialum-downloads/releases/tag/v0.3.2">v0.3.2</a></b><br>
<a href="https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum-Setup-0.3.2.exe">⬇ Instalador (Vialum-Setup-0.3.2.exe)</a> · <a href="https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum.exe">⬇ Portátil (Vialum.exe)</a> · <a href="https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/SHA256SUMS.txt">SHA256SUMS.txt</a></p>
<!-- latest:end -->

---

O **Vialum** é um otimizador para Windows 11 e 10 construído sobre uma regra: **nada muda sem você ver antes.** Cada ajuste mostra o que altera, por quê, a evidência, os riscos e como desfazer. O valor original é guardado antes de qualquer gravação, e o desfazer restaura exatamente o que estava lá.

Sem promessas de "+50% de FPS", sem "limpadores de registro" e com a segurança do Windows ligada.

<p align="center"><a href="https://yarlleyzin.github.io/vialum-downloads/pt-br/#video-title">▶ Assista ao vídeo de 55 segundos</a></p> alt="Seleção de otimizações, simulação das alterações, escolha do ponto de restauração e histórico" width="88%"></p>

## Por que o Vialum

| | |
|---|---|
| 🔍 **Transparente** | A simulação lê o estado real do seu PC e lista cada chave com valor atual → novo valor, efeitos colaterais e fonte oficial. |
| ↩️ **Reversível** | Cada alteração é registrada antes de acontecer e verificada depois. Desfaça um item ou a sessão inteira, restaurando o valor original real. |
| 🛡️ **Seguro por design** | Ponto de restauração do Windows verificado antes; a interface roda sem administrador; Defender, Firewall, Windows Update, UAC e proteções de anti-cheat nunca são tocados. |
| 📏 **Honesto** | As medições separam melhoria real de ruído. Ajustes sem evidência ficam de fora de propósito — e o app explica por quê. |

## Funcionalidades

| Área | O que você tem |
|---|---|
| **Otimizações** | 37 ajustes documentados em desempenho, jogos, rede, armazenamento, privacidade, interface e IA, cada um com risco, evidência, compatibilidade, necessidade de administrador e de reinício. Perfis marcam itens para revisão — nunca aplicam nada. |
| **Simulação** | Mostra tudo o que mudaria no seu PC, lendo o sistema em tempo real. Nada é gravado. |
| **Jogos** | Modo de Jogo, agendamento de GPU acelerado por hardware, otimizações para jogos em janela, gravação em segundo plano, precisão do ponteiro. Sem promessas de FPS. |
| **Planos de energia** | Alto desempenho ou Desempenho Máximo em desktops, com desfazer exato para o plano anterior. Não oferecido em notebooks nem em PCs com Modern Standby, onde o Windows só suporta o Equilibrado. |
| **Rede** | Latência, oscilação (jitter) e perda até o roteador e a internet; tempo de resposta do seu DNS comparado com Cloudflare, Google e Quad9; políticas documentadas para as atualizações não saturarem o upload. |
| **Armazenamento e limpeza** | Sensor de Armazenamento, hibernação, armazenamento reservado e CompactOS (todos reversíveis); limpeza com prévia de tamanho; manutenção do sistema marcada como **Permanente**. |
| **Programas essenciais** | Brave, Steam, 7-Zip, WinRAR, qBittorrent, Discord, VLC, Radmin VPN, todos os Visual C++ 2005–2022, DirectX e .NET — pela fonte oficial do winget, com verificação de hash. |
| **Inicialização e aplicativos** | Liga e desliga programas de inicialização do mesmo jeito que o Gerenciador de Tarefas; remove apps da Store de forma seletiva, com Store, Xbox/Game Pass e componentes de segurança protegidos. |
| **Medições** | CPU e memória em repouso antes/depois, com análise de ruído: melhoria comprovada, dentro da margem, inconclusivo ou regressão. |
| **Histórico** | Diário à prova de adulteração, desfazer por item ou sessão, detecção de alterações feitas por outros programas, relatório exportável. |
| **Sistema** | Estado de Secure Boot, TPM, VBS/HVCI, BitLocker, UAC e Microsoft Defender — somente leitura. |
| **Idiomas e atualizações** | Português do Brasil e inglês completos, detectados pelo Windows e trocáveis na hora. Verificação de atualizações com conferência de SHA-256. |

<details>
<summary><b>📸 Telas</b></summary>
<br>

| Detalhes da otimização | Simulação das alterações |
|---|---|
| <img src="assets/screens/pt-details.png" alt="Detalhes da otimização"> | <img src="assets/screens/pt-simulate.png" alt="Simulação"> |

| Ponto de restauração antes de aplicar | Histórico e desfazer |
|---|---|
| <img src="assets/screens/pt-restore-point.png" alt="Ponto de restauração"> | <img src="assets/screens/pt-history.png" alt="Histórico"> |

| Diagnóstico de rede | Manutenção do sistema (permanente, com análise) |
|---|---|
| <img src="assets/screens/pt-network.png" alt="Rede"> | <img src="assets/screens/pt-maintenance.png" alt="Manutenção do sistema"> |

<sub>Dados pessoais (endereços IP, caminhos do usuário) estão ocultos nestas telas.</sub>
</details>

## Como as otimizações funcionam

1. **Escolha** — marque itens individuais (ou parta de um perfil). Cada um mostra benefício, evidência, efeitos colaterais, risco e compatibilidade com o seu PC.
2. **Simule** — o Vialum lê os valores atuais e mostra exatamente o que vai mudar.
3. **Proteja** — ele oferece um ponto de restauração do Windows (criado pela API oficial e verificado) e registra cada valor original.
4. **Aplique e verifique** — cada alteração é conferida depois de gravada. Se uma falhar, aquela otimização é desfeita automaticamente.
5. **Desfaça quando quiser** — pelo Histórico, por item ou por sessão.

Toda otimização é uma configuração ou política documentada do Windows (ou uma ferramenta oficial como `powercfg`, `DISM` ou `compact`, com argumentos fixos). O catálogo completo, com fontes, aparece dentro do app.

## Segurança e reversão

- **Consentimento explícito.** Revisão, riscos, reinício e confirmação final antes de qualquer alteração. Mudanças no sistema pedem permissão de administrador ao Windows (UAC).
- **Ponto de restauração antes.** Criado e verificado antes de aplicar; pular é escolha sua e é bloqueado para alterações de risco alto. O Windows permite um ponto a cada 24 h por padrão — o Vialum avisa quando o Windows não criou um novo e deixa você decidir.
- **Desfazer exato.** O valor original real é restaurado, não um "padrão" presumido. Se outro programa mudou o valor nesse meio-tempo, o Vialum mostra o conflito em vez de sobrescrever.
- **Privilégio mínimo.** A interface roda sem privilégios. Um componente administrativo separado só aceita itens do catálogo embutido — nunca comandos, caminhos ou valores.
- **Nunca mexe em:** Microsoft Defender, Firewall, Windows Update, UAC, Secure Boot, TPM, BitLocker, VBS/HVCI, arquivo de paginação e proteções de anti-cheat.
- **Ações permanentes à parte.** As poucas que não podem ser desfeitas (limpeza do repositório de componentes, cache da Otimização de Entrega) são analisadas antes, marcadas como **Permanente** e pedem confirmação.

## Requisitos

| | |
|---|---|
| Sistema | Windows 11 (recomendado) ou Windows 10 versão 2004 ou superior |
| Arquitetura | 64 bits (x64) |
| Runtime | Nenhum — o app é autossuficiente |
| Preço | Gratuito |

## Instalação

<!-- latest-install:start -->
Versão atual: **v0.3.2** — [instalador](https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum-Setup-0.3.2.exe) · [portátil](https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/Vialum.exe) · [SHA256SUMS.txt](https://github.com/yarlleyzin/vialum-downloads/releases/download/v0.3.2/SHA256SUMS.txt)
<!-- latest-install:end -->

1. Baixe o **`Vialum-Setup-X.Y.Z.exe`** na [versão mais recente](https://github.com/yarlleyzin/vialum-downloads/releases/latest). Prefere não instalar? Use o **`Vialum.exe`** portátil da mesma página.
2. Confira o download (veja abaixo).
3. Execute o instalador. O Vialum ainda não tem assinatura digital, então o SmartScreen do Windows pode avisar: escolha **Mais informações → Executar assim mesmo** só se o hash conferir. O SHA-256 confirma que o arquivo é exatamente o publicado aqui (integridade); ele não prova quem o gerou — isso é papel de um certificado de assinatura de código, que o Vialum ainda não tem.

**Atualizar:** o Vialum verifica novas versões (no máximo uma vez por dia; dá para desligar em Configurações) e pode baixar e conferir o novo instalador para você. Instalar por cima mantém configurações e histórico.
**Desinstalar:** Configurações do Windows › Aplicativos. O desinstalador pergunta antes de apagar seus dados, porque o diário de alterações é necessário para desfazer otimizações.

## Verificar a integridade (SHA-256)

Toda versão publica o `SHA256SUMS.txt`. No PowerShell:

```powershell
Get-FileHash .\Vialum-Setup-X.Y.Z.exe -Algorithm SHA256
```

O hash precisa ser igual ao da linha desse arquivo no `SHA256SUMS.txt`. Cópias de outros sites, reempacotadas ou "crackeadas" não são oficiais.

## Perguntas frequentes

<details><summary><b>O Vialum vai aumentar meu FPS?</b></summary><br>
Depende do jogo e do PC, e o Vialum não promete números. Ele aplica ajustes com efeito documentado, como o Modo de Jogo e as otimizações para jogos em janela, e permite medir antes e depois.
</details>
<details><summary><b>Posso desfazer tudo?</b></summary><br>
Toda otimização pode ser desfeita no Histórico. As poucas ações de manutenção que não têm volta ficam em outra área, marcadas como Permanente, e pedem confirmação.
</details>
<details><summary><b>O Vialum desativa o Microsoft Defender?</b></summary><br>
Não, nunca. A página Sistema mostra o estado do Defender (somente leitura) e pode abrir a Segurança do Windows, se você quiser mudar algo por conta própria.
</details>
<details><summary><b>É seguro com jogos que usam anti-cheat (Valorant, FACEIT, EAC)?</b></summary><br>
O Vialum não mexe em drivers, serviços de anti-cheat, VBS/HVCI nem na integridade de código.
</details>
<details><summary><b>Ele coleta dados?</b></summary><br>
Sem telemetria. Configurações, perfis, medições e o diário ficam em <code>%LOCALAPPDATA%\Vialum</code>. Ele só acessa a internet para a lista de programas essenciais, o teste de rede que você inicia e a verificação de atualizações.
</details>
<details><summary><b>O Vialum é código aberto?</b></summary><br>
Não. O Vialum é software proprietário e gratuito. Este repositório distribui os instaladores oficiais, a documentação e o suporte; o código-fonte é privado.
</details>

## Limitações conhecidas

- **Software em prévia.** Aplicar e desfazer são cobertos por testes automatizados com um sistema simulado; a validação em máquinas virtuais (Windows 11 23H2/24H2/25H2 e Windows 10 22H2) ainda está em andamento. Mantenha o ponto de restauração que o Vialum oferece.
- **Sem assinatura digital.** O SmartScreen pode avisar. Sempre confira o SHA-256.
- **Sem ganhos universais.** Alguns ajustes são preferências, não aceleração; cada um explica o benefício esperado e os efeitos colaterais.
- **Tamanho do portátil:** o `Vialum.exe` portátil tem ~150 MB porque não é comprimido internamente — isso mantém o uso de memória cerca de 40% menor. O instalador tem ~46 MB.

## Relatar um problema

Abra uma [issue](https://github.com/yarlleyzin/vialum-downloads/issues/new/choose) com a versão do Vialum (Configurações › Atualizações), a edição e o build do Windows e, se possível, o relatório exportado pelo Histórico. **Remova dados pessoais antes de enviar.** Falhas de segurança: use o reporte privado (veja [SECURITY.md](SECURITY.md)).

## Novidades

Veja o [CHANGELOG.md](CHANGELOG.md) e as [notas de cada versão](https://github.com/yarlleyzin/vialum-downloads/releases).

## Licença e créditos

**O Vialum é software proprietário e gratuito.** Copyright © 2026 Yarlley Lucas. Todos os direitos reservados.
Você pode instalar e usar as versões oficiais; redistribuição, modificação e engenharia reversa não são permitidas. Veja a [LICENSE](LICENSE) e os [avisos de terceiros](THIRD-PARTY-NOTICES.md).

<p align="center">
  Criado por <b>Yarlley Lucas</b> · desenvolvido com o <b>Claude</b> (Anthropic) como codesenvolvedor<br>
  <sub>Feito com .NET e WPF · O símbolo do Vialum é um nível de bolha: um sistema em equilíbrio.</sub>
</p>
