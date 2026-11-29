<p align="center">
  <img src="assets/cover.png" alt="Vialum — otimizador do Windows transparente e reversível" width="100%">
</p>

<p align="center">
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases/latest"><img alt="Versão" src="https://img.shields.io/github/v/release/yarlleyzin/vialum-downloads?include_prereleases&label=vers%C3%A3o&color=C6F35B&labelColor=0B1A1D&style=for-the-badge"></a>
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/yarlleyzin/vialum-downloads/total?label=downloads&color=58D6A8&labelColor=0B1A1D&style=for-the-badge"></a>
  <img alt="Windows 10 e 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-8DBDFF?labelColor=0B1A1D&style=for-the-badge&logo=windows11&logoColor=white">
  <img alt="Sem telemetria" src="https://img.shields.io/badge/telemetria-zero-C6F35B?labelColor=0B1A1D&style=for-the-badge">
</p>

<p align="center">
  <a href="https://github.com/yarlleyzin/vialum-downloads/releases/latest"><b>⬇ Baixar o Vialum</b></a>
  &nbsp;·&nbsp; <a href="#-funcionalidades">Funcionalidades</a>
  &nbsp;·&nbsp; <a href="#-instalação">Instalação</a>
  &nbsp;·&nbsp; <a href="#-segurança-em-primeiro-lugar">Segurança</a>
  &nbsp;·&nbsp; <a href="#-perguntas-frequentes">FAQ</a>
</p>

---

**Vialum** é um otimizador para Windows 11 (e 10) feito com uma regra simples: **nada muda sem você ver antes**. Cada ajuste mostra o que será alterado, por que, qual a evidência, os riscos e como desfazer. O valor original é guardado antes de qualquer mudança, e o desfazer restaura exatamente o que estava lá.

Sem promessas de "+50% de FPS", sem "limpadores de registro", sem desativar a segurança do Windows.

<br>

## ✦ Por que o Vialum

<table>
<tr>
<td width="33%" valign="top">

### 🔍 Transparente
Antes de aplicar, a **simulação** lê o estado real do seu PC e mostra cada chave, valor atual → novo valor, efeitos colaterais e a fonte oficial.

</td>
<td width="33%" valign="top">

### ↩️ Reversível
Backup gravado **antes** de cada alteração, verificação do resultado e desfazer por item ou sessão inteira, restaurando o valor original real.

</td>
<td width="33%" valign="top">

### 🛡️ Seguro
Nunca desativa Defender, Firewall, Windows Update, UAC, BitLocker ou proteções de anti-cheat. Ponto de restauração antes de aplicar.

</td>
</tr>
</table>

<br>

## ✦ Funcionalidades

<p align="center"><img src="assets/screens/simulate.png" alt="Simulação das alterações" width="92%"></p>

| | |
|---|---|
| **⚡ Otimizações** | 35 ajustes documentados em desempenho, gaming, rede, armazenamento, privacidade, interface e IA. Cada um com risco, evidência, compatibilidade, necessidade de admin e reinício. |
| **🧪 Simulação** | Mostra exatamente o que mudaria no seu PC, lendo os valores atuais. Nada é alterado. |
| **🎮 Gaming** | Modo de Jogo, HAGS, otimizações para jogos em janela (menos input lag), gravação em segundo plano, aceleração do ponteiro. Sem promessas de FPS. |
| **🌐 Rede** | Teste de latência, oscilação (jitter) e perda até o roteador e a internet; comparação do seu DNS com Cloudflare, Google e Quad9; ajustes com política oficial para o upload não saturar. |
| **💾 Armazenamento** | Sensor de Armazenamento, hibernação, armazenamento reservado e CompactOS, cada um com ganho esperado, riscos e como desfazer. |
| **🧹 Limpeza** | Prévia do espaço antes de apagar; temporários vão para a Lixeira; manutenção do sistema (WinSxS, cache de atualizações) marcada como **permanente** e com análise antes. |
| **📦 Programas essenciais** | Brave, Steam, 7-Zip, WinRAR, qBittorrent, Discord, VLC, Radmin VPN, todos os Visual C++ 2005–2022, DirectX e .NET, via **winget oficial** com hash verificado. |
| **🚀 Inicialização** | Liga e desliga programas que iniciam com o Windows pelo mesmo mecanismo do Gerenciador de Tarefas; nada é excluído. |
| **🗂️ Aplicativos** | Remoção seletiva de apps da Store; Store, Xbox/Game Pass e componentes de segurança protegidos. |
| **📈 Medições** | Antes/depois com análise de ruído: melhoria comprovada, dentro da margem, inconclusivo ou regressão. |
| **🕘 Histórico** | Diário com hash encadeado, desfazer item ou sessão, detecção de alterações feitas por outros programas, exportação do relatório. |
| **🖥️ Sistema** | Secure Boot, TPM, VBS/HVCI, BitLocker, UAC e Microsoft Defender — somente leitura. |
| **🔄 Atualizações** | Avisa quando há versão nova, baixa o instalador oficial e confere o SHA-256 antes de instalar. |

<br>

<details>
<summary><b>📸 Mais telas</b></summary>
<br>

| Catálogo de otimizações | Armazenamento |
|---|---|
| <img src="assets/screens/opt-all.png" alt="Otimizações"> | <img src="assets/screens/opt-storage.png" alt="Armazenamento"> |

