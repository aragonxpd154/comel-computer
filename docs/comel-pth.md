# COMEL PTH - a versão para soldar em casa

<p align="center">
  <img src="images/comel-pth-3d.png" alt="Placa COMEL PTH em 3D" width="85%">
</p>

A **COMEL PTH** é o mesmo Commodore 64 da placa COMEL, refeito **só com componentes de furo passante** (PTH/THT):
resistores de 1/4 W, capacitores de disco e eletrolíticos radiais, LEDs de 5 mm, diodos DO-41/DO-15, CI em soquete DIP e
conectores comuns. Tudo é encontrado com facilidade no mercado brasileiro e solda com ferro comum.

A placa é maior (**160 × 100 mm**) para caber tudo com espaço para as mãos, e a montagem foi dividida em **etapas que
ligam e testam sozinhas**: dá para comprar as peças aos poucos, montar uma parte, ver funcionando e só então seguir.

- Mesmo circuito e **mesmos pinos do Pico**: o firmware é o mesmo da COMEL SMD.
- Aceita o **Raspberry Pi Pico 2 (RP2350)** ou o **Raspberry Pi Pico (RP2040)** - ver [pico-rp2040.md](pico-rp2040.md).
- **Saída VGA para monitor comum** (J15, DB15 fêmea na borda traseira), além do cabo para a tela de 7" (J1).
- **Uma fonte só:** 12 V externa com plug P4. A placa gera os 5 V com um conversor LM2596 e a tela usa os 12 V direto.
  Nenhuma tensão de rede (127/220 V) dentro da caixa.
- DRC 0 violações, 0 conexões pendentes, netlist conferido com o `designs.py` (69 redes / 244 conexões).

---

## Sumário

