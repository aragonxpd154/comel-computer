# COMEL PTH - testes de bancada

Registro dos testes da primeira COMEL PTH montada, com o Raspberry Pi Pico original (RP2040), em dezembro de 2026.
O resultado final é o C64 rodando na placa, com vídeo VGA 640 × 480 a 60 Hz e teclado USB.

<p align="center">
  <img src="images/bancada/c64-rodando-rp2040.jpg" alt="COMEL PTH ligada a um monitor Samsung SyncMaster 743B com a tela do BASIC do C64 e um teclado USB" width="80%">
</p>

---

## Sumário

- [Montagem testada](#montagem-testada)
- [Resultado](#resultado)
- [Linha do tempo](#linha-do-tempo)
- [Medidas](#medidas)
- [O que aprendemos](#o-que-aprendemos)
- [Firmware de teste da VGA](#firmware-de-teste-da-vga)
- [O que ainda falta testar](#o-que-ainda-falta-testar)

---

## Montagem testada

| Item | Usado no teste |
|---|---|
| Placa | COMEL PTH, todas as etapas montadas, sem o MAX3232 (JP1 em 1-2, TTL) e sem o módulo microSD no J5 |
| Processador | Raspberry Pi Pico (RP2040), placa marcada "© 2020", em barras fêmea |
| Firmware | `comel-rp2040.uf2` com o boot2 próprio (flash a 63 MHz) e as Open ROMs embutidas |
| Fonte | 12 V no J10, LM2596T-5.0 gerando os 5 V |
| Monitor | Samsung SyncMaster 743B (17", VGA analógico) pelo J15 |
| Teclado | teclado USB ABNT2 com fio, numa das portas do J2 |
| Caixa | caixa impressa em 3D do projeto |

<table>
<tr>
<td width="50%"><img src="images/bancada/comel-pth-montada.jpg" alt="COMEL PTH montada, vista de cima, com o Pico encaixado e os LEDs de 3,3 V, 5 V e 12 V acesos"></td>
<td width="50%"><img src="images/bancada/comel-pth-na-caixa.jpg" alt="COMEL PTH dentro da caixa impressa em 3D"></td>
</tr>
<tr>
<td align="center">Placa montada: os LEDs de 3,3 V (D2), 5 V (D5) e 12 V (D6) acesos</td>
<td align="center">A placa dentro da caixa impressa</td>
</tr>
</table>

---

## Resultado

| Teste | Resultado |
|---|---|
| Fonte: 12 V, 5 V e 3,3 V (LEDs D6, D5 e D2) | ✅ |
| RP2040 a 252 MHz com o núcleo a 1,20 V | ✅ estável |
| Sincronismos no conector J15 | ✅ HSYNC ≈ 2,8 V DC e VSYNC ≈ 3,2 V DC (média), iguais no pino do Pico e no DB15 |
| Barras coloridas (firmware de teste) | ✅ 8 barras, borda e as 256 cores do RGB332 no SyncMaster 743B |
| C64 completo (`comel-rp2040.uf2`) | ✅ abre o BASIC das Open ROMs: `51199 BASIC BYTES FREE`, `PAL`, `READY.` |
| Teclado USB ABNT2 | ✅ letras, números, Enter, Esc (RUN/STOP) e as cores pelo teclado (Ctrl = C=, Tab = CTRL) |
| Programa em BASIC com `PRINT` e `GOTO` | ⚠️ roda e para com Esc (`BREAK IN 20`), mas o texto entre aspas saiu com caracteres errados; a confirmar com as ROMs originais |
| `POKE` | ⚠️ `?SYNTAX ERROR` nas Open ROMs (BASIC incompleto); com as ROMs originais no microSD, funciona |

<table>
<tr>
<td width="50%"><img src="images/bancada/teste-vga-barras.jpg" alt="Monitor com as 8 barras coloridas e o degradê de 256 cores do firmware de teste"></td>
<td width="50%"><img src="images/bancada/open-roms-syntax-error.jpg" alt="Tela do BASIC das Open ROMs respondendo SYNTAX ERROR ao comando POKE"></td>
</tr>
<tr>
<td align="center">Firmware de teste: barras coloridas a 640 × 480, 60 Hz</td>
<td align="center">Open ROMs: o <code>POKE</code> ainda não existe no BASIC delas</td>
</tr>
</table>

> As ondas que aparecem nas barras da foto são moiré da câmera do celular com a tela LCD, não defeito no sinal. No
> monitor, aperte **AUTO** uma vez para ele acertar fase, frequência e posição da imagem.

---

## Linha do tempo

1. **Primeiro firmware gravado:** o monitor ficou sem imagem e o Pico parava logo no começo.
2. **LED de diagnóstico no GP25:** o Pico piscava na entrada e apagava ao subir o clock para 252 MHz, antes do
   `vga_init()`. A 125 MHz ele seguia, os sincronismos apareciam (≈ 2,9 V DC), mas o monitor continuava "sem sinal".
   Isso é esperado: o PIO divide o clock por 25,2 MHz, então a 125 MHz a varredura cai para cerca de 15,6 kHz, metade
   dos 31,5 kHz do padrão 640 × 480.
3. **Causa do travamento a 252 MHz:** a definição `PICO_FLASH_SPI_CLKDIV=4` estava no alvo do firmware, onde não tem
   efeito. Quem configura a flash é o boot2. Com o divisor padrão, a 252 MHz a flash ficava a 126 MHz, no limite do
   chip, e o Pico travava ao subir o clock. A correção foi um boot2 próprio para o RP2040 com o divisor 4 (flash a
   63 MHz), em [`firmware/CMakeLists.txt`](../firmware/CMakeLists.txt).
4. **Firmware de teste da VGA:** barras coloridas, rodando inteiro da RAM. O LED mostrou o RP2040 estável a 252 MHz,
   e os sincronismos chegavam certos ao DB15. O primeiro monitor continuou "sem sinal"; o Samsung SyncMaster 743B
   mostrou as barras na hora. O problema estava no primeiro monitor, não na placa.
5. **Firmware completo:** com o `comel-rp2040.uf2` corrigido, o C64 abriu no SyncMaster 743B e o teclado respondeu.

---

## Medidas

Multímetro em DC, ponta preta no GND (pino 18 do Pico), placa ligada com o firmware de teste:

| Ponto | Medido | Esperado | Por quê |
|---|---|---|---|
| Pino 19 do Pico (GP14, HSYNC) | 2,8 V | 2,8 a 3 V | o pulso fica baixo 96 de 800 ciclos: 3,2 V × 0,88 |
| Pino 20 do Pico (GP15, VSYNC) | 3,2 V | ≈ 3,2 V | o pulso fica baixo 2 de 525 linhas |
| Pino 13 do DB15 (J15) | 2,8 V | igual ao pino 19 | passa pelo R9 (100 Ω) |
| Pino 14 do DB15 (J15) | 3,2 V | igual ao pino 20 | passa pelo R10 (100 Ω) |

A média em DC mostra que o sincronismo está chaveando, mas não mede a frequência. Com um multímetro com função Hz ou
um osciloscópio, o certo é **31,5 kHz** no pino 13 e **60 Hz** no pino 14.

---

## O que aprendemos

- **"© 2020" na placa do Pico não é a idade do chip.** Está impresso em todo Raspberry Pi Pico. A revisão do silício
  vem gravada no próprio RP2040 (RP2-B0, B1 ou B2). O RP2040 desse teste rodou os 252 MHz sem problema.
- **No RP2040, os 252 MHz dependem da flash mais lenta.** O divisor da flash só vale no boot2.
- **Nem todo monitor aceita o sinal.** Se o firmware de teste piscar o LED uma vez por segundo e os sincronismos
  estiverem certos no DB15, teste outro monitor antes de mexer na placa.
- **Chip esquentando nunca é overclock.** Durante a investigação, um Pico esquentou num teste a 151,2 MHz. O RP2040
  não aquece de forma perceptível nessa frequência: chip quente é corrente demais (curto, ponta de prova escorregando
  entre pinos vizinhos, ou mais de 3,3 V num GPIO). Desligue e meça a placa sem o Pico antes de encaixar outro.
- **As Open ROMs servem para ligar e testar.** Para o BASIC completo (`POKE`, `PEEK`, strings), use as ROMs originais
  no microSD.

---

## Firmware de teste da VGA

O teste está em [`firmware/tests/vga/teste_vga.c`](../firmware/tests/vga/teste_vga.c) e sai pronto em
[`firmware/bin`](../firmware/bin):

| Pico | Arquivo |
|---|---|
| Pico 2 (RP2350) | [`comel-teste-vga.uf2`](../firmware/bin/comel-teste-vga.uf2) |
| Pico (RP2040) | [`comel-teste-vga-rp2040.uf2`](../firmware/bin/comel-teste-vga-rp2040.uf2) |

Ele só liga o vídeo: sem USB, sem microSD e sem o emulador, e roda inteiro da RAM. O LED do Pico diz onde está:

| LED | Significado |
|---|---|
| 3 piscadas rápidas e apaga | travou ao subir para 252 MHz: problema no Pico |
| 3 piscadas, aceso 1 s, depois pisca 1 vez por segundo | 252 MHz estável e VGA ligada; se o monitor não mostra as barras, procure entre o pino e o monitor |
| não pisca | a gravação não pegou ou o Pico não liga |

---

## O que ainda falta testar

- ROMs originais no microSD (módulo no J5, pasta `/c64` com `basic.bin`, `kernal.bin` e `chargen.bin`).
- Vírgula e aspas no teclado ABNT2: nas Open ROMs a vírgula aparece como ponto e o texto entre aspas sai errado;
  conferir com as ROMs originais.
- Som (SID) no J6, joystick no DB9, a segunda porta USB e LOAD/SAVE no microSD.
- Pico 2 (RP2350) na mesma placa.
- Serial com a TSDA 4011R1 (J3/J4).
