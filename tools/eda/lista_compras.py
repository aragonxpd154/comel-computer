#!/usr/bin/env python3
"""
COMEL PTH - lista de compras por etapa (CSV para marcar o que já foi comprado).

Cada etapa liga e testa sozinha, então dá para comprar e montar aos poucos.
Gera hardware/comel-pth/fab/comel-pth-lista-de-compras.csv a partir de designs.py.

    python3 tools/eda/lista_compras.py
"""
import csv
import sys
from collections import OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from designs import COMEL_PTH_PARTS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]

ETAPAS = [
    ("1", "Energia (fonte única de 12 V)", "J10 JP2 F2 D8 D4 C15 C16 R30 D6 U4 L1 D7 C13 C14 D3 R29 D5"),
    ("2", "Pico", "U1 D1 C10 C11 C12 R28 D2 SW1"),
    ("3", "Vídeo VGA (monitor)", "R1 R2 R3 R4 R5 R6 R7 R8 R9 R10 J15"),
    ("4", "Teclado USB", "R11 R12 R13 R14 F1 C17 J2 J8"),
    ("5", "Som", "R20 R21 R22 C7 C8 C9 J6"),
    ("6", "microSD", "J5"),
    ("7", "Joystick", "R23 R24 R25 R26 R27 J7"),
    ("8", "Tela de 7\" (opcional)", "F3 J12 J1"),
    ("9", "Serial da TSDA (opcional)", "J3 JP1 J11 U2 C1 C2 C3 C4 C5 J4"),
    ("10", "Caixa e acabamento", "J13 J14 R31"),
]

# O que vai fora da placa, por etapa (descrição, quantidade)
FORA = {
    "0": [("Placa COMEL PTH fabricada (Gerbers em hardware/comel-pth/fab), 2 camadas, 1,6 mm", "1"),
          ("Ferro de solda 30 a 60 W com ponta fina, estanho 0,8 mm com fluxo, sugador ou malha", "1"),
          ("Multímetro", "1")],
    "1": [("Fonte 12 V / 2 A com plug P4 5,5 × 2,1 mm, centro positivo (a única fonte do projeto)", "1"),
          ("Jumper 2,54 mm para o JP2 (enquanto não houver chave no painel)", "1"),
          ("Dissipador para TO-220 pequeno + pasta térmica (recomendado para o U4)", "1")],
    "2": [("Barra de pinos fêmea 1×20, 2,54 mm (soquete do Pico)", "2"),
          ("Barra de pinos macho 1×20, 2,54 mm (se o Pico vier sem pinos)", "2"),
          ("Cabo micro-USB de dados (gravar o firmware)", "1")],
    "3": [("Monitor com entrada VGA (um de 11,6\" já basta) e cabo VGA macho-macho", "1")],
    "4": [("Teclado USB (ABNT2 ou US)", "1")],
    "5": [("Jack P2 3,5 mm fêmea estéreo de painel, com porca", "1"),
          ("Cabo com conector JST-XH 3 vias fêmea (ou alojamento + terminais crimpados)", "1"),
          ("Caixinha de som amplificada ou fone", "1")],
    "6": [("Módulo leitor de cartão microSD SPI (6 pinos: GND VCC MISO MOSI SCK CS, alimentado em 5 V)", "1"),
          ("Jumpers fêmea-fêmea de 20 cm", "6"),
          ("Cartão microSD até 32 GB (FAT32)", "1")],
    "7": [("Joystick Atari / C64 (DB9) ou Mega Drive em modo simples", "1")],
    "8": [("Tela de 7\" 800×480 com controladora PCB800099 (entrada VGA)", "1"),
          ("Cabo flat 10 vias com 2 conectores IDC 2×5 (comprimento até a controladora)", "1"),
          ("Cabo JST-XH 2 vias até a entrada de 12 V da controladora", "1")],
    "9": [("Soquete DIP-16 (se for montar o MAX3232)", "1"),
          ("Jumper 2,54 mm para o JP1", "1"),
          ("Cabos JST-XH 2 e 3 vias até a TSDA 4011R1", "2")],
    "10": [("Chave gangorra KCD1 2 terminais (recorte 19 × 13 mm) + 2 jumpers fêmea até o JP2", "1"),
           ("LED vermelho 5 mm + cabo JST-XH 2 vias (painel da frente)", "1"),
           ("Caixa impressa em 3D (base, tampa e pino do reset, STLs em case/impressao-3d/stl), PETG ou PLA, cerca de 200 g", "1"),
           ("Parafuso M3 × 6 mm autoatarraxante para plástico (placa nos pinos da caixa)", "4"),
           ("Parafuso M3 × 10 mm autoatarraxante, cabeça chata (tampa da caixa)", "4")],
}

