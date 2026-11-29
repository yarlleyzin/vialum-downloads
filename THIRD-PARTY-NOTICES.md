# Third-party notices / Avisos de terceiros

Vialum is proprietary software (Copyright (C) 2026 Yarlley Lucas, all rights reserved). The third-party components below, included in the executable, keep their own licenses; their notices are reproduced here. All are MIT-licensed.

---

## Português

O Vialum é software proprietário: Copyright (C) 2026 Yarlley Lucas. Todos os direitos reservados (veja [LICENSE](LICENSE)).
Os componentes de terceiros abaixo, incluídos no executável, continuam sob suas próprias licenças, cujos avisos são reproduzidos aqui.

| Componente | Licença | Uso |
|---|---|---|
| .NET Runtime / WPF (Microsoft) | MIT | Plataforma do app (self-contained) |
| System.Management | MIT | Consultas WMI |
| System.ServiceProcess.ServiceController | MIT | Estado de serviços |
| System.Diagnostics.PerformanceCounter | MIT | Utilização de GPU |
| Microsoft.Windows.SDK.NET (CsWinRT projections) | MIT | PackageManager (aplicativos e winget) |

Todas são licenças MIT, que permitem uso em software proprietário desde que o aviso de copyright e o texto da licença abaixo acompanhem as cópias. Este arquivo é instalado junto com o Vialum (pasta do programa).

Usados só em desenvolvimento e não distribuídos: xUnit (Apache-2.0), Microsoft.NET.Test.Sdk (MIT), Pillow (MIT-CMU/HPND) para gerar os assets da marca, Inno Setup (licença Inno Setup, permissiva; veja abaixo) para gerar o instalador.

Fontes e ícones do sistema (Segoe UI Variable, Segoe Fluent Icons, Cascadia Mono) não são redistribuídos: o app usa as fontes já instaladas no Windows.

Programas da aba "Programas essenciais" não são redistribuídos: são baixados pelo winget dos fabricantes, sob as licenças de cada um.

## Texto da licença MIT (Microsoft / .NET Foundation)

```
The MIT License (MIT)

Copyright (c) .NET Foundation and Contributors

All rights reserved.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Inno Setup

O instalador é gerado com o Inno Setup (Copyright (C) Jordan Russell e Martijn Laan). A licença do Inno Setup permite o uso para qualquer fim, inclusive comercial, e não impõe licença ao programa instalado. Desde a versão 6.5 os autores pedem que usuários comerciais comprem uma licença comercial, mas isso não é obrigatório pela licença. O Vialum é distribuído gratuitamente.