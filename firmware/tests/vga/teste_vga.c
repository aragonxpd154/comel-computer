/*
 * COMEL - firmware de teste da VGA (barras coloridas). GPL-3.0.
 *
 * Só liga o vídeo: sem USB, sem microSD e sem o emulador. Roda inteiro da RAM, então a
 * flash não participa depois do boot. Serve para separar um problema do Pico, do firmware
 * ou da placa / do monitor.
 *
 * LED do Pico (GP25):
 *   3 piscadas rápidas, depois apaga            -> travou ao subir para 252 MHz (Pico)
 *   3 piscadas, aceso 1 s, pisca 1x por segundo -> 252 MHz estável e VGA ligada
 *   não pisca                                  -> gravação não pegou ou o Pico não liga
 *
 * Tela: 8 barras (branco, amarelo, ciano, verde, magenta, vermelho, azul, preto) com
 * borda branca e, embaixo, as 256 cores do RGB332 em sequência.
 */
#include "pico/stdlib.h"
#include "hardware/vreg.h"
#include "hardware/clocks.h"
#include "vga.h"

#define LED 25

static void pisca(int n, int ms) {
    for (int i = 0; i < n; i++) {
        gpio_put(LED, 1); sleep_ms(ms);
        gpio_put(LED, 0); sleep_ms(ms);
    }
}

int main(void) {
    gpio_init(LED);
    gpio_set_dir(LED, GPIO_OUT);
    pisca(3, 120);
    sleep_ms(500);

#if defined(COMEL_RP2040)
    vreg_set_voltage(VREG_VOLTAGE_1_20);
#else
    vreg_set_voltage(VREG_VOLTAGE_1_15);
#endif
    sleep_ms(10);
    set_sys_clock_khz(VGA_SYS_KHZ, true);
    gpio_put(LED, 1); sleep_ms(1000);
    gpio_put(LED, 0); sleep_ms(500);

    vga_init();
    static const uint8_t barra[8] = { 0xFF, 0xFC, 0x1F, 0x1C, 0xE3, 0xE0, 0x03, 0x00 };
    for (int y = 0; y < VGA_H; y++) {
        uint8_t *l = vga_line(y);
        for (int x = 0; x < VGA_W; x++) {
            uint8_t c = barra[x / (VGA_W / 8)];
            if (y < 2 || y >= VGA_H - 2 || x < 2 || x >= VGA_W - 2) c = 0xFF;
            if (y >= 200) c = (uint8_t)(x * 256 / VGA_W);
            l[x] = c;
        }
    }
    for (;;) pisca(1, 500);
}