| Histórico e restauração | Configurações e atualizações |
|---|---|
| <img src="assets/screens/history.png" alt="Histórico"> | <img src="assets/screens/settings.png" alt="Configurações"> |

</details>

<br>

## ✦ Instalação

1. Baixe **`Vialum-Setup-X.Y.Z.exe`** na [página de versões](https://github.com/yarlleyzin/vialum-downloads/releases/latest).
   Prefere sem instalar? Use o **`Vialum.exe`** portátil da mesma página.
2. (Recomendado) Confira o SHA-256 com o `SHA256SUMS.txt` publicado junto:
   ```powershell
   Get-FileHash .\Vialum-Setup-X.Y.Z.exe -Algorithm SHA256
   ```
3. Execute o instalador. O executável ainda **não tem assinatura digital**, então o Windows SmartScreen pode avisar: clique em **Mais informações → Executar assim mesmo** se o hash conferir.

**Requisitos:** Windows 11 (recomendado) ou Windows 10 versão 2004+, 64 bits. Nenhum runtime extra é necessário.

**Atualizar:** o Vialum avisa quando há versão nova (Configurações › Atualizações). Instalar por cima mantém suas configurações e o histórico.

**Desinstalar:** Configurações do Windows › Aplicativos. O desinstalador pergunta antes de apagar o histórico, que é necessário para desfazer otimizações.

<br>

## ✦ Segurança em primeiro lugar

- A interface roda **sem privilégios**. Alterações de sistema passam por um componente administrativo que só aceita itens do catálogo embutido — nunca comandos ou caminhos arbitrários.
- **Nada é aplicado ao abrir o app ou ao marcar uma opção.** Tudo passa por revisão, simulação e confirmação.
- Ponto de restauração do Windows antes de aplicar (com verificação de que foi criado).
- Ações que não podem ser desfeitas são separadas e marcadas como **Permanente**.
- **Zero telemetria.** O Vialum só acessa a internet para: versões e ícones dos programas essenciais, o teste da página Rede (quando você inicia) e a verificação de atualizações (1x/dia, desativável).
- Ajustes sem evidência ficam de fora de propósito: desativar Nagle, "liberar 20% do QoS", desativar o arquivo de paginação, HPET, entre outros. O app explica o porquê.

Encontrou uma falha de segurança? Veja [SECURITY.md](SECURITY.md).

<br>

## ✦ Perguntas frequentes

<details>
<summary><b>O Vialum vai aumentar meu FPS?</b></summary>
<br>
Depende do jogo e do PC — e o Vialum não promete números. Ele aplica ajustes com efeito documentado (como o Modo de Jogo e as otimizações para jogos em janela) e tem uma página de medições para você comparar antes e depois com análise de ruído.
</details>

<details>
<summary><b>Posso desfazer tudo?</b></summary>
<br>
Sim. Cada otimização grava o valor original antes de mudar e pode ser desfeita no Histórico, por item ou pela sessão inteira. As poucas ações que não podem ser desfeitas (como limpar o repositório de componentes) ficam em outra área, marcadas como Permanente, e pedem confirmação.
</details>

<details>
<summary><b>Por que o Windows mostra um aviso do SmartScreen?</b></summary>
<br>
O executável ainda não tem certificado de assinatura de código, que é pago. O aviso aparece para qualquer programa novo sem assinatura. Confira o SHA-256 publicado na versão antes de executar.
</details>

<details>
<summary><b>O Vialum desativa o Defender?</b></summary>
<br>
Não, nunca. A página Sistema mostra o estado do Defender e abre a tela da Segurança do Windows se você quiser mudar algo por conta própria.
</details>

<details>
<summary><b>Funciona com jogos com anti-cheat (Valorant, FACEIT, EAC)?</b></summary>
<br>
Sim. O Vialum não toca em drivers, serviços de anti-cheat, VBS/HVCI ou integridade de código.
</details>

<details>
<summary><b>Onde ficam meus dados?</b></summary>
<br>
Só no seu PC, em <code>%LOCALAPPDATA%\Vialum</code>: configurações, perfis, medições e o histórico de alterações. Nada é enviado para lugar nenhum.
</details>

<br>

## ✦ Novidades

Veja o [CHANGELOG](CHANGELOG.md) e as [notas de cada versão](https://github.com/yarlleyzin/vialum-downloads/releases).

## ✦ Suporte

Encontrou um problema ou tem uma sugestão? Abra uma [issue](https://github.com/yarlleyzin/vialum-downloads/issues/new/choose). Inclua a versão do Vialum e do Windows e, se possível, o relatório exportado do Histórico (revise e remova dados pessoais antes).

<br>

## ✦ Licença e créditos

**Vialum é software proprietário e gratuito.** Copyright © 2026 Yarlley Lucas. Todos os direitos reservados.
Você pode instalar e usar as versões oficiais; não é permitido redistribuir, modificar ou fazer engenharia reversa. Veja a [LICENSE](LICENSE) e os [avisos de terceiros](THIRD-PARTY-NOTICES.md).

Este repositório contém **apenas os instaladores oficiais**, a documentação e o suporte. O código-fonte é privado.

<p align="center">
  Criado por <b>Yarlley Lucas</b> · desenvolvido em parceria com <b>Claude</b> (Anthropic)<br>
  <sub>Construído com .NET e WPF · Identidade visual Vialum: o nível de bolha, um sistema em equilíbrio.</sub>
</p>
