# COMEL com o Raspberry Pi Pico (RP2040)

As placas COMEL (SMD) e COMEL PTH foram desenhadas para o **Raspberry Pi Pico 2 (RP2350)**, mas aceitam também o
**Raspberry Pi Pico original (RP2040)**. Os dois têm o mesmo tamanho, os mesmos 40 pinos e o mesmo mapa de GPIO,
então a placa é a mesma: só muda o arquivo de firmware.

Este guia explica qual Pico escolher, como gravar, como compilar e o que muda por dentro.

---

## Sumário

- [Qual Pico usar](#qual-pico-usar)
- [O que muda entre o Pico 2 e o Pico](#o-que-muda-entre-o-pico-2-e-o-pico)
- [Gravar o firmware no Pico (RP2040)](#gravar-o-firmware-no-pico-rp2040)
- [Primeiro teste com monitor VGA](#primeiro-teste-com-monitor-vga)
- [Compilar o firmware do RP2040](#compilar-o-firmware-do-rp2040)
- [Mapa de pinos](#mapa-de-pinos)
- [Como o firmware se adapta ao RP2040](#como-o-firmware-se-adapta-ao-rp2040)
- [Problemas comuns](#problemas-comuns)

---

## Qual Pico usar

| Placa | Funciona? | Arquivo | Observação |
|---|:---:|---|---|
| **Raspberry Pi Pico 2** (RP2350) | ✅ recomendado | [`firmware/bin/comel.uf2`](../firmware/bin/comel.uf2) | Mais RAM (520 KB) e FPU: o emulador sobra com folga |
| **Raspberry Pi Pico** (RP2040) | ✅ | [`firmware/bin/comel-rp2040.uf2`](../firmware/bin/comel-rp2040.uf2) | O mais fácil de achar no Brasil. Ver as diferenças abaixo |
| Pico W / Pico 2 W | ✅ | o mesmo `.uf2` da versão sem W | O Wi-Fi fica desligado (o firmware não usa GP23, GP24, GP25 nem GP29) |
| Clones no formato do Pico (40 pinos, mesma pinagem) | ⚠️ | conforme o chip | Confira se a pinagem é idêntica à do Pico oficial e se a flash tem pelo menos 2 MB |
| RP2040-Zero, Tiny2040, XIAO RP2040 e outros formatos | ❌ | - | Outro formato e outra pinagem: não encaixam na placa |

**Como saber qual é o seu:** o chip do Pico 2 tem a inscrição **RP2350**; o do Pico tem **RP2040**. Ao gravar
(BOOTSEL), o disco que aparece no computador se chama `RP2350` ou `RPI-RP2`.

> **"© 2020" não é a idade do chip.** Essa marca está impressa na placa de todo Raspberry Pi Pico, inclusive nos
> fabricados anos depois: é o ano do projeto da placa. A revisão do silício vem gravada no próprio chip, abaixo de
> "RP2040": **RP2‑B0**, **RP2‑B1** ou **RP2‑B2**. As revisões corrigem defeitos (o B2 corrige erratas do USB), mas
> todas rodam os 252 MHz do COMEL com o núcleo a 1,20 V.

> O firmware errado não estraga nada: o Pico simplesmente não aceita o arquivo, ou não liga o vídeo. Basta gravar o
> arquivo certo.

---

## O que muda entre o Pico 2 e o Pico

| | Pico 2 (RP2350) | Pico (RP2040) |
|---|---|---|
| Processador | 2 × Cortex-M33 com FPU | 2 × Cortex-M0+ |
| Clock usado pelo COMEL | 252 MHz (núcleo a 1,15 V) | 252 MHz (núcleo a 1,20 V) |
| RAM | 520 KB, programa inteiro roda da RAM | 264 KB, programa roda da flash; o 6502 e o VIC-II são copiados para a RAM |
| PIO | 3 blocos: USB no PIO0, VGA no PIO2 | 2 blocos: USB no PIO0, VGA no PIO1 |
| VGA | 640 × 480 a 60 Hz, 256 cores | igual |
| 2 × USB host (teclado) | sim | sim |
| Som (reSID) | 32 kHz | 24 kHz (mais leve para o Cortex-M0+) |
| microSD, joystick, serial | sim | sim |
| Velocidade do C64 | 100 % com folga | 100 % no BASIC e na maioria dos jogos; programas muito pesados (demos com muito SID e sprites) podem ficar um pouco mais lentos |
| Arquivo | `comel.uf2` | `comel-rp2040.uf2` |

A placa, os componentes, a fonte e a caixa são os mesmos.

---

## Gravar o firmware no Pico (RP2040)

1. **Segure o botão BOOTSEL** do Pico.
2. Com o botão apertado, ligue o cabo micro-USB do Pico no computador. Pode soltar o botão depois que ele conectar.
   A placa COMEL pode estar desligada: o Pico é alimentado pelo próprio cabo.
3. Aparece um disco chamado **`RPI-RP2`**.
4. Copie para ele o arquivo [`firmware/bin/comel-rp2040.uf2`](../firmware/bin/comel-rp2040.uf2)
   (arraste ou `cp firmware/bin/comel-rp2040.uf2 /media/$USER/RPI-RP2/`).
5. O disco some sozinho e o Pico reinicia já no C64.

Para voltar ao modo de gravação depois, é só repetir: BOOTSEL apertado ao ligar o cabo. Não é preciso apagar nada antes.

> **Cabo:** precisa ser cabo de **dados**. Muitos cabos micro-USB de carregador só têm os fios de energia e o disco
> `RPI-RP2` nunca aparece.

---

## Primeiro teste com monitor VGA

Na **COMEL PTH**, o conector **J15** (VGA fêmea na borda traseira) liga direto num monitor comum. Para o primeiro teste
basta montar as etapas 1, 2 e 3 do [guia da COMEL PTH](comel-pth.md):

1. Pico gravado e encaixado na placa (o pino 1, marcado na serigrafia, do lado do USB).
2. Fonte de 12 V (2 A, plug P4 com centro positivo) no jack **J10**, com o jumper no **JP2**. A placa gera os 5 V.
3. Cabo VGA do **J15** até o monitor.
4. Ligue a fonte: acendem o LED amarelo do 12 V (D6), o verde do 5 V (D5) e o verde do 3,3 V (D2), e em 1 ou 2 segundos aparece a
   tela azul do C64:

```
    **** COMMODORE 64 BASIC V2 ****
 64K RAM SYSTEM  38911 BASIC BYTES FREE
READY.
```

(Com as Open ROMs a mensagem de abertura é diferente, mas a tela azul com o `READY.` é a mesma.)

**J1 ou J15, nunca os dois ao mesmo tempo.** O J1 (IDC 2×5) leva o mesmo sinal para a controladora da tela de 7". Os dois
estão em paralelo: com a tela e o monitor ligados juntos, cada um recebe metade da tensão e a imagem fica escura.

O monitor precisa aceitar **640 × 480 a 60 Hz**, o modo VGA padrão. Praticamente todo monitor com entrada VGA aceita;
TVs com entrada "PC" também. Adaptadores VGA → HDMI ativos funcionam na maioria dos casos.

---

## Compilar o firmware do RP2040

Só é preciso compilar se você mudar o código; os dois `.uf2` prontos ficam em [`firmware/bin`](../firmware/bin).

### Ferramentas (Ubuntu / Zorin OS)

```bash
sudo apt install cmake ninja-build gcc-arm-none-eabi libnewlib-arm-none-eabi libstdc++-arm-none-eabi-newlib python3 git
cd firmware
bash scripts/deps.sh          # baixa pico-sdk 2.2.0 (com TinyUSB) e Pico-PIO-USB 0.7.3 em firmware/deps/
```

### Compilar

```bash
# Pico (RP2040)
cmake -B build-rp2040 -G Ninja -DCOMEL_CHIP=rp2040
cmake --build build-rp2040
# resultado: build-rp2040/comel-rp2040.uf2

# Pico 2 (RP2350), o padrão
cmake -B build -G Ninja
cmake --build build
# resultado: build/comel.uf2
```

Pelo Makefile da raiz do repositório: `make firmware` gera os dois e copia para `firmware/bin/`.

As pastas `build/` e `build-rp2040/` são independentes: dá para manter as duas versões compiladas lado a lado.

### Opções

| Onde | Opção | Efeito |
|---|---|---|
| `cmake -DCOMEL_CHIP=` | `rp2350` (padrão) ou `rp2040` | Escolhe o chip, a placa do pico-sdk e o nome do arquivo |
| `CMakeLists.txt` | `KBD_LAYOUT=KBD_LAYOUT_ABNT2` ou `KBD_LAYOUT_US` | Layout do teclado USB |
| `CMakeLists.txt` | `PAL=1` | C64 PAL (50 Hz), como o original europeu e brasileiro |
| [`src/comel_board.h`](../firmware/src/comel_board.h) | `AUDIO_RATE` | Taxa do som (24 kHz no RP2040, 32 kHz no RP2350) |

---

## Mapa de pinos

Igual nos dois Picos (arquivo [`firmware/pinagem.h`](../firmware/pinagem.h)):

| GPIO | Função | GPIO | Função |
|---|---|---|---|
| GP0 / GP1 | UART0 TX / RX → TSDA | GP16 a GP19 | microSD (MISO, CS, SCK, MOSI) |
| GP2 / GP3 | USB 2 D+ / D- | GP20 | áudio PWM (SID) |
| GP4 / GP5 | USB 1 D+ / D- | GP21 / GP22 | joystick cima / baixo |
| GP6 a GP13 | VGA B0 B1 G0 G1 G2 R0 R1 R2 | GP26 / GP27 / GP28 | joystick esquerda / direita / tiro |
| GP14 / GP15 | VGA HSYNC / VSYNC | VSYS | 5 V da placa pelo 1N5819 |
| GP23, GP24, GP25, GP29 | livres (uso interno do Pico / Pico W) | 3V3 | 3,3 V do regulador do Pico |

### Pinagem do VGA (J15, DB15 fêmea)

| Pino | Sinal | Pino | Sinal |
|---|---|---|---|
| 1 | vermelho (R) | 6, 7, 8, 10 | GND (retorno de R, G, B e sincronismo) |
| 2 | verde (G) | 13 | HSYNC |
| 3 | azul (B) | 14 | VSYNC |
| 5 | GND | 4, 9, 11, 12, 15 | não ligados (sem DDC) |

As cores saem de um DAC de resistores (RGB332, 256 cores): 0,7 V em 75 Ω, o nível padrão do VGA.

---

## Como o firmware se adapta ao RP2040

Tudo fica em [`firmware/CMakeLists.txt`](../firmware/CMakeLists.txt) e
[`firmware/src/comel_board.h`](../firmware/src/comel_board.h), controlado pela opção `COMEL_CHIP` (que define
`COMEL_RP2040` no código):

- **VGA no PIO1.** O RP2040 tem só PIO0 e PIO1. O USB host (Pico-PIO-USB) usa o PIO0 inteiro; as três máquinas de
  estado da VGA (HSYNC, VSYNC, RGB) vão para o PIO1. A lista de linhas em anel com 2 canais de DMA é a mesma: a CPU não
  participa da varredura do vídeo.
- **Memória.** No RP2350 o programa inteiro é copiado para a RAM no boot. No RP2040 não cabe (264 KB para tudo), então
  o programa roda da flash e o linker script [`config/rp2040/memmap_comel.ld`](../firmware/config/rp2040/memmap_comel.ld)
  copia para a RAM o código do 6502 (`cpu.cpp`) e do VIC-II (`vic.cpp`), que rodam milhões de vezes por segundo. As
  rotinas de VGA e de áudio já ficam na RAM por `__not_in_flash_func`. Sobram cerca de 8 KB de RAM livre.
- **Clock.** 252 MHz nos dois: é 10 × 25,2 MHz (pixel do VGA) e 21 × 12 MHz (USB). No RP2040 a tensão do núcleo sobe
  para 1,20 V, como fazem os projetos de vídeo conhecidos (PicoDVI, MCUME) nessa frequência.
- **Flash a 63 MHz.** Como o programa roda da flash, o boot2 próprio (`comel_boot2_rp2040`) usa o divisor 4 na SPI da
  flash. Com o divisor padrão (2), a 252 MHz a flash ficaria a 126 MHz, no limite do chip, e o Pico pode travar logo
  ao subir o clock, antes do `vga_init()`. A definição `PICO_FLASH_SPI_CLKDIV` só vale no alvo do boot2.
- **Som a 24 kHz.** O Cortex-M0+ não tem FPU nem a mesma velocidade de multiplicação do M33; baixar a taxa do reSID
  de 32 para 24 kHz alivia o núcleo 1 sem perder o caráter do SID (o filtro e as formas de onda continuam iguais).
- **ROMs do microSD** são lidas direto no lugar final, sem buffer extra.

---

## Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| O disco `RPI-RP2` não aparece | cabo só de carga, ou BOOTSEL solto antes de conectar | Troque o cabo; segure o BOOTSEL **antes** de ligar o cabo |
| Copiei o `.uf2` e nada acontece | arquivo do outro chip (`comel.uf2` num RP2040) | Use `comel-rp2040.uf2` no Pico, `comel.uf2` no Pico 2 |
| Monitor diz "sem sinal" | VGA sem 5 V na placa, cabo no J1 em vez do J15, ou resistores R9/R10 faltando | Confira 5 V no TP1, LED D2 aceso e os sincronismos (TP4 = HSYNC) |
| Imagem escura ou cores fracas | tela de 7" e monitor ligados juntos | Desligue um dos dois (J1 ou J15) |
| Cores trocadas | resistor do DAC trocado | R1/R4 = 499 Ω, R2/R5 = 1 kΩ, R3/R6 = 2 kΩ, R7 = 390 Ω, R8 = 820 Ω |
| Teclado não responde | teclado consome mais de 100 mA ou é "gamer" com várias interfaces | Teste outro teclado; F1 (polyfuse) pode estar aberto por curto, espere esfriar |
| Pico reinicia ou trava ao ligar | fonte fraca ou queda no 5 V | Fonte de 12 V com pelo menos 2 A; confira 4,9 a 5,2 V no TP1 com tudo ligado |
| Trava logo depois de piscar, antes do vídeo (RP2040) | flash rápida demais a 252 MHz | Compile a versão atual: o boot2 próprio põe a flash a 63 MHz. Para testar, grave um firmware que só pisca o LED a 252 MHz |
| O chip do Pico esquenta | corrente demais: curto, ou mais de 3,3 V em algum GPIO. Overclock não esquenta o RP2040 | Desligue já. Sem o Pico no soquete e com a placa ligada, meça cada pino de GPIO do soquete: nenhum pode passar de 3,3 V. Meça também 3V3 (pino 36) contra GND: não pode ser curto. Só então coloque outro Pico |
| Monitor diz "sem sinal" com o clock em 125 MHz | o PIO divide o clock por 25,2 MHz: em 125 MHz a varredura cai para 15,6 kHz | Normal. A VGA 640 × 480 precisa dos 252 MHz (31,5 kHz de varredura horizontal) |
| Nada acende | fonte com polaridade invertida, jumper do JP2 faltando ou chave desligada | Use fonte com centro positivo; o D8 bloqueia a inversão sem queimar nada |
| Som falhando no RP2040 | programa muito pesado | Normal em alguns demos; no Pico 2 não acontece |
| `?SYNTAX ERROR` no `POKE` | as Open ROMs ainda não têm o BASIC completo | Coloque as ROMs originais no microSD (`/c64/basic.bin`, `kernal.bin`, `chargen.bin`) |
| Não sei se o problema é o Pico, a placa ou o monitor | - | Grave o [`comel-teste-vga-rp2040.uf2`](../firmware/bin/comel-teste-vga-rp2040.uf2) e siga o LED: ver [`testes-bancada.md`](testes-bancada.md#firmware-de-teste-da-vga) |

Mais detalhes do firmware (teclas, LOAD/SAVE, teste no PC): [`firmware/README.md`](../firmware/README.md).
O registro do primeiro teste na placa com o RP2040 está em [`testes-bancada.md`](testes-bancada.md).