- [Imagens](#imagens)
- [O que muda em relação à COMEL SMD](#o-que-muda-em-relação-à-comel-smd)
- [Monitor VGA ou tela de 7"](#monitor-vga-ou-tela-de-7)
- [A fonte única de 12 V](#a-fonte-única-de-12-v)
- [Lista de compras por etapa](#lista-de-compras-por-etapa)
- [Montagem e teste, etapa por etapa](#montagem-e-teste-etapa-por-etapa)
- [Conectores](#conectores)
- [Código de cores dos resistores](#código-de-cores-dos-resistores)
- [Mandar fabricar a placa](#mandar-fabricar-a-placa)
- [Caixa](#caixa)

---

## Imagens

<table>
<tr>
<td width="50%"><img src="images/comel-pth-top.png"></td>
<td width="50%"><img src="images/gif/comel-pth-montagem.gif"></td>
</tr>
<tr><td align="center"><sub>Face de cima, renderizada a partir dos Gerbers</sub></td><td align="center"><sub>Montagem na caixa impressa em 3D, com o monitor VGA</sub></td></tr>
</table>

<p align="center"><img src="images/comel-pth-schematic.png" alt="Esquemático da COMEL PTH" width="100%"></p>
<p align="center"><sub>Esquemático: <a href="images/comel-pth-schematic.svg">SVG</a> · <a href="../hardware/comel-pth/fab/comel-pth-schematic.pdf">PDF</a> · desenho de montagem em <a href="../hardware/comel-pth/fab/comel-pth-assembly.pdf">PDF</a></sub></p>

---

## O que muda em relação à COMEL SMD

| | COMEL (SMD) | COMEL PTH |
|---|---|---|
| Tamanho | 132 × 64 mm | **160 × 100 mm** |
| Resistores e capacitores | 0805 / 1206 | axiais de 1/4 W, disco de 5 mm, eletrolíticos radiais |
| USB do teclado | USB-A duplo empilhado + USBLC6 contra ESD | **2 USB-A fêmea 90° separados** (J2 e J8), sem o CI de ESD |
| microSD | soquete na placa | **módulo microSD SPI** comum ligado na barra J5 (6 pinos) |
| Áudio | jack P2 na placa | **jack P2 de painel**, ligado ao J6 por um cabo JST-XH de 3 vias |
| TVS | SMBJ5.0CA / SMBJ12CA | **P6KE6.8CA / P6KE15CA** (DO-15) |
| Polyfuses | 1812 | **radiais** MF-RHT100 / MF-RHT200 (furo de 0,71 mm) |
| Diodo do VSYS | SS34 | **1N5819** |
| MAX3232 (opcional) | SOIC-16 | **DIP-16 em soquete** |
| Jumper TTL / RS-232 | de solda | **barra 1×3 com jumper** |
| Alimentação | Mean Well RD-35A (5 V + 12 V) dentro da caixa, borne de 4 vias | **uma fonte externa de 12 V no jack P4**; os 5 V saem de um **LM2596T-5.0** na placa |
| Liga/desliga | chave do módulo IEC | **chave gangorra no painel**, ligada ao JP2 (ou um jumper) |
| VGA | só para a tela de 7" | tela de 7" **e** monitor comum (J15) |
| Montagem SMT na JLCPCB | sim | não precisa: tudo à mão |

---

## Monitor VGA ou tela de 7"

Os dois conectores de vídeo estão **em paralelo**:

- **J15** - VGA fêmea DB15 na borda traseira. Cabo VGA comum até qualquer monitor que aceite 640 × 480 a 60 Hz.
- **J1** - cabeçalho IDC 2×5 para o cabo flat até a controladora PCB800099 da tela de 7".

**Use um ou o outro, nunca os dois juntos.** O DAC de resistores foi calculado para uma carga de 75 Ω; com duas cargas, a
tensão cai pela metade e a imagem fica escura.

Com o monitor, a tela de 7" (etapa 8) é opcional. **A mesma fonte de 12 V alimenta tudo, com ou sem a tela.**

---

## A fonte única de 12 V

```
fonte 12 V ── J10 (P4) ── JP2 (chave) ── F2 2 A ── D8 1N5822 ──┬── +12 V ── F3 1,1 A ── J12 (tela de 7")
                                                               │
                                                               └── U4 LM2596T-5.0 ── L1 33 µH ── +5 V (Pico, USB, microSD, TSDA)
```

- **Fonte:** 12 V com pelo menos **2 A**, plug P4 **5,5 × 2,1 mm** com o **centro positivo** (o padrão das fontes
  de roteador, câmera e fita de LED). Uma fonte "colmeia" de 12 V também serve, com um rabicho P4.
- **JP2 (CHAVE):** com um jumper, a placa liga assim que a fonte é conectada. Na caixa, os dois pinos vão para a chave
  gangorra da frente.
- **D8 (1N5822):** se a fonte tiver a polaridade invertida, nada liga e nada queima.
- **F2 (2 A):** polyfuse; se houver curto, ele abre e volta sozinho depois de esfriar. O consumo normal no 12 V fica
  abaixo de 1 A.
- **D4 / D3 (TVS):** grampeiam surtos no 12 V e no 5 V. O D3 também protege o Pico se o conversor falhar.
- **U4 (LM2596T-5.0):** conversor chaveado de 12 V para 5 V, até 3 A, com eficiência de cerca de 85 %. No consumo
  normal do COMEL (abaixo de 1 A) ele esquenta pouco, mas um **dissipador pequeno para TO-220** é recomendado,
  principalmente com a TSDA ligada no J11. Há espaço livre na placa, logo abaixo dele.
- **Consumo estimado:** Pico, teclado, microSD e áudio ficam abaixo de 0,5 A no 5 V. A TSDA e o backlight da tela de 7"
  (cerca de 0,5 A no 12 V) são as maiores cargas. Uma fonte de 2 A sobra.

---

## Lista de compras por etapa

A lista completa, com as referências e uma coluna para marcar o que já foi comprado, está em
[`hardware/comel-pth/fab/comel-pth-lista-de-compras.csv`](../hardware/comel-pth/fab/comel-pth-lista-de-compras.csv)
(abre no Excel, LibreOffice ou Google Planilhas). Ela é gerada a partir do circuito por
[`tools/eda/lista_compras.py`](../tools/eda/lista_compras.py). Abaixo, o resumo.

> **Dica:** resistores e capacitores de disco costumam vir em pacotes de 10 ou 20 peças e são baratos. Compre um pouco a
> mais de 1 kΩ (a placa usa 11) e de 100 nF (até 10). Onde procurar: lojas de componentes eletrônicos (presenciais ou
> online) e marketplaces. Pesquise pelo nome da peça como está na tabela.

### Etapa 0 - antes de começar

| Qtd | Item |
|:---:|---|
| 1 | Placa COMEL PTH fabricada ([como mandar fazer](#mandar-fabricar-a-placa)) |
| 1 | Ferro de solda de 30 a 60 W com ponta fina, estanho 0,8 mm com fluxo, sugador ou malha dessoldadora |
| 1 | Multímetro |

### Etapa 1 - energia (fonte única de 12 V)

| Qtd | Peça | Ref. |
|:---:|---|---|
| 1 | Jack P4 fêmea 90° para placa, 5,5 × 2,1 mm (tipo DC-005, 3 terminais) | J10 |
| 1 | Barra de pinos macho 1×2 + jumper | JP2 |
| 1 | Fusível PTC rearmável radial 2 A (MF-RHT200), terminais finos | F2 |
| 2 | Diodo Schottky 1N5822 (3 A) | D7, D8 |
| 1 | Diodo TVS P6KE15CA | D4 |
| 1 | Diodo TVS P6KE6.8CA | D3 |
| 1 | CI regulador **LM2596T-5.0** (TO-220 de 5 terminais; a versão 5.0, não a ADJ) | U4 |
| 1 | Indutor de potência 33 µH / 3 A radial (Ø até 12 mm) | L1 |
| 1 | Capacitor eletrolítico 470 µF / 25 V, 105 °C, baixa ESR | C15 |
| 1 | Capacitor eletrolítico 470 µF / 16 V, 105 °C, baixa ESR | C13 |
| 2 | Capacitor cerâmico 100 nF (104) | C14, C16 |
| 1 | Resistor 1 kΩ | R29 |
| 1 | Resistor 2,2 kΩ | R30 |
| 1 | LED verde 5 mm | D5 |
| 1 | LED amarelo 5 mm | D6 |
| 1 | Dissipador pequeno para TO-220 + pasta térmica (recomendado) | - |
| 1 | **Fonte 12 V / 2 A com plug P4 5,5 × 2,1 mm, centro positivo** (a única fonte do projeto) | - |

### Etapa 2 - Pico

| Qtd | Peça | Ref. |
|:---:|---|---|
| 1 | Raspberry Pi Pico 2 **ou** Raspberry Pi Pico (RP2040) | U1 |
| 2 | Barra de pinos fêmea 1×20, 2,54 mm (soquete do Pico) | U1 |
| 2 | Barra de pinos macho 1×20 (se o Pico vier sem pinos) | - |
| 1 | Diodo Schottky 1N5819 | D1 |
| 1 | Capacitor eletrolítico 100 µF / 16 V | C10 |
| 2 | Capacitor cerâmico 100 nF (104) | C11, C12 |
| 1 | Resistor 1 kΩ | R28 |
| 1 | LED verde 5 mm | D2 |
| 1 | Chave táctil 6×6 mm, 4 terminais | SW1 |
| 1 | Cabo micro-USB de **dados** | - |

### Etapa 3 - vídeo VGA

| Qtd | Peça | Ref. |
|:---:|---|---|
| 2 | Resistor 499 Ω 1 % (510 Ω serve) | R1, R4 |
| 2 | Resistor 1 kΩ | R2, R5 |
| 2 | Resistor 2 kΩ 1 % (2,2 kΩ serve) | R3, R6 |
| 1 | Resistor 390 Ω | R7 |
| 1 | Resistor 820 Ω | R8 |
| 2 | Resistor 100 Ω | R9, R10 |
| 1 | Conector VGA DB15 fêmea 90° para placa (3 fileiras, com abas de fixação) | J15 |
| 1 | Monitor VGA e cabo VGA macho-macho | - |

### Etapa 4 - teclado USB

| Qtd | Peça | Ref. |
|:---:|---|---|
| 4 | Resistor 27 Ω (22 Ω serve) | R11 a R14 |
| 1 | Fusível PTC rearmável radial 1 A (MF-RHT100 ou RXEF090), terminais finos | F1 |
| 1 | Capacitor eletrolítico 47 µF / 16 V | C17 |
| 2 | Conector USB-A fêmea 90° para placa (4 pinos + 2 abas) | J2, J8 |
| 1 | Teclado USB (ABNT2 ou US) | - |

### Etapa 5 - som

| Qtd | Peça | Ref. |
|:---:|---|---|
| 2 | Resistor 1 kΩ | R20, R21 |
| 1 | Resistor 10 kΩ | R22 |
| 2 | Capacitor cerâmico 10 nF (103) | C7, C8 |
| 1 | Capacitor eletrolítico 10 µF / 16 V | C9 |
| 1 | Conector JST-XH 3 vias macho para placa (B3B-XH-A) | J6 |
| 1 | Jack P2 3,5 mm fêmea estéreo de painel + cabo JST-XH 3 vias | - |
| 1 | Caixinha de som amplificada ou fone | - |

### Etapa 6 - microSD

| Qtd | Peça | Ref. |
|:---:|---|---|
| 1 | Barra de pinos macho 1×6, 2,54 mm | J5 |
| 1 | Módulo leitor de microSD SPI de 6 pinos (GND, VCC, MISO, MOSI, SCK, CS; alimentado em 5 V) | - |
| 6 | Jumpers fêmea-fêmea de 20 cm | - |
| 1 | Cartão microSD até 32 GB | - |

### Etapa 7 - joystick

| Qtd | Peça | Ref. |
|:---:|---|---|
| 5 | Resistor 1 kΩ | R23 a R27 |
| 1 | Conector DB9 macho 90° para placa (com abas de fixação) | J7 |
| 1 | Joystick Atari / C64 (DB9) | - |

### Etapa 8 - tela de 7" (opcional com monitor)

| Qtd | Peça | Ref. |
|:---:|---|---|
| 1 | Fusível PTC rearmável radial 1 A (MF-RHT100 ou RXEF090), terminais finos | F3 |
| 1 | Conector JST-XH 2 vias (B2B-XH-A) | J12 |
| 1 | Conector box header IDC macho 2×5 | J1 |
| 1 | Tela de 7" 800×480 com controladora PCB800099, cabo flat 10 vias com 2 IDC, cabo JST-XH 2 vias | - |

### Etapa 9 - serial da TSDA (opcional)

| Qtd | Peça | Ref. |
|:---:|---|---|
| 1 | Conector JST-XH 3 vias (B3B-XH-A) | J3 |
| 1 | Barra de pinos macho 1×3 + jumper | JP1 |
| 1 | Conector JST-XH 2 vias (B2B-XH-A) | J11 |
| *só para RS-232:* | | |
| 1 | CI MAX3232 DIP-16 + soquete DIP-16 | U2 |
| 5 | Capacitor cerâmico 100 nF (104) | C1 a C5 |
| 1 | Conector JST-XH 3 vias (B3B-XH-A) | J4 |

### Etapa 10 - caixa e acabamento

| Qtd | Peça | Ref. |
|:---:|---|---|
| 2 | Conector JST-XH 2 vias (B2B-XH-A) | J13, J14 |
| 1 | Resistor 330 Ω | R31 |
| 1 | Chave gangorra KCD1 de 2 terminais (recorte 19 × 13 mm) + 2 fios com conector fêmea para o JP2 | - |
| 1 | LED vermelho 5 mm + cabo JST-XH 2 vias (painel da frente) | - |
| 1 | Caixa impressa em 3D: base, tampa e pino do reset ([`case/impressao-3d/stl`](../case/impressao-3d/stl)), PETG ou PLA | - |
| 4 | Parafuso M3 × 6 mm autoatarraxante (placa nos pinos da caixa) | - |
| 4 | Parafuso M3 × 10 mm autoatarraxante, cabeça chata (tampa) | - |

---

## Montagem e teste, etapa por etapa

**Regras gerais**

- Solde **das peças mais baixas para as mais altas**: resistores e diodos deitados, depois capacitores de disco, chave,
  barras de pinos, LEDs, eletrolíticos, conectores e por último o borne.
- **Confira a polaridade** antes de soldar:
  - Eletrolítico: a perna **mais longa é o +**, ligada ao furo quadrado e ao "+" da serigrafia.
  - LED: a perna mais longa é o anodo; o lado chato do LED fica sobre o lado chato do desenho.
  - 1N5819: a **faixa** do diodo fica do lado do **K** da serigrafia.
  - TVS P6KE...CA e polyfuses não têm polaridade. Os furos dos polyfuses têm **0,71 mm**: compre PTC com terminal de
    até 0,65 mm (MF-RHT100/200, RXEF090). Os RXEF110 em diante têm terminal de 0,81 mm e não entram.
- Meça os resistores com o multímetro antes de soldar; as cores de 1 % são fáceis de confundir
  ([tabela](#código-de-cores-dos-resistores)).
- Depois de cada etapa, **olhe as soldas com lupa ou com a câmera do celular** antes de ligar a fonte.
- Os pontos de teste: **TP1** +5 V · **TP2** +3,3 V · **TP3** GND · **TP4** HSYNC · **TP5** TX da serial ·
  **TP6** RX da serial · **TP7** +12 V.

### Etapa 1 - energia (fonte única de 12 V)

Solde, nesta ordem: R29, R30, D7, D8, D3, D4 (o 1N5822 é grosso: a faixa vai do lado do **K**), C14, C16, JP2, F2,
D5, D6, L1, C13, C15, o LM2596 (**U4**, com a face de metal virada para o lado marcado na serigrafia; parafuse o
dissipador antes de soldar) e por último o jack **J10**. Coloque o **jumper no JP2**.

**Teste:**
1. Antes de ligar, meça a resistência entre TP7 (+12 V) e TP3 (GND) e entre TP1 (+5 V) e TP3: o valor sobe enquanto
   os capacitores carregam e fica alto. Se ficar perto de 0 Ω, há curto: procure ponte de solda.
2. **Ainda sem o Pico**, ligue a fonte de 12 V no P4. Acendem o LED amarelo **D6** (12 V) e o verde **D5** (5 V).
3. Meça **11 a 12,5 V** entre TP7 e TP3 e **4,9 a 5,2 V** entre TP1 e TP3.
4. Se o D6 não acender, a fonte pode estar com a polaridade invertida (o D8 bloqueia, não queima nada) ou o jumper do
   JP2 está faltando. Se o D6 acende e o D5 não, confira o U4, o L1 e o D7.

### Etapa 2 - Pico

Solde D1, R28, C11, C12, SW1, D2, C10 e as **duas barras fêmea 1×20** do Pico. Dica para as barras ficarem retas: encaixe
o Pico nelas, coloque o conjunto na placa, solde um pino de cada ponta, confira o alinhamento e só então solde o resto.

**Teste:**
1. Grave o firmware no Pico antes de encaixar: BOOTSEL apertado ao ligar o cabo USB no computador, depois copie
   `firmware/bin/comel.uf2` (Pico 2) ou `firmware/bin/comel-rp2040.uf2` (Pico RP2040) para o disco que aparece.
   Passo a passo em [pico-rp2040.md](pico-rp2040.md#gravar-o-firmware-no-pico-rp2040).
2. Encaixe o Pico com o **USB virado para a borda esquerda da placa**, como no desenho da serigrafia (que marca o USB).
3. Ligue a fonte de 12 V: D6, D5 e o LED verde **D2** (3,3 V) acendem. Meça **3,2 a 3,4 V** entre TP2 e TP3.
4. O botão SW1 reinicia o Pico.

### Etapa 3 - vídeo VGA

Solde R1 a R10 e o conector VGA **J15**.

**Teste:** ligue o cabo VGA do J15 no monitor e a fonte. Em 1 ou 2 segundos aparece a **tela azul do C64 com o
`READY.`**. Se o monitor disser "sem sinal", meça TP4 (HSYNC): com o multímetro em DC aparece um valor entre 0,3 e 3 V
(é um pulso; a média fica perto de 2,9 V), e não 0 V.

### Etapa 4 - teclado USB

Solde R11 a R14, F1, C17, J2 e J8.

**Teste:** ligue o teclado em qualquer uma das duas portas e digite `PRINT 2+2` e Enter: aparece `4`. As teclas
especiais (F9 lista o cartão, F10 troca a porta do joystick, F12 reinicia) estão em
[`firmware/README.md`](../firmware/README.md#teclas).

### Etapa 5 - som

Solde R20, R21, R22, C7, C8, C9 e J6. Ligue o jack P2 de painel ao J6: **pino 1 e pino 2 = ponta e anel** (o mesmo som
nos dois lados), **pino 3 = corpo (GND)**.

**Teste:** caixinha amplificada no P2 e digite:

```basic
POKE 54296,15:POKE 54277,9:POKE 54278,0:POKE 54273,34:POKE 54272,75:POKE 54276,17
```

Toca uma nota curta. Para tocar de novo: `POKE 54276,16:POKE 54276,17`.

### Etapa 6 - microSD

Solde a barra macho 1×6 do **J5** e ligue o módulo com 6 jumpers fêmea-fêmea, na ordem da serigrafia:
`GND 5V MISO MOSI SCK CS` (no módulo: GND, VCC, MISO, MOSI, SCK, CS).

**Teste:** formate o cartão em FAT32, crie a pasta `/c64`, copie alguns `.prg` e ligue. `LOAD"$",8` e depois `LIST`
mostram os arquivos; `LOAD"NOME",8` e `RUN` carregam um programa.

### Etapa 7 - joystick

Solde R23 a R27 e o DB9 **J7**.

**Teste:** abra um jogo que use o joystick na porta 2 (F10 troca de porta). Com as ROMs originais no cartão, este
programa mostra a porta: `10 PRINT PEEK(56320):GOTO 10` (127 solto, 126 cima, 125 baixo, 123 esquerda, 119 direita,
111 tiro).

### Etapa 8 - tela de 7" (opcional)

Solde F3, J12 e o IDC **J1**.

**Teste:**
1. Com a fonte ligada, meça 11 a 12,5 V entre os pinos 1 e 2 do J12.
2. Cabo flat do J1 até a entrada VGA (J4) da controladora PCB800099 e cabo JST-XH do J12 até a entrada de 12 V dela.
3. **Desligue o monitor do J15** e ligue: a imagem aparece na tela de 7".

### Etapa 9 - serial da TSDA (opcional)

Para a TSDA com serial **TTL 3,3 V** (padrão): solde J3, JP1 e J11 e coloque o jumper do **JP1 em 1-2**.
Para **RS-232**: monte também o soquete DIP-16, C1 a C5 e J4, encaixe o MAX3232 (chanfro do lado do chanfro desenhado)
e mude o jumper para **2-3**.

O J11 dá 5 V para a TSDA. A pinagem do CN2 e do CN3 da TSDA ainda precisa ser medida antes de fazer os cabos; ver
[tsda-4011r1.md](tsda-4011r1.md). O firmware ainda não usa a serial (próximo passo do projeto).

### Etapa 10 - caixa e acabamento

Solde R31, J13 e J14. Imprima a caixa ([abaixo](#caixa)), prenda a placa nos 4 pinos da base com parafusos M3 × 6 e ligue:

- **Chave LIGA → JP2**: tire o jumper do JP2 e ligue os dois terminais da chave gangorra aos dois pinos dele (não
  há polaridade). A chave corta só os 12 V, então funciona com qualquer fonte.
- **Fonte de 12 V**: entra pelo furo do P4 na parede de trás, direto no P4 da placa. Não há rede elétrica dentro
  da caixa.
- **J14 → LED vermelho do painel** (anodo no pino 1; o resistor de 330 Ω já está na placa).
- **J13** é uma saída de 5 V livre (ventoinha, fita de LED...).

---

## Conectores

| Ref. | Conector | Pinagem |
|---|---|---|
| J1 | IDC 2×5 "VGA → TELA" | 1 R · 3 G · 5 B · 7 HSYNC · 8 VSYNC · 2/4/6/9 GND · 10 NC |
| J15 | DB15 HD fêmea "VGA MONITOR" | 1 R · 2 G · 3 B · 13 HSYNC · 14 VSYNC · 5/6/7/8/10 GND |
| J2 · J8 | USB-A fêmea 90° | USB 1 (GP4/GP5) · USB 2 (GP2/GP3), 5 V protegido pelo F1 de 1,1 A |
| J3 | JST-XH 3 "TSDA TTL" | 1 TX · 2 RX · 3 GND |
| J4 | JST-XH 3 "RS-232" | 1 TX · 2 RX · 3 GND (níveis RS-232, com U2) |
| J5 | Barra 1×6 "módulo microSD" | GND · 5V · MISO · MOSI · SCK · CS |
| J6 | JST-XH 3 "AUDIO" | 1 e 2 áudio (ponta e anel do P2) · 3 GND (corpo) |
| J7 | DB9 macho | 1 cima · 2 baixo · 3 esquerda · 4 direita · 6 tiro · 8 GND |
| J10 | Jack P4 5,5 × 2,1 mm | centro +12 V · corpo GND (fonte de 12 V, 2 A) |
| JP2 | Barra 1×2 | jumper = sempre ligado · ou os 2 fios da chave LIGA do painel |
| J11 · J13 · J12 · J14 | JST-XH 2 | 1 tensão · 2 GND: TSDA 5 V · auxiliar 5 V · tela 12 V · LED da frente (com 330 Ω) |
| JP1 | Barra 1×3 + jumper | 1-2 TTL · 2-3 RS-232 (MAX3232) |

| Característica | Valor |
|---|---|
| Dimensões | 160 × 100 mm, cantos com raio de 3 mm, 4 furos M3 aterrados |
| Camadas | 2 · FR-4 1,6 mm · cobre 1 oz · HASL ou ENIG |
| Montagem | 100 % furo passante, face de cima |
| Regras | trilha/isolação 0,25 / 0,2 mm · via 0,6 / 0,3 mm |
| Classes | `Power` 1,0 mm (GND, +5V, +12V e a entrada, VSYS, +3V3, nó do conversor) · `Medium` 0,5 mm (VBUS das USB) |
| Verificação | DRC 0 violações · 0 conexões pendentes · netlist = `designs.py` (69 redes / 244 conexões) |

---

## Código de cores dos resistores

Resistores de filme metálico 1 % têm 5 faixas (a última, marrom, é a tolerância). Na dúvida, meça.

| Valor | Faixas | Onde |
|---|---|---|
| 27 Ω | vermelho, violeta, preto, dourado, marrom | R11 a R14 |
| 100 Ω | marrom, preto, preto, preto, marrom | R9, R10 |
| 330 Ω | laranja, laranja, preto, preto, marrom | R31 |
| 390 Ω | laranja, branco, preto, preto, marrom | R7 |
| 499 Ω | amarelo, branco, branco, preto, marrom | R1, R4 |
| 510 Ω (no lugar do 499) | verde, marrom, preto, preto, marrom | R1, R4 |
| 820 Ω | cinza, vermelho, preto, preto, marrom | R8 |
| 1 kΩ | marrom, preto, preto, marrom, marrom | R2, R5, R20, R21, R23 a R29 |
| 2 kΩ | vermelho, preto, preto, marrom, marrom | R3, R6 |
| 2,2 kΩ | vermelho, vermelho, preto, marrom, marrom | R30 (e R3/R6 se faltar o 2 kΩ) |
| 10 kΩ | marrom, preto, preto, vermelho, marrom | R22 |

---

## Mandar fabricar a placa

Envie [`hardware/comel-pth/fab/comel-pth-gerbers.zip`](../hardware/comel-pth/fab/comel-pth-gerbers.zip) para a
JLCPCB, PCBWay ou um fabricante nacional:

- 2 camadas, FR-4, **1,6 mm**, cobre 1 oz;
- acabamento **HASL** (mais barato e ótimo para soldar à mão) ou ENIG;
- máscara da cor que quiser;
- **sem montagem** (não precisa de BOM nem CPL).

A placa tem 160 × 100 mm. Nos fabricantes chineses, placas acima de 100 × 100 mm saem do preço promocional, mas o
pedido mínimo costuma ser de 5 placas, e as outras 4 servem de reserva ou para amigos.

Arquivos na pasta [`hardware/comel-pth/fab`](../hardware/comel-pth/fab): Gerbers, furação, BOM, lista de compras,
posição dos componentes, STEP 3D, esquemático e desenho de montagem em PDF.

---

## Caixa

A COMEL PTH vai numa **caixa compacta impressa em 3D** (166,8 × 132,3 × 37 mm), sem fonte dentro: a fonte de 12 V
fica do lado de fora e entra direto no P4. Imprime sem suporte numa mesa de 220 × 220 mm.

<p align="center"><img src="images/gif/comel-pth-caixa-giro.gif" alt="Caixa da COMEL PTH impressa em 3D, girando" width="70%"></p>

- **Traseira:** USB 1 e 2, joystick (DB9), **VGA** (DB15) e **12 V** (P4).
- **Frente:** áudio (P2 de painel), LED **LIGADO** e chave **LIGA**.
- **Lateral:** USB do Pico (gravar o firmware) e a fenda do microSD. **Tampa:** o pino do reset.

O monitor VGA (um de 11,6" já basta) liga no DB15 de trás com um cabo VGA comum. STLs, configuração de impressão,
ferragens e ordem de montagem em [`case/impressao-3d/README.md`](../case/impressao-3d/README.md).

```bash
make impressao3d      # gera os STLs de novo a partir da placa roteada
```
