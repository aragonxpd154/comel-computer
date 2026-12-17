# COMEL - peças para impressora 3D

Duas montagens feitas para impressora 3D comum:

1. **Caixa compacta da COMEL PTH**: só a placa, sem fonte interna, sem tela e sem TSDA. A fonte de 12 V fica do lado
   de fora e entra direto no P4. Monitor VGA, teclado USB e joystick ligam por trás.
2. **Joystick arcade** para o conector DB9 da placa (J7): alavanca de fliperama padrão Sanwa JLF, 2 botões de 30 mm
   e a placa **COMEL JOY**, ligada à COMEL por um cabo extensor DB9 pronto.

Todas as peças cabem numa mesa de **220 × 220 mm** (Ender 3, Kobra e similares) e imprimem **sem suporte**.

<p align="center">
  <img src="../../docs/images/gif/comel-pth-montagem.gif" alt="Montagem da COMEL PTH na caixa impressa, ao lado de um monitor VGA de 11,6 polegadas" width="90%">
</p>

A caixa foi pensada para ficar ao lado de um **monitor VGA** pequeno (um portátil de 11,6" já basta), ligado no DB15
de trás com um cabo VGA comum. A fonte de 12 V entra no P4, também atrás.

<p align="center">
  <img src="imagens/caixa-traseira.png" width="49%"> <img src="imagens/joystick.png" width="49%">
</p>

## Arquivos

| Arquivo | Peça | Medida (mm) | Como imprimir |
|---|---|---|---|
| [`stl/comel-pth-caixa-base.stl`](stl/comel-pth-caixa-base.stl) | base da caixa | 166,8 × 132,3 × 34,6 | piso na mesa |
| [`stl/comel-pth-caixa-tampa.stl`](stl/comel-pth-caixa-tampa.stl) | tampa da caixa | 166,8 × 132,3 × 10,4 | de cabeça para baixo (face com o nome na mesa) |
| [`stl/comel-pth-pino-reset.stl`](stl/comel-pth-pino-reset.stl) | pino do botão de reset | Ø 9 × 23,4 | em pé |
| [`stl/joystick-base.stl`](stl/joystick-base.stl) | base do joystick | 200 × 125 × 55 | piso na mesa |
| [`stl/joystick-tampo.stl`](stl/joystick-tampo.stl) | tampo do joystick | 200 × 125 × 12 | de cabeça para baixo (face com o nome na mesa) |

As peças são geradas por [`gerar_impressao3d.py`](gerar_impressao3d.py), a partir das posições reais dos conectores
da placa roteada. Para mudar uma medida (altura livre, furação da alavanca, diâmetro dos botões, furo para inserto
térmico), edite as constantes no começo do script e rode de novo:

```bash
pip install manifold3d trimesh matplotlib
python3 case/impressao-3d/gerar_impressao3d.py        # ou: make impressao3d
```

## Configuração de impressão

| Item | Caixa da COMEL | Joystick |
|---|---|---|
| Material | **PETG** (recomendado, aguenta melhor o calor do LM2596) ou PLA | PLA ou PETG |
| Camada | 0,2 mm | 0,2 mm |
| Paredes (perímetros) | 3 | 4 |
| Preenchimento | 20 % | base 25 %, **tampo 40 %** (é onde se faz força) |
| Suporte | não precisa | não precisa |
| Aderência | borda (brim) de 5 mm se a mesa costuma levantar os cantos | borda de 5 mm |

Os furos retangulares das paredes são vencidos por pontes, os suportes pendurados dos parafusos da tampa têm a parte
de baixo em cone de 45° e os textos gravados ficam na face que vai para a mesa ou nas paredes verticais.

---

## 1. Caixa compacta da COMEL PTH

<p align="center"><img src="imagens/caixa-explodida.png" width="75%"></p>

**Medida montada:** 166,8 × 132,3 × 37 mm. A placa fica sobre 4 pinos de 6 mm e sobram 25 mm livres acima dela,
o suficiente para o LM2596 com um dissipador pequeno e para o C15 de 10 × 20 mm.

| Lado | O que tem |
|---|---|
| **Trás** | USB 1 e USB 2 (teclado), JOYSTICK (DB9), VGA (DB15) e a entrada **12 V** (P4), cada um com o nome gravado |
| **Frente** | AUDIO (jack P2 de painel), LED **LIGADO** (5 mm) e chave **LIGA** (gangorra KCD1, recorte 19,2 × 13 mm) |
| **Esquerda** | **USB PICO**, para gravar o firmware sem abrir a caixa, e a fenda do **microSD** com rebaixo para a unha |
| **Direita** | ventilação ao lado do LM2596 |
| **Tampa** | ventilação sobre o conversor de 5 V e o pino de **RESET** |
| **Embaixo** | 4 rebaixos para pés de borracha de Ø 10 mm |

<p align="center"><img src="imagens/caixa-frente.png" width="60%"> <img src="imagens/caixa-aberta.png" width="38%"></p>

### Compras da caixa

| Qtd | Item |
|:---:|---|
| 4 | Parafuso M3 × 6 mm autoatarraxante para plástico (placa nos pinos) |
| 4 | Parafuso M3 × 10 mm autoatarraxante, cabeça chata (tampa) |
| 1 | Jack P2 3,5 mm fêmea estéreo de painel, rosca M6 (furo de 6,5 mm) + cabo até o J6 (JST-XH 3 vias) |
| 1 | LED de 5 mm (vermelho ou verde) + cabo JST-XH 2 vias até o J14 |
| 1 | Chave gangorra KCD1 de 2 terminais + 2 fios com conector fêmea de 2,54 mm até o JP2 |
| 1 | Módulo microSD SPI de 6 pinos (42 × 24 mm) + 6 jumpers fêmea-fêmea de 20 cm |
| 4 | Pés de borracha adesivos de Ø 10 mm |
| 1 | Fonte de 12 V / 2 A com plug P4 5,5 × 2,1 mm, centro positivo |

> Se preferir insertos térmicos M3 no lugar dos parafusos autoatarraxantes, mude `FURO_AUTO = 2.6` para `4.0` no
> script e gere de novo.

### Montagem da caixa

1. **Módulo microSD:** encaixe o módulo no berço do piso, no canto da frente à esquerda, com o soquete do cartão
   encostado na fenda da parede. Se ficar folgado, prenda com fita dupla-face. Ligue os 6 jumpers no módulo.
2. **Frente:** aperte o jack P2 com a porca, encaixe a chave gangorra no recorte LIGA e cole o LED no furo LIGADO
   (uma gota de cola quente por dentro).
3. **Placa:** passe os jumpers do microSD por cima e ligue no J5 (`GND 5V MISO MOSI SCK CS`). Apoie a placa nos
   4 pinos com os conectores encostados na parede de trás e prenda com os 4 parafusos M3 × 6.
4. **Fios da frente:** cabo do P2 no **J6**, LED no **J14** (anodo no pino 1) e chave no **JP2** (tire o jumper).
5. **Tampa:** coloque o **pino do reset** na guia por baixo da tampa (ele tem um ressalto que impede de cair), feche
   e prenda com os 4 parafusos M3 × 10. O pino fica apoiado no botão SW1 e sobra 1,5 mm acima da tampa.
6. Ligue o monitor no VGA, o teclado numa USB e a fonte de 12 V atrás.

---

## 2. Joystick arcade

<p align="center"><img src="imagens/joystick-explodido.png" width="70%"></p>

Caixa de 200 × 125 × 59 mm, com a alavanca à esquerda e 2 botões de tiro à direita (os dois fazem o mesmo tiro, que é o
único do C64). O tampo tem 4 mm, dentro do limite de 5 mm das alavancas Sanwa, e uma nervura por baixo entre a alavanca
e os botões.

- **Alavanca:** furação padrão **Sanwa JLF** (83 × 41 mm entre centros), a mesma das alavancas "tipo Sanwa" vendidas no
  Brasil, com placa de fixação de 95 × 53 mm. Os furos são oblongos e aceitam de 79 a 87 mm no lado longo, com
  escareado para parafuso M4 de cabeça chata. O furo da haste tem Ø 24 mm.
- **Botões:** 2 furos de Ø 30 mm, para botões de 30 mm de encaixe ("tipo Sanwa"). Para botões de rosca de 28 mm,
  mude `D_BOTAO = 28.0`.
- **Placa COMEL JOY:** 3 ressaltos no piso, atrás dos botões, e o recorte do **DB9** na parede de trás (gravado
  **PARA A COMEL**), com os furos dos pinos sextavados. A ligação até a COMEL é um cabo extensor DB9 pronto, sem
  solda no cabo. Veja o guia da placa em [`docs/comel-joy.md`](../../docs/comel-joy.md).
- Outro padrão de alavanca: mude `FURACAO` e `FOLGA_FURACAO` no script.

<p align="center">
  <img src="imagens/joystick-placa.png" width="49%"> <img src="imagens/joystick-traseira.png" width="49%">
</p>

### Compras do joystick

| Qtd | Item |
|:---:|---|
| 1 | Alavanca arcade "tipo Sanwa" (JLF) de 8 direções com microchaves e chicote de 5 vias |
| 2 | Botão arcade de 30 mm de encaixe, com microchave |
| 1 | Placa **COMEL JOY** montada (DB9 fêmea 90° com trava + bornes de 5,08 mm; lista em [`docs/comel-joy.md`](../../docs/comel-joy.md)) |
| 1 | **Cabo extensor DB9 macho-fêmea reto**, 1,8 a 3 m, com os 9 fios pino a pino (não use null-modem) |
| 4 | Fio de 20 cm com terminal faston fêmea de 4,8 mm (botões; confira o tamanho da sua microchave) |
| 4 | Parafuso M4 × 12 cabeça chata + porca (alavanca) |
| 4 | Parafuso M3 × 12 autoatarraxante, cabeça chata (tampo) |
| 3 | Parafuso M3 × 6 autoatarraxante (placa) |
| 4 | Pés de borracha de Ø 16 mm |

### Ligação

Os sinais do joystick do C64 são chaves que ligam cada direção ao terra. Todas as microchaves usam os terminais **COM**
(comum) e **NA** (normalmente aberto). Na placa, cada borne tem o nome do sinal na serigrafia:

| Borne | Fio | Vai para o pino do DB9 |
|---|---|:---:|
| J2 GND | chicote da alavanca: preto | 8 |
| J2 CIMA | chicote: verde | 1 |
| J2 BAIXO | chicote: amarelo | 2 |
| J2 ESQ | chicote: laranja | 3 |
| J2 DIR | chicote: vermelho | 4 |
| J3 TIRO / J3 GND | botão A: NA / COM | 6 / 8 |
| J4 TIRO / J4 GND | botão B: NA / COM | 6 / 8 |

> **Atenção à alavanca:** as cores acima são as do chicote original da Sanwa; nas alavancas "tipo Sanwa" elas
> costumam ser iguais, mas confira no teste. Numa alavanca de fliperama, empurrar para **cima** aciona a microchave
> **de baixo** (o eixo empurra o lado oposto). Se uma direção sair trocada, basta trocar os 2 fios no borne J2.

### Montagem do joystick

1. Encaixe os 2 botões no tampo (eles prendem por pressão).
2. Prenda a alavanca por baixo do tampo com os 4 parafusos M4 de cabeça chata, com o chicote virado para o lado de
   trás.
3. Apoie a placa COMEL JOY nos 3 ressaltos, com a boca do DB9 no recorte da parede de trás, e prenda com os
   3 parafusos M3 × 6.
4. Aperte os 5 fios do chicote no J2 e os fios dos botões no J3 e no J4, como na tabela.
5. Feche o tampo com os 4 parafusos M3 × 12 e cole os pés de borracha.
6. Ligue o cabo extensor: ponta **macho** no joystick, ponta **fêmea** no conector **JOYSTICK** da COMEL.

### Teste

Ligue o joystick no conector **JOYSTICK** da caixa (J7, porta 2 do C64; a tecla F10 troca para a porta 1). Com as ROMs
originais no cartão, este programa mostra cada direção:

```basic
10 PRINT PEEK(56320):GOTO 10
```

127 com a alavanca solta; 126 cima, 125 baixo, 123 esquerda, 119 direita e 111 tiro. Com as Open ROMs, teste num jogo.

## Imagens

As imagens desta pasta são geradas pelos scripts de [`render/`](render): `cenas.py` monta as peças com o modelo 3D da
placa e `fotografar.mjs` renderiza no Chrome sem tela, como o visualizador 3D do projeto.
