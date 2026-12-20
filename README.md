<p align="center">
  <img src="docs/images/gif/comel-mesa.gif" alt="COMEL: a caixa impressa em 3D ligada a um monitor VGA de 11,6 polegadas, com o BASIC do Commodore 64 na tela" width="92%">
</p>

<h1 align="center">COMEL</h1>

<p align="center">
  <b>Um Commodore 64 de verdade, rodando num Raspberry Pi Pico.</b><br>
  BASIC V2 · monitor VGA · teclado USB · som do SID · microSD · joystick arcade · porta para a rede
</p>

<p align="center">
  <img alt="KiCad 7" src="https://img.shields.io/badge/KiCad-7.0-314cb0?logo=kicad&logoColor=white">
  <img alt="DRC" src="https://img.shields.io/badge/DRC-0%20viola%C3%A7%C3%B5es-1baf7a">
  <img alt="Netlist" src="https://img.shields.io/badge/netlist-verificado-1baf7a">
  <img alt="RP2350" src="https://img.shields.io/badge/Pico%202-RP2350-c51a4a?logo=raspberrypi&logoColor=white">
  <img alt="RP2040" src="https://img.shields.io/badge/Pico-RP2040-c51a4a?logo=raspberrypi&logoColor=white">
  <img alt="PTH" src="https://img.shields.io/badge/placa-PTH%20para%20soldar%20em%20casa-1baf7a">
  <img alt="Impressão 3D" src="https://img.shields.io/badge/caixa-impressa%20em%203D-d6ac48">
  <img alt="Testado na placa" src="https://img.shields.io/badge/testado%20na%20placa-RP2040%20%C2%B7%20VGA%20%C2%B7%20USB-1baf7a">
  <img alt="Licença" src="https://img.shields.io/badge/licen%C3%A7a-GPL--3.0-d6ac48">
</p>

<p align="center">
  <a href="https://aragonxpd154.github.io/comel-computer/"><img alt="Abrir o visualizador 3D" src="https://img.shields.io/badge/%F0%9F%A7%8A%20abrir%20o%20visualizador%203D-0e1411?style=for-the-badge"></a>
  <a href="https://loja.uiclap.com/titulo/ua233093"><img alt="Comprar o livro impresso" src="https://img.shields.io/badge/%F0%9F%9B%92%20comprar%20o%20livro-d6ac48?style=for-the-badge"></a>
  <a href="https://heyzine.com/flip-book/0d52b7bbd3.html"><img alt="Ler o livro online" src="https://img.shields.io/badge/%F0%9F%93%96%20ler%20online-314cb0?style=for-the-badge"></a>
</p>

---

## Sumário

