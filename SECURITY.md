# Segurança

## Reportar uma vulnerabilidade

Use o **reporte privado de vulnerabilidades** deste repositório (aba **Security › Report a vulnerability**). Não abra issue pública para falhas exploráveis. Respondemos assim que possível.

## Verifique o que você baixou

Baixe o Vialum **somente** pelas [versões deste repositório](../../releases). Cada versão publica `SHA256SUMS.txt`; confira antes de executar:

```powershell
Get-FileHash .\Vialum-Setup-X.Y.Z.exe -Algorithm SHA256
```

Cópias em outros sites, reempacotadas ou "crackeadas" não são oficiais e podem conter malware.

## Compromissos do Vialum

- Nunca desativa Defender, Firewall, Windows Update, UAC, Secure Boot, TPM, BitLocker, VBS/HVCI ou proteções de anti-cheat.
- A interface roda sem privilégios; o componente administrativo só aceita itens do catálogo embutido.
- Backup antes de cada alteração, verificação do resultado e desfazer exato.
- Sem telemetria. A atualização baixa só da release mais recente deste repositório e confere o SHA-256 antes de abrir o instalador.