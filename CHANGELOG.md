# Changelog

## 0.1.0 — prévia (2026-11-29)

Primeira versão pública.

### Destaques
- **Simulação antes de aplicar**: lê o estado real do PC e mostra cada alteração (atual → novo), riscos e fontes oficiais.
- **35 otimizações documentadas** em desempenho, gaming, rede, armazenamento, privacidade, interface e IA, todas reversíveis.
- **Histórico com desfazer exato** por item ou sessão, diário com hash encadeado e detecção de alterações externas.
- **Ponto de restauração** verificado antes de aplicar.
- **Rede**: teste de latência, jitter, perda e DNS; ajustes oficiais para o upload não saturar.
- **Armazenamento**: Sensor de Armazenamento, hibernação, armazenamento reservado e CompactOS.
- **Limpeza** com prévia e manutenção do sistema marcada como permanente.
- **Programas essenciais** via winget oficial, incluindo todos os Visual C++ 2005–2022.
- **Inicialização, Aplicativos, Medições e Sistema** (somente leitura para segurança).
- **Atualizações** dentro do app com verificação de SHA-256.
- Interface Liquid Glass com tema claro/escuro, Mica no Windows 11 e português/inglês.

### Observações
- Prévia: os fluxos de aplicar e desfazer foram testados com sistema simulado; recomenda-se criar o ponto de restauração oferecido pelo app.
- Executável sem assinatura digital: o SmartScreen pode avisar. Confira o SHA-256.