# Nome de loja para os conectores e peças que não são R, C ou LED
PECA = {
    "J10": "Jack P4 fêmea 90° para placa, 5,5 × 2,1 mm (tipo DC-005, 3 terminais)",
    "JP2": "Barra de pinos macho 1×2, 2,54 mm",
    "D8": "Diodo Schottky 1N5822 (3 A 40 V)",
    "D7": "Diodo Schottky 1N5822 (3 A 40 V)",
    "U4": "CI regulador LM2596T-5.0 (TO-220 de 5 terminais)",
    "L1": "Indutor de potência 33 µH 3 A radial (Ø até 12 mm, passo 5 mm)",
    "U1": "Raspberry Pi Pico 2 (RP2350) ou Raspberry Pi Pico (RP2040); a versão W também serve",
    "D1": "Diodo Schottky 1N5819 (1 A 40 V)",
    "D3": "Diodo TVS P6KE6.8CA",
    "D4": "Diodo TVS P6KE15CA",
    "F1": "Fusível PTC rearmável radial 1 A, terminais finos",
    "F2": "Fusível PTC rearmável radial 2 A, terminais finos (entrada de 12 V)",
    "F3": "Fusível PTC rearmável radial 1 A, terminais finos (saída da tela)",
    "SW1": "Chave táctil 6×6 mm, 4 terminais",
    "J15": "Conector VGA DB15 fêmea 90° para placa (3 fileiras, com abas de fixação)",
    "J1": "Conector box header IDC macho 2×5 (10 pinos), 2,54 mm",
    "J2": "Conector USB-A fêmea 90° para placa (4 pinos + 2 abas)",
    "J8": "Conector USB-A fêmea 90° para placa (4 pinos + 2 abas)",
    "J7": "Conector DB9 macho 90° para placa (com abas de fixação)",
    "J5": "Barra de pinos macho 1×6, 2,54 mm",
    "JP1": "Barra de pinos macho 1×3, 2,54 mm",
    "J6": "Conector JST-XH 3 vias macho para placa (B3B-XH-A)",
    "J3": "Conector JST-XH 3 vias macho para placa (B3B-XH-A)",
    "J4": "Conector JST-XH 3 vias macho para placa (B3B-XH-A)",
    "J11": "Conector JST-XH 2 vias macho para placa (B2B-XH-A)",
    "J12": "Conector JST-XH 2 vias macho para placa (B2B-XH-A)",
    "J13": "Conector JST-XH 2 vias macho para placa (B2B-XH-A)",
    "J14": "Conector JST-XH 2 vias macho para placa (B2B-XH-A)",
    "U2": "CI MAX3232 DIP-16",
}

DICAS = {
    "499": "1 %; 510 Ω serve no lugar",
    "2k": "1 %; 2k2 serve no lugar",
    "27": "27 Ω (ou 22 Ω)",
    "MF-RHT100": "MF-RHT100 (Bourns) ou RXEF090; terminal de no máximo 0,65 mm (furo de 0,71 mm)",
    "MF-RHT200": "MF-RHT200 (Bourns), 16 V; terminal de no máximo 0,65 mm (furo de 0,71 mm)",
    "P6KE6.8CA": "TVS bidirecional 600 W (P6KE6V8CA)",
    "P6KE15CA": "TVS bidirecional 600 W",
    "LM2596T-5.0": "versão 5.0 fixa (não a ADJ); com dissipador se passar de 1 A",
    "1N5822": "3 A; 1N5820 ou SR360 servem",
    "33u/3A": "corrente de 3 A ou mais",
    "470u/16V": "105 °C, baixa ESR",
    "470u/25V": "105 °C, baixa ESR",
    "MAX3232": "MAX3232CPE (DIP-16), 3,3 V",
}


def main():
    by_ref = {p.ref: p for p in COMEL_PTH_PARTS}
    usadas = set()
    linhas = []
    for etapa, nome, refs in [("0", "Antes de começar", "")] + ETAPAS:
        grupos: "OrderedDict[tuple, list]" = OrderedDict()
        for r in refs.split():
            p = by_ref[r]
            usadas.add(r)
            fp = p.fp.split(":")[1]
            if fp.startswith("R_Axial"):
                desc = f"Resistor {p.value}{'' if p.value[-1].isalpha() else ' Ω'} 1/4 W filme metálico"
            elif fp.startswith("C_Disc"):
                desc = f"Capacitor cerâmico disco {p.value.replace('n', ' nF')} 50 V ({'104' if p.value == '100n' else '103'})"
            elif fp.startswith("CP_Radial"):
                desc = f"Capacitor eletrolítico {p.value.replace('u/', ' µF / ')} radial"
            elif p.lib.startswith("Device:LED"):
                desc = f"LED {p.value.lower()} 5 mm difuso"
            else:
                desc = PECA.get(r, p.desc.split(" — ")[0])
            val = p.value if fp.startswith(("R_", "C_", "CP_", "LED", "D_")) or r.startswith(("F", "U2")) else ""
            if r == "U1":
                val = "Pico 2 ou Pico"
            if r in ("U4", "L1", "D7", "D8"):
                val = p.value
            grupos.setdefault((val, desc), []).append(r)
        for (val, desc), rs in grupos.items():
            linhas.append([etapa, nome, len(rs), val, desc, DICAS.get(val, ""), " ".join(rs), ""])
        for desc, q in FORA.get(etapa, []):
            linhas.append([etapa, nome, q, "", desc, "fora da placa", "", ""])
    faltando = {p.ref for p in COMEL_PTH_PARTS} - usadas - {r for r in by_ref if r.startswith(("TP", "H"))}
    if faltando:
        raise SystemExit(f"peças sem etapa: {sorted(faltando)}")
    out = ROOT / "hardware/comel-pth/fab/comel-pth-lista-de-compras.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Etapa", "Bloco", "Qtd", "Valor", "Peça", "Observação", "Referências", "Comprado"])
        w.writerows(linhas)
    print(f"✓ {out.relative_to(ROOT)}: {len(linhas)} linhas em {len(ETAPAS)} etapas")


if __name__ == "__main__":
    main()