| Para conhecer | Para construir | Para ir além |
|---|---|---|
| [O COMEL em 1 minuto](#o-comel-em-1-minuto) | [COMEL PTH, a placa para soldar em casa](#comel-pth---a-placa-para-soldar-em-casa) | [COMEL SMD, a versão compacta](#comel-smd---a-versão-compacta) |
| [Veja a montagem](#veja-a-montagem) · [Testada na bancada](#testada-na-bancada) | [Caixa impressa em 3D e monitor](#caixa-impressa-em-3d-e-monitor) | [TSDA 4011R1, a porta para a rede](#tsda-4011r1---a-porta-para-a-rede) |
| [Como funciona por dentro](#como-funciona-por-dentro) | [Joystick arcade e COMEL JOY](#joystick-arcade-e-comel-joy) | [Pipeline reprodutível](#pipeline-reprodutível) |
| [O livro](#o-livro) | [Guia passo a passo](#guia-passo-a-passo) | [Limitações](#limitações-e-pontos-a-confirmar) · [Referências](#referências) |

---

## O COMEL em 1 minuto

O **COMEL** recria um **Commodore 64**, o modelo de computador mais vendido da história, numa placa de circuito que qualquer um
pode fabricar e soldar. Um **Raspberry Pi Pico 2** (ou o Pico original) emula o processador 6510, o chip de vídeo
VIC-II, o chip de som SID e os CIAs. A imagem sai num **monitor VGA comum**, o teclado é **USB**, os programas ficam
num **cartão microSD** e o joystick é o do padrão **Atari/C64** (DB9).

Liga, aparece o `READY.` e você está no BASIC V2 de 1982.

| | O que é | Onde está |
|:---:|---|---|
| 🟩 | **COMEL PTH** - a placa principal, **só com furo passante** e peças fáceis de achar no Brasil. Saída VGA, uma fonte de 12 V, montagem em **10 etapas testáveis**. 160 × 100 mm | [`docs/comel-pth.md`](docs/comel-pth.md) |
| 📦 | **Caixa impressa em 3D** - 166,8 × 132,3 × 37 mm, imprime **sem suporte** numa mesa de 220 × 220 mm | [`case/impressao-3d`](case/impressao-3d) |
| 🕹️ | **Joystick arcade** impresso + placa **COMEL JOY** (72 × 32 mm) com DB9 | [`docs/comel-joy.md`](docs/comel-joy.md) |
| 💾 | **Firmware pronto** para gravar: [`comel.uf2`](firmware/bin/comel.uf2) (Pico 2) e [`comel-rp2040.uf2`](firmware/bin/comel-rp2040.uf2) (Pico) | [`firmware`](firmware) |
| 🟦 | **COMEL SMD** - a mesma máquina em 132 × 64 mm, pronta para a montagem SMT da JLCPCB | [`hardware/comel`](hardware/comel) |
| 🏭 | Gerbers, furação, BOM, lista de compras, pick-and-place, STEP e PDFs de cada placa | `hardware/*/fab` |
| 🧊 | Visualizador 3D interativo, com as placas, a caixa, o monitor e o joystick | [abrir](https://aragonxpd154.github.io/comel-computer/) |
| 📖 | **Livro do projeto**, do primeiro cálculo ao `READY.` na tela | [impresso](https://loja.uiclap.com/titulo/ua233093) · [online](https://heyzine.com/flip-book/0d52b7bbd3.html) |

---

## Veja a montagem

<p align="center">
  <img src="docs/images/gif/comel-pth-montagem.gif" alt="Animação da montagem: a placa entra na caixa, a tampa fecha, os cabos ligam e o monitor acende com o BASIC" width="92%">
</p>

A placa COMEL PTH desce nos 4 pinos da base, a tampa fecha com o pino do reset, entram o cabo VGA e a fonte de 12 V,
e o monitor acende no BASIC. Nada de tensão de rede dentro da caixa: a fonte fica do lado de fora.

---

## Testada na bancada

A primeira COMEL PTH montada já roda o C64 com um **Raspberry Pi Pico (RP2040)**: vídeo VGA 640 × 480 a 60 Hz num
monitor Samsung SyncMaster 743B e teclado USB ABNT2. O relatório completo, com as medidas, a linha do tempo e o que
ainda falta testar, está em [`docs/testes-bancada.md`](docs/testes-bancada.md).

<table>
<tr>
<td width="50%"><img src="docs/images/bancada/c64-rodando-rp2040.jpg" alt="COMEL PTH ligada a um monitor com o BASIC do C64 na tela"></td>
<td width="50%"><img src="docs/images/bancada/comel-pth-montada.jpg" alt="COMEL PTH montada, vista de cima, com o Pico e os LEDs de alimentação acesos"></td>
</tr>
<tr>
<td width="50%"><img src="docs/images/bancada/teste-vga-barras.jpg" alt="Barras coloridas do firmware de teste da VGA no monitor"></td>
<td width="50%"><img src="docs/images/bancada/comel-pth-na-caixa.jpg" alt="COMEL PTH dentro da caixa impressa em 3D"></td>
</tr>
</table>

| Teste | Resultado |
|---|---|
| Fonte de 12 V, 5 V e 3,3 V | ✅ |
| RP2040 a 252 MHz (núcleo a 1,20 V, flash a 63 MHz) | ✅ estável |
| VGA 640 × 480 a 60 Hz: barras coloridas e as 256 cores | ✅ |
| C64 com as Open ROMs: `READY.` e teclado USB | ✅ |
| BASIC completo (`POKE`, `PEEK`) | ⚠️ precisa das ROMs originais no microSD; as Open ROMs ainda são incompletas |

---

## Como funciona por dentro

```mermaid
flowchart LR
  FONTE["Fonte 12 V · 2 A<br/>plug P4"] --> PWR
  subgraph PTH["Placa COMEL PTH · 160 × 100 mm"]
    direction TB
    PWR["Entrada de 12 V<br/>1N5822 · polyfuse · TVS"] --> BUCK["LM2596T-5.0<br/>12 V para 5 V"]
    BUCK -- "5 V" --> PICO(("Pico 2 / Pico<br/>emulador do C64"))
    PICO --> DAC["DAC de resistores<br/>RGB332 · 256 cores"]
    KB["2 × USB-A<br/>host no PIO"] --- PICO
    SD["módulo microSD<br/>SPI"] --- PICO
    PICO --> AUD["SID por PWM<br/>filtro RC de 2 polos"]
    JOY["DB9 do joystick"] --> PICO
    PICO --- SER["serial TTL<br/>ou MAX3232"]
  end
  DAC -- "DB15 · 640 × 480 a 60 Hz" --> MON["Monitor VGA<br/>11,6 pol."]
  DAC -. "IDC 2×5, opcional" .-> LCD["Tela de 7 pol."]
  AUD --> SOM["Caixinha de som<br/>ou fone"]
  TEC["Teclado USB"] --> KB
  ARC["Joystick arcade<br/>COMEL JOY"] -- "cabo DB9" --> JOY
  SER -. "opcional" .-> TSDA["TSDA 4011R1<br/>Telnet pela rede"]
```

Cada bloco da placa resolve um problema do Commodore original. Em ordem, do processador até o pixel:

<details open>
<summary><b>1 · O cérebro: um Commodore inteiro dentro do Pico</b></summary>

<br>

O Pico 2 (RP2350) tem 2 núcleos ARM e 520 KB de RAM. O firmware divide o trabalho:

- **Núcleo 0** roda o 6510, o VIC-II e os 2 CIAs, uma linha de varredura por vez, a 50 Hz (C64 PAL).
- **Núcleo 1** roda o **reSID**, a emulação do chip de som, com saída de 16 bits.
- O clock vai a **252 MHz**: 10 × 25,2 MHz do pixel VGA e 21 × 12 MHz do USB, então vídeo e USB saem do mesmo
  relógio, sem tremer.

O programa inteiro é copiado para a RAM no boot (449 KB dos 520 KB). No Pico original (RP2040), o 6502 e o VIC-II
vão para a RAM e o resto roda da flash.

</details>

<details>
<summary><b>2 · Vídeo: 256 cores com 10 resistores</b></summary>

<br>

O VGA é analógico: cada cor (R, G, B) é uma tensão de **0 a 0,7 V** numa carga de **75 Ω**. O Pico só tem saídas
digitais de 3,3 V, então a placa usa um **DAC de resistores** em formato RGB332 (3 bits de vermelho, 3 de verde e 2
de azul = 256 cores):

| Cor | Resistores (bit mais forte → mais fraco) | Tensão com todos os bits em 1 |
|---|---|---|
| R e G | 499 Ω · 1 kΩ · 2 kΩ | 3,3 V × 75 / (285 + 75) ≈ **0,69 V** |
| B | 390 Ω · 820 Ω | 3,3 V × 75 / (264 + 75) ≈ **0,73 V** |

Os resistores dobram de valor a cada bit, então cada bit pesa o dobro do seguinte. HSYNC e VSYNC passam por 100 Ω.

Quem gera a imagem é o **PIO** do Pico: 3 máquinas de estado (HSYNC, VSYNC e cor) e 2 canais de DMA percorrem as
linhas do quadro. A CPU não participa da varredura. O quadro do C64 (320 × 240) é dobrado para 640 × 480 a 60 Hz.

</details>

<details>
<summary><b>3 · Teclado: 2 portas USB host feitas em software</b></summary>

<br>

O USB do próprio Pico fica livre para gravar o firmware. As 2 portas de teclado usam o **Pico-PIO-USB** com TinyUSB:
o PIO faz o papel de controlador USB full/low speed. USB 1 em GP4/GP5, USB 2 em GP2/GP3. O mapeamento é simbólico
(ABNT2 ou US): a tecla impressa vira a tecla do C64 que dá o mesmo caractere. Hub USB também funciona.

</details>

<details>
<summary><b>4 · Som: o SID por PWM e um filtro RC</b></summary>

<br>

O GP20 gera um **PWM de 10 bits a 246 kHz**. Um filtro RC de **2 polos (≈ 16 kHz)** tira a portadora e deixa só o
áudio, que passa por um capacitor de 10 µF (tira o nível DC) e vai para o jack P2. Ligue numa caixinha amplificada
ou num fone.

</details>

<details>
<summary><b>5 · Cartão, joystick e serial</b></summary>

<br>

- **microSD** no SPI0 (GP16-GP19) com FatFs. `LOAD"$",8` lista a pasta `/c64`; `LOAD` e `SAVE` gravam `.prg`.
- **Joystick** no DB9 padrão Atari/C64: as chaves fecham para o GND, com pull-ups internos e 1 kΩ de proteção em
  série. F10 troca a porta (2 ⇄ 1).
- **Serial** (GP0/GP1) até a TSDA 4011R1, em TTL 3,3 V direto ou em RS-232 pelo MAX3232, escolhido num jumper.

</details>

<details>
<summary><b>6 · Energia: uma fonte de 12 V, nada de rede elétrica na caixa</b></summary>

<br>

```text
fonte 12 V ── P4 ── chave LIGA ── F2 2 A ── 1N5822 ──┬── +12 V ── F3 1,1 A ── tela de 7" (opcional)
                                                    └── LM2596T-5.0 ── 33 µH ── +5 V (Pico, USB, microSD, TSDA)
```

- **1N5822** em série: fonte invertida não liga e não queima nada.
- **Polyfuses** (F1, F2, F3) abrem num curto e voltam sozinhos depois de esfriar.
- **TVS** P6KE15CA e P6KE6.8CA grampeiam surtos no 12 V e no 5 V.
- **LM2596T-5.0**: conversor chaveado de até 3 A, com cerca de 85 % de eficiência. O consumo normal fica abaixo de 1 A.

</details>

### Mapa de pinos do Pico

| GPIO | Função | GPIO | Função |
|---|---|---|---|
| GP0 / GP1 | UART0 TX / RX → TSDA | GP16-GP19 | microSD (MISO, CS, SCK, MOSI) |
| GP2 / GP3 | USB 2 D+ / D− | GP20 | áudio PWM (SID) |
| GP4 / GP5 | USB 1 D+ / D− | GP21 / GP22 | joystick cima / baixo |
| GP6-GP13 | VGA B0 B1 G0 G1 G2 R0 R1 R2 | GP26 / GP27 / GP28 | joystick esquerda / direita / tiro |
| GP14 / GP15 | VGA HSYNC / VSYNC | VSYS · 3V3 | 5 V pelo diodo · 3,3 V do Pico |

O mesmo mapa vale para as duas placas, para o Pico 2 e para o Pico, e está em [`firmware/pinagem.h`](firmware/pinagem.h).

---

## COMEL PTH - a placa para soldar em casa

<table>
<tr>
<td width="55%"><img src="docs/images/gif/comel-pth-placa-giro.gif" alt="Placa COMEL PTH girando em 3D"></td>
<td width="45%"><img src="docs/images/comel-pth-top.png" alt="Face de cima da COMEL PTH, renderizada a partir dos Gerbers"></td>
</tr>
<tr><td align="center"><sub>COMEL PTH em 3D, com os modelos STEP dos componentes</sub></td><td align="center"><sub>Face de cima, renderizada a partir dos Gerbers</sub></td></tr>
</table>

O mesmo Commodore, refeito **só com componentes de furo passante** que se acham em qualquer loja de eletrônica no
Brasil: resistores de 1/4 W, capacitores de disco e eletrolíticos, LEDs de 5 mm, 1N5819, P6KE, MAX3232 em DIP, USB-A
e DB9/DB15 de 90° e um módulo microSD comum. **O firmware é o mesmo da versão SMD.**

| Por que ela é boa para começar | |
|---|---|
| 🔧 **Solda com ferro comum** | nada de SMD; placa de 160 × 100 mm com espaço para as mãos |
| 🧪 **10 etapas testáveis** | energia, Pico, vídeo, teclado, som, microSD, joystick, tela, serial e caixa; cada etapa liga e é testada sozinha |
| 🛒 **Compra aos poucos** | [lista de compras por etapa](hardware/comel-pth/fab/comel-pth-lista-de-compras.csv), com coluna para marcar o que já tem |
| 🖥️ **VGA para monitor** | DB15 fêmea na traseira (J15); a tela de 7" no IDC 2×5 (J1) é opcional |
| 🔌 **Uma fonte só** | 12 V / 2 A com plug P4; os 5 V saem do LM2596 na placa |

<p align="center"><img src="docs/images/comel-pth-schematic.png" alt="Esquemático da COMEL PTH" width="100%"></p>
<p align="center"><sub>Esquemático: <a href="docs/images/comel-pth-schematic.svg">SVG vetorial</a> · <a href="hardware/comel-pth/fab/comel-pth-schematic.pdf">PDF</a> · desenho de montagem em <a href="hardware/comel-pth/fab/comel-pth-assembly.pdf">PDF</a></sub></p>

Guia completo, com compras, montagem e teste de cada etapa: **[`docs/comel-pth.md`](docs/comel-pth.md)**.

---

## Caixa impressa em 3D e monitor

<table>
<tr>
<td width="50%"><img src="docs/images/gif/comel-pth-caixa-giro.gif" alt="Caixa da COMEL PTH impressa em 3D, girando"></td>
<td width="50%"><img src="docs/images/impressao3d-caixa-3d.png" alt="Caixa aberta com a placa COMEL PTH dentro"></td>
</tr>
<tr><td align="center"><sub>A caixa fechada, de todos os lados</sub></td><td align="center"><sub>Aberta, com a placa presa nos 4 pinos</sub></td></tr>
</table>

Uma caixa compacta (**166,8 × 132,3 × 37 mm**) só para a placa, com a fonte de 12 V do lado de fora. Imprime **sem
suporte** numa mesa de 220 × 220 mm (Ender 3, Kobra e similares), de preferência em **PETG**.

| Lado | O que tem |
|---|---|
| **Traseira** | USB 1 e 2, joystick (DB9), **VGA** (DB15) e **12 V** (P4) |
| **Frente** | áudio (P2 de painel), LED **LIGADO** e chave **LIGA** |
| **Lateral** | USB do Pico (para gravar o firmware) e a fenda do microSD |
| **Tampa** | pino do **reset** e ventilação |

**Monitor:** qualquer monitor com entrada **VGA** que aceite 640 × 480 a 60 Hz. Um portátil de **11,6"** já basta e
fica do tamanho certo ao lado da caixa. Use um cabo VGA comum no DB15 de trás.

<p align="center"><img src="docs/images/comel-pth-mesa-3d-traseira.png" alt="Vista de trás: cabo VGA da caixa até o monitor e a fonte de 12 V" width="80%"></p>

STLs em [`case/impressao-3d/stl`](case/impressao-3d/stl). Configuração de impressão, ferragens e ordem de montagem em
[`case/impressao-3d/README.md`](case/impressao-3d/README.md). As peças são geradas da placa roteada: mudou a placa,
rode `make impressao3d` e os furos acompanham.

---

## Joystick arcade e COMEL JOY

<table>
<tr>
<td width="50%"><img src="docs/images/gif/joystick-giro.gif" alt="Joystick arcade impresso em 3D, girando"></td>
<td width="50%"><img src="docs/images/impressao3d-joystick-placa-3d.png" alt="Joystick aberto com a placa COMEL JOY presa no piso"></td>
</tr>
<tr><td align="center"><sub>Joystick arcade (200 × 125 × 59 mm)</sub></td><td align="center"><sub>Aberto, com a placa COMEL JOY</sub></td></tr>
</table>

Alavanca padrão **Sanwa JLF** e 2 botões de 30 mm. A placa **COMEL JOY** (72 × 32 mm, só furo passante) recebe os
fios da alavanca e dos botões em bornes e entrega tudo num **DB9 fêmea** na traseira. Até a COMEL vai um **cabo
extensor DB9 macho-fêmea reto**, sem solda no cabo.

| Pino do DB9 | 1 | 2 | 3 | 4 | 6 | 8 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Função | cima | baixo | esquerda | direita | tiro | GND |
| GPIO do Pico | GP21 | GP22 | GP26 | GP27 | GP28 | - |

Teste no BASIC (com as ROMs originais no cartão) com `PRINT PEEK(56320)`: 127 parado, 126 cima, 125 baixo, 123 esquerda, 119 direita, 111 tiro.
Guia completo: **[`docs/comel-joy.md`](docs/comel-joy.md)**.

---

## O livro

<table>
<tr>
<td width="30%"><a href="https://loja.uiclap.com/titulo/ua233093"><img src="docs/images/livro-capa.jpg" alt="Capa do livro COMEL - Construindo um Commodore 64 com Raspberry Pi Pico"></a></td>
<td>

### COMEL - Construindo um Commodore 64 com Raspberry Pi Pico

O projeto inteiro explicado em ordem, do primeiro cálculo ao `READY.` na tela: como o C64 funcionava, cada bloco do
circuito com as contas, o roteamento da placa, a compra das peças, a montagem etapa por etapa com os testes, o
firmware, a caixa impressa em 3D e o joystick.

- 116 páginas · 16 × 23 cm · edição 1.1 (2026)

<a href="https://loja.uiclap.com/titulo/ua233093"><img alt="Comprar o livro impresso na UICLAP" src="https://img.shields.io/badge/%F0%9F%9B%92%20comprar%20na%20UICLAP-d6ac48?style=for-the-badge"></a>
<a href="https://heyzine.com/flip-book/0d52b7bbd3.html"><img alt="Ler o livro online" src="https://img.shields.io/badge/%F0%9F%93%96%20ler%20online-314cb0?style=for-the-badge"></a>

</td>
</tr>
</table>

---

## Guia passo a passo

### 1 · Fabricar a placa

Envie [`comel-pth-gerbers.zip`](hardware/comel-pth/fab/comel-pth-gerbers.zip) para a JLCPCB, PCBWay ou um fabricante
nacional: **2 camadas, FR-4 1,6 mm, cobre 1 oz, HASL ou ENIG, sem montagem**. Para o joystick, junte o
[`comel-joy-gerbers.zip`](hardware/comel-joy/fab/comel-joy-gerbers.zip) no mesmo pedido.

### 2 · Comprar as peças

Siga a [lista de compras por etapa](hardware/comel-pth/fab/comel-pth-lista-de-compras.csv) (abre no Excel, LibreOffice
ou Google Planilhas). Dá para comprar só a etapa 1, montar, testar e seguir.

### 3 · Montar e testar

As 10 etapas, com o teste de cada uma, estão em [`docs/comel-pth.md`](docs/comel-pth.md#montagem-e-teste-etapa-por-etapa).
A regra de ouro: **sem o Pico encaixado**, ligue a fonte e meça **5 V** e **12 V** antes de tudo.

### 4 · Gravar o firmware

1. Segure o **BOOTSEL** do Pico e ligue o USB dele no computador.
2. Copie [`comel.uf2`](firmware/bin/comel.uf2) para o disco `RP2350` (Pico 2) ou
   [`comel-rp2040.uf2`](firmware/bin/comel-rp2040.uf2) para o disco `RPI-RP2` (Pico RP2040).
3. No microSD (FAT32), crie a pasta `/c64` e ponha os `.prg`. Com as ROMs originais (`basic.bin`, `kernal.bin`,
   `chargen.bin`) na mesma pasta, o C64 usa elas; sem elas, liga com as Open ROMs.
4. Ligue: o `READY.` aparece no monitor. **F9** lista o cartão, **F12** reinicia.

| Placa | Firmware | Observação |
|---|---|---|
| Pico 2 (RP2350) | [`comel.uf2`](firmware/bin/comel.uf2) | recomendado: 520 KB de RAM, folga grande |
| Pico (RP2040) | [`comel-rp2040.uf2`](firmware/bin/comel-rp2040.uf2) | o mais fácil de achar; som a 24 kHz |
| Pico W / Pico 2 W | o mesmo da versão sem W | o Wi-Fi fica desligado |

**Sem imagem?** Grave primeiro o firmware de teste da VGA, [`comel-teste-vga.uf2`](firmware/bin/comel-teste-vga.uf2)
(Pico 2) ou [`comel-teste-vga-rp2040.uf2`](firmware/bin/comel-teste-vga-rp2040.uf2) (Pico): ele mostra barras coloridas
e usa o LED do Pico para dizer se o problema está no Pico, na placa ou no monitor. Veja
[`docs/testes-bancada.md`](docs/testes-bancada.md#firmware-de-teste-da-vga).

Teclas, compilação e problemas comuns: [`firmware/README.md`](firmware/README.md) e [`docs/pico-rp2040.md`](docs/pico-rp2040.md).

### 5 · Imprimir a caixa e fechar

Imprima a base, a tampa e o pino do reset ([`case/impressao-3d/stl`](case/impressao-3d/stl)), prenda a placa com
4 parafusos M3 × 6, ligue os fios da frente (áudio no J6, LED no J14, chave no JP2) e feche a tampa com 4 M3 × 10.

### 6 · Primeiro programa

```basic
10 PRINT "COMEL ";
20 GOTO 10
RUN
```

---

## COMEL SMD - a versão compacta

<table>
<tr>
<td width="50%"><img src="docs/images/comel-3d.png" alt="Placa COMEL SMD em 3D"></td>
<td width="50%"><img src="docs/images/comel-top.png" alt="Face de cima da COMEL SMD"></td>
</tr>
<tr><td align="center"><sub>COMEL SMD em 3D</sub></td><td align="center"><sub>Face de cima, renderizada a partir dos Gerbers</sub></td></tr>
</table>

O mesmo circuito em **132 × 64 mm**, com componentes SMD na face de cima, pensado para a **montagem SMT da JLCPCB**.
O lado esquerdo é o Commodore; o lado direito é a entrada de uma fonte Mean Well RD-35A (5 V / 12 V) com TVS, polyfuse
e LED por trilho. USB-A duplo empilhado com USBLC6 contra ESD e soquete microSD na placa.

<details>
<summary><b>Blocos, conectores e regras da placa SMD</b></summary>

<br>

| Bloco | Componentes | Como funciona |
|---|---|---|
| Processador | U1 Pico 2 em 2 barras fêmea | RP2350 roda o emulador do C64; o USB do Pico fica livre para gravar o firmware |
| Vídeo | R1-R10, J1 | DAC de resistores RGB332: R/G 499 Ω · 1 kΩ · 2 kΩ, B 390 Ω · 820 Ω → 0,7 V em 75 Ω. Sincronismos com 100 Ω |
| Teclado USB | J2, R11-R14, U3, F1, C17 | USB-A duplo empilhado, host pelo PIO. 27 Ω nas linhas de dados, USBLC6-4SC6 contra ESD, polyfuse de 1 A e 47 µF no VBUS |
| Cartão | J5, R15-R19, C6 | microSD em SPI0 com pull-ups de 10 kΩ |
| Áudio | R20-R22, C7-C9, J6 | PWM do GP20 → filtro RC de 2 polos (≈ 16 kHz) → 10 µF → jack P2 |
| Joystick | R23-R27, J7 | DB9 macho Atari/C64; chaves para o GND, pull-ups internos, 1 kΩ de proteção |
| Serial até a TSDA | J3, JP1 · U2, C1-C5, J4 | TTL 3,3 V direto ou RS-232 pelo MAX3232, escolhido no jumper de solda |
| Pico · reset | D1, C10-C12, R28, D2, SW1 | +5 V → SS34 → VSYS (o USB do Pico continua isolado). SW1 é o reset |
| Entrada da fonte | J10 | borne de 4 vias: 1 +5 V · 2 COM · 3 +12 V · 4 COM |
| Trilho 5 V | F2 2 A, D3 SMBJ5.0CA, C13 220 µF, C14, R29/D5 | polyfuse, TVS e LED de 5 V |
| Trilho 12 V | F3 1 A, D4 SMBJ12CA, C15 100 µF, C16, R30/D6 | só a tela de 7" usa o 12 V |
| Saídas de energia | J11-J14 | JST-XH 2: TSDA 5 V · tela 12 V · auxiliar 5 V · LED da frente |

| Característica | Valor |
|---|---|
| Dimensões | 132 × 64 mm, cantos com raio de 2,5 mm, 4 furos M3 aterrados |
| Camadas | 2 · FR-4 1,6 mm · cobre 1 oz · ENIG |
| Montagem | SMD só na face de cima (0805 / 1206 / 1812 / SOT-23 / SOT-23-6 / SMA / SMB / SOIC-16), THT nos conectores |
| Regras | trilha/isolação 0,25 / 0,2 mm · via 0,6 / 0,3 mm · borda 0,4 mm |
| Classes | `Power` 0,8 mm (GND, +5V, +12V, VSYS, +3V3) · `Medium` 0,5 mm (VBUS das USB) |
| Roteamento | Freerouting + planos de GND nas duas faces com alívio térmico |

Para a JLCPCB: [`comel-jlcpcb-bom.csv`](hardware/comel/fab/comel-jlcpcb-bom.csv) (BOM) e
[`comel-jlcpcb-cpl.csv`](hardware/comel/fab/comel-jlcpcb-cpl.csv) (CPL). Ficam de fora o Pico 2 (vai encaixado), os
pontos de teste, o jumper de solda e as peças da RS-232 opcional.

<p align="center"><img src="docs/images/comel-schematic.png" alt="Esquemático da placa COMEL SMD" width="100%"></p>
<p align="center"><sub>Esquemático em blocos funcionais - <a href="docs/images/comel-schematic.svg">SVG</a> · <a href="hardware/comel/fab/comel-schematic.pdf">PDF</a></sub></p>

</details>

---

## Lista de materiais

| Placa | Posições | Arquivos |
|---|:---:|---|
| COMEL PTH | 85 | [BOM](hardware/comel-pth/fab/comel-pth-bom.csv) · [por referência](hardware/comel-pth/fab/comel-pth-parts.csv) · [**lista de compras por etapa**](hardware/comel-pth/fab/comel-pth-lista-de-compras.csv) |
| COMEL JOY | 7 | [BOM](hardware/comel-joy/fab/comel-joy-bom.csv) · [por referência](hardware/comel-joy/fab/comel-joy-parts.csv) · [compras e montagem](docs/comel-joy.md#compras) |
| COMEL SMD | 85 | [BOM](hardware/comel/fab/comel-bom.csv) · [por referência](hardware/comel/fab/comel-parts.csv) · [pick-and-place](hardware/comel/fab/comel-pos.csv) |

Fora das placas: Raspberry Pi Pico 2 (ou Pico) + 2 barras fêmea 1×20 · fonte 12 V / 2 A com plug P4 · monitor VGA e
cabo VGA · teclado USB · módulo microSD SPI e cartão · jack P2 de painel · chave gangorra KCD1 · LED de 5 mm · caixa
impressa e parafusos M3 autoatarraxantes · joystick (o arcade impresso ou um Atari/C64).

---

## TSDA 4011R1 - a porta para a rede

| Foto | Reconstrução 3D |
|:---:|:---:|
| <img src="docs/images/original/tsda-4011r1-frente-2.jpg" width="380"> | Abrir [`docs/3d/tsda-4011r1.html`](docs/3d/tsda-4011r1.html) |

A **TSDA 4011R1** é uma placa de comunicação com um **Digi Connect ME**, que coloca uma porta serial na rede. Ligada à
serial da COMEL (J3 em TTL ou J4 em RS-232), ela vira o "modem" do Commodore: um Telnet no IP da TSDA conversa com o
programa BASIC, como uma BBS dos anos 80. É opcional; a COMEL funciona sem ela.

Digi Connect ME (Ethernet ⇄ serial TTL) → MAX3243C (TTL ⇄ RS-232) → DB9 e header CN3, com regulador TPS7333 no verso
e um relé Axicom P2 de contato seco. Engenharia reversa completa em [`docs/tsda-4011r1.md`](docs/tsda-4011r1.md).

---

## Pipeline reprodutível

Nada aqui foi desenhado à mão no KiCad: **um arquivo Python descreve os circuitos** e o resto é gerado. Mudou um
componente, rode de novo e saem esquemático, placa roteada, arquivos de fábrica, imagens, GIFs e a caixa 3D.

```mermaid
flowchart LR
  D["designs.py<br/>circuito"] --> S["esquemático<br/>KiCad"]
  L["pcb_layouts.py<br/>posições"] --> P["placa roteada<br/>Freerouting + DRC"]
  S --> P --> F["fab: Gerbers, BOM,<br/>STEP, PDFs"]
  P --> R["texturas, 3D,<br/>imagens e GIFs"]
  P --> C["caixa e joystick<br/>STL"]
  R --> V["visualizador 3D"]
```

```bash
git clone https://github.com/aragonxpd154/comel-computer.git
cd comel-computer
make setup        # apt (KiCad 7, Java), pip, Freerouting, three.js
make check        # netlist = designs.py e DRC 0 nas 3 placas
make all          # pipeline completo
make help         # lista todos os alvos
```

```text
✓ comel: 68 redes / 241 conexões idênticas ao designs.py
✓ comel.kicad_pcb: DRC 0 violações, 0 não conectados
✓ comel-pth: 69 redes / 244 conexões idênticas ao designs.py
✓ comel-pth.kicad_pcb: DRC 0 violações, 0 não conectados
✓ comel-joy: 6 redes / 16 conexões idênticas ao designs.py
✓ comel-joy.kicad_pcb: DRC 0 violações, 0 não conectados
```

| Comando | O que faz |
|---|---|
| `make sch` | esquemáticos + verificação do netlist |
| `make pcb` | posiciona, roteia e roda o DRC |
| `make fab` | Gerbers, BOM, STEP, PDFs e a lista de compras |
| `make render` | texturas, 3D, imagens, GIFs e o visualizador |
| `make impressao3d` | STLs da caixa e do joystick |
| `make firmware` | compila o `comel.uf2` e o `comel-rp2040.uf2` |
| `make fwtest` | roda o emulador no PC (boot, teclado, LOAD/SAVE, SID, joystick) |

Testado em **Ubuntu 24.04** (KiCad 7.0.11). No **Zorin OS 17** / Ubuntu 22.04, instale o KiCad 7 pelo PPA oficial
antes (`sudo add-apt-repository ppa:kicad/kicad-7.0-releases`).

---

## Limitações e pontos a confirmar

- **Firmware:** testado na COMEL PTH com o Pico (RP2040): vídeo VGA, teclado USB e o BASIC das Open ROMs
  ([`docs/testes-bancada.md`](docs/testes-bancada.md)). Ainda faltam na placa: ROMs originais pelo microSD, som,
  joystick, LOAD/SAVE e o Pico 2. No RP2040 a folga de processamento é menor. A rede pela TSDA (UART0) e o drive 1541
  vêm depois - ver [`firmware/README.md`](firmware/README.md).
- **Monitores:** nem todo monitor aceita o sinal. Se o firmware de teste mostrar o LED piscando 1 vez por segundo e o
  monitor disser "sem sinal", teste outro monitor antes de mexer na placa.
- **TSDA:** o CN3 e o CN2 ainda não foram medidos. Por isso a ligação é por cabos JST, montados conforme a pinagem
  medida. Se o CN3 for RS-232, monte o MAX3232 e mude o JP1 para 2-3.
- **Caixa 3D:** imprima primeiro a base e confira o encaixe dos conectores com a placa montada antes de imprimir a
  tampa; tolerâncias variam de impressora para impressora.
- **Modelo 3D do Pico:** simplificado (o KiCad 7 não traz o Pico); a TSDA foi reconstruída pelas fotos.
- **ROMs do C64:** as originais têm direitos autorais; o firmware vem com as Open ROMs do MEGA65.

---

## Referências

- Raspberry Pi - [Pico 2 datasheet](https://datasheets.raspberrypi.com/pico/pico-2-datasheet.pdf) · [Pico datasheet](https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf)
- Frank Bösing - [Teensy64](https://github.com/FrankBoesing/Teensy64) · Jean-Marc Harvengt - [MCUME](https://github.com/Jean-MarcHarvengt/MCUME)
- Dag Lem - reSID · sekigon-gonnoc - [Pico-PIO-USB](https://github.com/sekigon-gonnoc/Pico-PIO-USB) · [TinyUSB](https://github.com/hathach/tinyusb)
- MEGA65 - [Open ROMs](https://github.com/MEGA65/open-roms)
- Digi - Digi Connect ME Hardware Reference · Texas Instruments - MAX3243C, MAX3232, TPS7333, LM2596
- [Freerouting](https://github.com/freerouting/freerouting) · [three.js](https://threejs.org/) · [manifold3d](https://github.com/elalish/manifold) · KiCad 7

## Licença

[GPL-3.0](LICENSE) - Marcos Santos ([github.com/aragonxpd154](https://github.com/aragonxpd154)).
Mesmo fluxo de projeto do [PFC-circuit](https://github.com/aragonxpd154/PFC-circuit).
