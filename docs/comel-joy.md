# COMEL JOY - placa do joystick arcade

<p align="center"><img src="images/comel-joy-3d.png" alt="Placa COMEL JOY em 3D" width="70%"></p>

A **COMEL JOY** é uma placa pequena (72 × 32 mm, só furo passante) que fica dentro do
[joystick impresso](../case/impressao-3d/README.md#2-joystick-arcade). Ela junta os fios da alavanca e dos botões em
bornes de parafuso e entrega tudo num **DB9 fêmea** na parede de trás. Até a COMEL vai um **cabo extensor DB9 pronto**,
sem solda nenhuma no cabo.

```
alavanca (5 fios) ──► J2 ┐
botão A (2 fios)  ──► J3 ├─► J1 DB9 fêmea ══ cabo extensor DB9 macho-fêmea reto ══► J7 JOYSTICK da COMEL
botão B (2 fios)  ──► J4 ┘
```

## Como funciona

O joystick do C64 (padrão Atari) não tem eletrônica: cada direção e o tiro são **chaves que ligam o pino ao terra**.
Do lado da COMEL, cada linha já tem um pull-up interno do RP2350/RP2040 e um resistor de 1 kΩ de proteção (R23 a R27).
Por isso a placa do joystick é **passiva** e não precisa de alimentação. Isso também é obrigatório: o pino 7 (+5 V) do
J7 não é ligado na COMEL PTH.

| Pino do DB9 | Sinal | Vem de | Na COMEL |
|:---:|---|---|---|
| 1 | cima | J2 CIMA | GP21 via R23 |
| 2 | baixo | J2 BAIXO | GP22 via R24 |
| 3 | esquerda | J2 ESQ | GP26 via R25 |
| 4 | direita | J2 DIR | GP27 via R26 |
| 6 | tiro | J3 TIRO e J4 TIRO (em paralelo) | GP28 via R27 |
| 8 | terra (GND) | J2 GND, J3 GND, J4 GND e a carcaça do DB9 | GND |
| 5, 7, 9 | livres | - | - |

O plano de terra cobre as duas faces da placa e a carcaça metálica do DB9 vai para o GND, o que blinda o conector.

<p align="center">
  <img src="images/comel-joy-top.png" alt="Face de cima" width="49%">
  <img src="images/comel-joy-bottom.png" alt="Face de baixo" width="49%">
</p>

Esquemático: [`images/comel-joy-schematic.svg`](images/comel-joy-schematic.svg) ·
projeto KiCad: [`hardware/comel-joy`](../hardware/comel-joy) ·
Gerbers prontos para fabricar: [`hardware/comel-joy/fab/comel-joy-gerbers.zip`](../hardware/comel-joy/fab/comel-joy-gerbers.zip)

## Compras

| Qtd | Item | Observação |
|:---:|---|---|
| 1 | Placa COMEL JOY fabricada | 2 camadas, 1,6 mm, 72 × 32 mm (Gerbers acima) |
| 1 | **J1** - DB9 fêmea 90° de placa, com trava (pinos sextavados 4-40) | "DB9 fêmea 90 graus PCB com parafuso" |
| 1 | **J2** - borne de parafuso 5 vias, passo 5,08 mm | ou um de 3 vias + um de 2 vias encaixados (KF301 / KRE) |
| 2 | **J3, J4** - borne de parafuso 2 vias, passo 5,08 mm | KF301-2P / KRE 2 vias |
| 3 | Parafuso autoatarraxante M3 × 6 mm (ou 2,9 × 6,5 mm) | prende a placa nos ressaltos da base |
| 4 | Fio de 20 cm com terminal faston fêmea de 4,8 mm numa ponta | botões (confira o terminal da sua microchave) |
| 1 | **Cabo extensor DB9 macho-fêmea reto**, 1,8 a 3 m | veja o aviso abaixo |

> **O cabo precisa ser reto e completo.** Use um "cabo extensor serial DB9 macho x fêmea" com os 9 fios ligados
> pino a pino. Não serve cabo **null-modem**, que cruza os pinos 2 e 3. Também não serve cabo que só tem os fios 2, 3
> e 5, comum nos mais baratos. Antes de usar, confira com o multímetro em continuidade se os pinos **1, 2, 3, 4, 6 e 8**
> de uma ponta chegam ao mesmo número na outra. A ponta **fêmea** vai na COMEL e a **macho** no joystick.

## Montagem da placa

1. Solde primeiro os bornes **J2, J3 e J4**, com a entrada dos fios virada para a borda da frente (o lado oposto ao
   DB9). Se usar um borne de 3 + um de 2 no J2, encaixe os dois antes de soldar.
2. Solde o **J1** (DB9). Os 2 pinos grossos da carcaça vão no GND: use bastante calor para a solda escorrer pelo furo.
3. Confira com o multímetro em continuidade, ainda sem fios:
   - cada nome do borne bate com o pino do DB9 da tabela acima;
   - nenhum sinal está em curto com o GND;
   - a carcaça do DB9 está no GND.

## Montagem no joystick

<p align="center">
  <img src="../case/impressao-3d/imagens/joystick-placa.png" alt="Placa presa na base do joystick" width="49%">
  <img src="../case/impressao-3d/imagens/joystick-traseira.png" alt="DB9 na traseira do joystick" width="49%">
</p>

1. Apoie a placa nos 3 ressaltos da base, atrás dos botões, com a boca do DB9 passando pelo recorte **PARA A COMEL**
   na parede de trás. Os pinos sextavados do DB9 ficam nos 2 furos ao lado do recorte.
2. Prenda com os 3 parafusos M3 × 6.
3. **Alavanca:** desencape as pontas do chicote de 5 vias e aperte no **J2**. Na Sanwa JLF original, **preto** vai no
   GND, **verde** em CIMA, **amarelo** em BAIXO, **laranja** em ESQ e **vermelho** em DIR. Nas alavancas "tipo Sanwa"
   as cores costumam ser iguais, mas confira (passo 6).
4. **Botões:** em cada botão, o terminal **NA** (normalmente aberto) vai no **TIRO** e o **COM** vai no **GND** do seu
   borne (J3 para o botão A, J4 para o botão B).
5. Feche o tampo do joystick.
6. Ligue o cabo extensor entre o DB9 do joystick e o conector **JOYSTICK** da COMEL e faça o teste abaixo. Se uma
   direção sair trocada, troque os 2 fios no J2. Numa alavanca de fliperama, empurrar para **cima** aciona a
   microchave **de baixo**, porque o eixo empurra o lado oposto. Por isso vale o teste, não a posição da chave.

## Teste

Com as ROMs originais no cartão, este programa mostra o valor da porta 2 do C64:

```basic
10 PRINT PEEK(56320):GOTO 10
```

| Ação | Valor |
|---|:---:|
| alavanca solta | 127 |
| cima | 126 |
| baixo | 125 |
| esquerda | 123 |
| direita | 119 |
| tiro (A ou B) | 111 |

A tecla **F10** troca o joystick para a porta 1. Com as Open ROMs, teste direto num jogo.

## Arquivos

| Arquivo | O que é |
|---|---|
| `hardware/comel-joy/comel-joy.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | projeto KiCad 7 |
| `hardware/comel-joy/fab/comel-joy-gerbers.zip` | Gerbers e furação para o fabricante |
| `hardware/comel-joy/fab/comel-joy-bom.csv` | lista de componentes |
| `hardware/comel-joy/fab/comel-joy-schematic.pdf` | esquemático para imprimir |
| `hardware/comel-joy/fab/comel-joy.step` | modelo 3D com os componentes |

Tudo é gerado a partir de [`tools/eda/designs.py`](../tools/eda/designs.py) (`JOY_PARTS`) e
[`tools/eda/pcb_layouts.py`](../tools/eda/pcb_layouts.py) (`JOY_POS`), com o mesmo pipeline das outras placas:
`python3 tools/build_all.py`.
