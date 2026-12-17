"""Fonte única da verdade do projeto (netlist + valores + footprints).

Tudo o que está em hardware/ é GERADO a partir deste arquivo:
    python3 tools/build_all.py

COMEL — "Commodore" ligado na rede, numa placa só: Raspberry Pi Pico 2 emulando o C64,
        vídeo VGA RGB332 para a tela de 7", 2 portas USB host (teclado), microSD, áudio (SID), joystick,
        serial até a TSDA 4011R1 (Digi Connect ME) e a distribuição de energia da
        Mean Well RD-35A (5 V / 12 V) com TVS, polyfuse e LED em cada trilho.
        Só a fonte fica fora da placa.

Convenção de pinos (bibliotecas KiCad):
  Device:R / C / C_Polarized : 1 = topo (+ no eletrolítico), 2 = base
  Device:D / LED / Schottky  : 1 = catodo (K), 2 = anodo (A)
  Transistor_FET:BSS138      : 1 = G, 2 = S, 3 = D
  Jumper:SolderJumper_3      : 1 = A, 2 = comum, 3 = B   (fechado de fábrica 1-2)
"""
from dataclasses import dataclass


@dataclass
class Part:
    ref: str
    lib: str
    value: str
    fp: str
    pins: dict
    desc: str = ""
    note: str = ""
    mpn: str = ""
    dnp: bool = False


R0805 = "Resistor_SMD:R_0805_2012Metric"
C0805 = "Capacitor_SMD:C_0805_2012Metric"
XH = "Connector_JST:JST_XH_B{n}B-XH-A_1x{n:02d}_P2.50mm_Vertical"
OPC = "opcional"


def R(ref, val, a, b, desc="", note="", fp=R0805, dnp=False):
    return Part(ref, "Device:R", val, fp, {"1": a, "2": b}, desc or "Resistor 0805 1 %", note, dnp=dnp)


def C(ref, val, a, b, desc="", note="", fp=C0805, dnp=False):
    return Part(ref, "Device:C", val, fp, {"1": a, "2": b}, desc or "Capacitor cerâmico 0805 X7R", note, dnp=dnp)


def jst(ref, n, nets, val, desc):
    return Part(ref, f"Connector_Generic:Conn_01x{n:02d}", val, XH.format(n=n),
                {str(i + 1): net for i, net in enumerate(nets)}, desc, mpn=f"B{n}B-XH-A")


# =============================================================================
#  COMEL — placa única (132 × 64 mm)
# =============================================================================
PICO_PINS = {
    "1": "TSDA_TX", "2": "UART_RX", "3": "GND", "4": "USB2_DP_IO", "5": "USB2_DM_IO",
    "6": "USB1_DP_IO", "7": "USB1_DM_IO", "8": "GND",
    "9": "VGA_B0", "10": "VGA_B1", "11": "VGA_G0", "12": "VGA_G1", "13": "GND",
    "14": "VGA_G2", "15": "VGA_R0", "16": "VGA_R1", "17": "VGA_R2", "18": "GND",
    "19": "VGA_HS_IO", "20": "VGA_VS_IO",
    "21": "SD_MISO", "22": "SD_CS", "23": "GND", "24": "SD_SCK", "25": "SD_MOSI",
    "26": "AUDIO_PWM", "27": "JOY_UP", "28": "GND", "29": "JOY_DOWN", "30": "RUN",
    "31": "JOY_LEFT", "32": "JOY_RIGHT", "33": "GND", "34": "JOY_FIRE", "35": None,
    "36": "+3V3", "37": None, "38": "GND", "39": "VSYS", "40": None,
}

COMEL_PARTS = [
    Part("U1", "COMEL:RaspberryPi_Pico2", "Pico 2", "COMEL:RaspberryPi_Pico_Socket",
         PICO_PINS, "Raspberry Pi Pico 2 (RP2350) ou Pico (RP2040) + 2 barras fêmea 1×20 de 2,54 mm — emulador C64"),

    # ---------------- vídeo VGA RGB332 (DAC de resistores para 75 Ω) ----------------
    R("R1", "499", "VGA_R2", "VGA_R", "DAC vermelho — bit 2 (MSB)"),
    R("R2", "1k", "VGA_R1", "VGA_R", "DAC vermelho — bit 1"),
    R("R3", "2k", "VGA_R0", "VGA_R", "DAC vermelho — bit 0"),
    R("R4", "499", "VGA_G2", "VGA_G", "DAC verde — bit 2 (MSB)"),
    R("R5", "1k", "VGA_G1", "VGA_G", "DAC verde — bit 1"),
    R("R6", "2k", "VGA_G0", "VGA_G", "DAC verde — bit 0"),
    R("R7", "390", "VGA_B1", "VGA_B", "DAC azul — bit 1 (MSB)"),
    R("R8", "820", "VGA_B0", "VGA_B", "DAC azul — bit 0"),
    R("R9", "100", "VGA_HS_IO", "VGA_HS", "Série do sincronismo horizontal"),
    R("R10", "100", "VGA_VS_IO", "VGA_VS", "Série do sincronismo vertical"),
    Part("J1", "Connector_Generic:Conn_02x05_Odd_Even", "VGA → TELA", "Connector_IDC:IDC-Header_2x05_P2.54mm_Vertical",
         {"1": "VGA_R", "2": "GND", "3": "VGA_G", "4": "GND", "5": "VGA_B", "6": "GND",
          "7": "VGA_HS", "8": "VGA_VS", "9": "GND", "10": None},
         "Cabeçalho IDC 2×5 — cabo flat até a entrada VGA (J4) da controladora PCB800099"),

    # ---------------- 2 × USB host (teclado) pelo PIO — Pico-PIO-USB ----------------
    Part("J2", "Connector:USB_A_Stacked", "USB 1 | USB 2", "Connector_USB:USB_A_Wuerth_61400826021_Horizontal_Stacked",
         {"1": "VBUS", "2": "USB1_DM", "3": "USB1_DP", "4": "GND",
          "5": "VBUS", "6": "USB2_DM", "7": "USB2_DP", "8": "GND", "9": "GND"},
         "USB-A duplo empilhado, 90° — teclado USB (e mouse/joystick USB no firmware)", mpn="61400826021"),
    R("R11", "27", "USB1_DP_IO", "USB1_DP", "Série D+ da USB 1 (GP4)"),
    R("R12", "27", "USB1_DM_IO", "USB1_DM", "Série D− da USB 1 (GP5)"),
    R("R13", "27", "USB2_DP_IO", "USB2_DP", "Série D+ da USB 2 (GP2)"),
    R("R14", "27", "USB2_DM_IO", "USB2_DM", "Série D− da USB 2 (GP3)"),
    Part("U3", "Power_Protection:USBLC6-4SC6", "USBLC6-4SC6", "Package_TO_SOT_SMD:SOT-23-6",
         {"1": "USB1_DP", "2": "GND", "3": "USB1_DM", "4": "USB2_DM", "5": "VBUS", "6": "USB2_DP"},
         "Proteção ESD das 4 linhas de dados das duas portas USB", mpn="USBLC6-4SC6"),
    Part("F1", "Device:Polyfuse", "1A", "Fuse:Fuse_1206_3216Metric", {"1": "+5V", "2": "VBUS"},
         "Polyfuse 1206 1 A — VBUS das duas portas USB", mpn="1206L110"),
    Part("C17", "Device:C", "47u", "Capacitor_SMD:C_1206_3216Metric", {"1": "VBUS", "2": "GND"},
         "Reservatório do VBUS (1206 X5R 10 V)"),

    # ---------------- serial até a TSDA (TTL direto ou RS-232 pelo MAX3232) ----------------
    jst("J3", 3, ["TSDA_TX", "TTL_RX", "GND"], "TSDA TTL",
        "JST-XH 3 vias — serial TTL 3,3 V até a TSDA (TX, RX, GND), sem controle de fluxo"),
    Part("JP1", "Jumper:SolderJumper_3_Bridged12", "RX TTL|232", "Jumper:SolderJumper-3_P1.3mm_Bridged12_RoundedPad1.0x1.5mm",
         {"1": "TTL_RX", "2": "UART_RX", "3": "RS_RX"}, "Escolhe a origem do RX: 1-2 TTL (de fábrica) · 2-3 MAX3232"),
    Part("U2", "Interface_UART:MAX3232", "MAX3232", "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm",
         {"1": "U2_C1P", "2": "U2_VP", "3": "U2_C1N", "4": "U2_C2P", "5": "U2_C2N", "6": "U2_VN",
          "7": None, "8": None, "9": None, "10": "GND", "11": "TSDA_TX",
          "12": "RS_RX", "13": "RS_RXIN", "14": "RS_TX", "15": "GND", "16": "+3V3"},
         "Transceptor RS-232 3,3 V — só monte se o CN3 da TSDA for RS-232", OPC, "MAX3232ECDR", dnp=True),
    C("C1", "100n", "U2_C1P", "U2_C1N", "Bomba de carga MAX3232", OPC, dnp=True),
    C("C2", "100n", "U2_C2P", "U2_C2N", "Bomba de carga MAX3232", OPC, dnp=True),
    C("C3", "100n", "U2_VP", "GND", "Reservatório V+ do MAX3232", OPC, dnp=True),
    C("C4", "100n", "U2_VN", "GND", "Reservatório V− do MAX3232", OPC, dnp=True),
    C("C5", "100n", "+3V3", "GND", "Desacoplamento do MAX3232", OPC, dnp=True),
    jst("J4", 3, ["RS_TX", "RS_RXIN", "GND"], "TSDA RS-232",
        "JST-XH 3 vias — serial RS-232 até a TSDA (só com o U2 montado)"),

    # ---------------- microSD (SPI0) ----------------
    Part("J5", "Connector:Micro_SD_Card_Det_Hirose_DM3AT", "microSD", "Connector_Card:microSD_HC_Hirose_DM3AT-SF-PEJM5",
         {"1": "SD_DAT2", "2": "SD_CS", "3": "SD_MOSI", "4": "+3V3", "5": "SD_SCK", "6": "GND",
          "7": "SD_MISO", "8": "SD_DAT1", "9": None, "10": None, "11": "GND"},
         "Soquete microSD push-push — programas .PRG e imagens .D64", mpn="DM3AT-SF-PEJM5"),
    R("R15", "10k", "+3V3", "SD_CS", "Pull-up do CS do cartão"),
    R("R16", "10k", "+3V3", "SD_MOSI", "Pull-up do CMD"),
    R("R17", "10k", "+3V3", "SD_MISO", "Pull-up do DAT0"),
    R("R18", "10k", "+3V3", "SD_DAT1", "Pull-up do DAT1 (sem uso no SPI)"),
    R("R19", "10k", "+3V3", "SD_DAT2", "Pull-up do DAT2 (sem uso no SPI)"),
    C("C6", "100n", "+3V3", "GND", "Desacoplamento do cartão"),

    # ---------------- áudio (PWM → filtro RC de 2 polos) ----------------
    R("R20", "1k", "AUDIO_PWM", "AUD_F1", "Filtro passa-baixas — 1º polo (≈ 16 kHz)"),
    C("C7", "10n", "AUD_F1", "GND", "Filtro passa-baixas — 1º polo"),
    R("R21", "1k", "AUD_F1", "AUD_F2", "Filtro passa-baixas — 2º polo"),
    C("C8", "10n", "AUD_F2", "GND", "Filtro passa-baixas — 2º polo"),
    C("C9", "10u", "AUD_F2", "AUDIO_OUT", "Acoplamento AC da saída", fp="Capacitor_SMD:C_1206_3216Metric"),
    R("R22", "10k", "AUDIO_OUT", "GND", "Referência da saída de áudio"),
    Part("J6", "Connector_Audio:AudioJack3", "AUDIO", "Connector_Audio:Jack_3.5mm_CUI_SJ1-3523N_Horizontal",
         {"T": "AUDIO_OUT", "R": "AUDIO_OUT", "S": "GND"}, "Jack P2 3,5 mm — saída do SID (mono nos dois canais)",
         mpn="SJ1-3523N"),

    # ---------------- joystick (padrão Atari / C64) ----------------
    R("R23", "1k", "JOY_UP", "JOY_UP_C", "Proteção da entrada — cima"),
    R("R24", "1k", "JOY_DOWN", "JOY_DOWN_C", "Proteção da entrada — baixo"),
    R("R25", "1k", "JOY_LEFT", "JOY_LEFT_C", "Proteção da entrada — esquerda"),
    R("R26", "1k", "JOY_RIGHT", "JOY_RIGHT_C", "Proteção da entrada — direita"),
    R("R27", "1k", "JOY_FIRE", "JOY_FIRE_C", "Proteção da entrada — tiro"),
    Part("J7", "Connector:DE9_Plug_MountingHoles", "JOYSTICK",
         "Connector_Dsub:DSUB-9_Male_Horizontal_P2.77x2.84mm_EdgePinOffset9.90mm_Housed_MountingHolesOffset11.32mm",
         {"0": "GND", "1": "JOY_UP_C", "2": "JOY_DOWN_C", "3": "JOY_LEFT_C", "4": "JOY_RIGHT_C", "5": None,
          "6": "JOY_FIRE_C", "7": None, "8": "GND", "9": None},
         "DB9 macho 90° — joystick Atari/C64 (1 cima, 2 baixo, 3 esq., 4 dir., 6 tiro, 8 GND)"),

    # ---------------- alimentação ----------------
    Part("D1", "Device:D_Schottky", "SS34", "Diode_SMD:D_SMA", {"1": "VSYS", "2": "+5V"},
         "Schottky 3 A 40 V — 5 V → VSYS (isola o USB do Pico)", mpn="SS34"),
    Part("C10", "Device:C_Polarized", "100u/10V", "Capacitor_SMD:CP_Elec_6.3x7.7", {"1": "+5V", "2": "GND"},
         "Reservatório local de 5 V junto ao Pico"),
    C("C11", "100n", "VSYS", "GND", "Desacoplamento de VSYS"),
    C("C12", "100n", "+3V3", "GND", "Desacoplamento de 3V3"),
    R("R28", "1k", "+3V3", "LED_A", "Limitador do LED de 3,3 V"),
    Part("D2", "Device:LED", "Verde", "LED_SMD:LED_0805_2012Metric", {"1": "GND", "2": "LED_A"},
         "LED indicador de 3,3 V"),
    Part("SW1", "Switch:SW_Push", "RESET", "Button_Switch_THT:SW_PUSH_6mm", {"1": "RUN", "2": "GND"},
         "Botão de reset do Pico (RUN → GND)"),

    # ---------------- energia: entrada da Mean Well RD-35A e distribuição ----------------
    Part("J10", "Connector:Screw_Terminal_01x04", "RD-35A",
         "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-4-5.08_1x04_P5.08mm_Horizontal",
         {"1": "+5V_IN", "2": "GND", "3": "+12V_IN", "4": "GND"},
         "Borne 4 vias 5,08 mm na borda da frente — CH1 (+5 V) e CH2 (+12 V) da RD-35A"),
    Part("F2", "Device:Polyfuse", "2A", "Fuse:Fuse_1812_4532Metric", {"1": "+5V_IN", "2": "+5V"},
         "Polyfuse 1812 2 A — trilho de 5 V"),
    Part("F3", "Device:Polyfuse", "1A", "Fuse:Fuse_1812_4532Metric", {"1": "+12V_IN", "2": "+12V"},
         "Polyfuse 1812 1 A — trilho de 12 V"),
    Part("D3", "Device:D_TVS", "SMBJ5.0CA", "Diode_SMD:D_SMB", {"1": "+5V", "2": "GND"},
         "TVS 5 V bidirecional 600 W — surtos no 5 V", mpn="SMBJ5.0CA"),
    Part("D4", "Device:D_TVS", "SMBJ12CA", "Diode_SMD:D_SMB", {"1": "+12V", "2": "GND"},
         "TVS 12 V bidirecional 600 W — surtos no 12 V", mpn="SMBJ12CA"),
    Part("C13", "Device:C_Polarized", "220u/10V", "Capacitor_SMD:CP_Elec_8x10", {"1": "+5V", "2": "GND"},
         "Reservatório do 5 V"),
    C("C14", "100n", "+5V", "GND", "Desacoplamento do 5 V"),
    Part("C15", "Device:C_Polarized", "100u/25V", "Capacitor_SMD:CP_Elec_8x10", {"1": "+12V", "2": "GND"},
         "Reservatório do 12 V"),
    C("C16", "100n", "+12V", "GND", "Desacoplamento do 12 V"),
    R("R29", "1k", "+5V", "LED5_A", "Limitador do LED de 5 V"),
    Part("D5", "Device:LED", "Verde", "LED_SMD:LED_0805_2012Metric", {"1": "GND", "2": "LED5_A"}, "LED do trilho de 5 V"),
    R("R30", "2k2", "+12V", "LED12_A", "Limitador do LED de 12 V"),
    Part("D6", "Device:LED", "Amarelo", "LED_SMD:LED_0805_2012Metric", {"1": "GND", "2": "LED12_A"}, "LED do trilho de 12 V"),
    R("R31", "330", "+5V", "LED_FRENTE", "Limitador do LED vermelho do painel da frente"),
    jst("J11", 2, ["+5V", "GND"], "TSDA 5V", "Saída 5 V → CN2 da TSDA 4011R1 (cabo conforme a pinagem medida)"),
    jst("J12", 2, ["+12V", "GND"], "TELA 12V", "Saída 12 V → controladora PCB800099 da tela de 7\""),
    jst("J13", 2, ["+5V", "GND"], "AUX 5V", "Saída 5 V auxiliar (ventoinha, fita de LED...)"),
    jst("J14", 2, ["LED_FRENTE", "GND"], "LED FRENTE", "LED vermelho de 5 mm do painel da frente (anodo no pino 1)"),
]
for i, net in enumerate(["+5V", "+3V3", "GND", "VGA_HS", "TSDA_TX", "UART_RX", "+12V"], 1):
    COMEL_PARTS.append(Part(f"TP{i}", "Connector:TestPoint", net, "TestPoint:TestPoint_Pad_D1.5mm",
                            {"1": net}, "Ponto de teste SMD Ø1,5 mm"))
for i in range(1, 5):
    COMEL_PARTS.append(Part(f"H{i}", "Mechanical:MountingHole_Pad", "M3", "MountingHole:MountingHole_3.2mm_M3_Pad_Via",
                            {"1": "GND"}, "Furo de fixação M3 aterrado (espaçador de 8 mm)"))

COMEL_PWR_FLAGS = ["+5V_IN", "+12V_IN", "VSYS", "GND"]
COMEL_PTH_PWR_FLAGS = ["+12V", "+5V", "VSYS", "GND"]


# =============================================================================
#  COMEL PTH — a mesma placa só com peças de furo passante (160 × 100 mm),
#  para soldar em casa com componentes fáceis de achar no Brasil.
#  Mesmo circuito e mesmos pinos do Pico: o firmware é o mesmo.
# =============================================================================
R_PTH = "Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal"
C_PTH = "Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm"
CP5 = "Capacitor_THT:CP_Radial_D5.0mm_P2.50mm"
CP63 = "Capacitor_THT:CP_Radial_D6.3mm_P2.50mm"
CP8 = "Capacitor_THT:CP_Radial_D8.0mm_P3.50mm"
CP10 = "Capacitor_THT:CP_Radial_D10.0mm_P5.00mm"
LED5 = "LED_THT:LED_D5.0mm"

PTH_SWAP = {   # ref → (valor, footprint, descrição) — None mantém o que já existe
    "C9":  ("10u/16V", CP5, "Eletrolítico radial — acoplamento AC da saída de áudio"),
    "C10": ("100u/16V", CP63, "Eletrolítico radial — reservatório do 5 V do Pico"),
    "C13": ("470u/16V", CP10, "Eletrolítico radial 105 °C baixa ESR — saída do conversor de 5 V"),
    "C15": ("470u/25V", CP10, "Eletrolítico radial 105 °C baixa ESR — entrada do conversor (12 V)"),
    "C17": ("47u/16V", CP5, "Eletrolítico radial — reservatório do VBUS das USB"),
    "D1":  ("1N5819", "Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal", "Schottky 1 A 40 V — 5 V → VSYS (isola o USB do Pico)"),
    "D2":  ("Verde", LED5, "LED verde 5 mm — 3,3 V"),
    "D3":  ("P6KE6.8CA", "Diode_THT:D_DO-15_P10.16mm_Horizontal", "TVS bidirecional 600 W — trilho de 5 V (grampeia se o conversor falhar)"),
    "D4":  ("P6KE15CA", "Diode_THT:D_DO-15_P10.16mm_Horizontal", "TVS bidirecional 600 W — trilho de 12 V"),
    "D5":  ("Verde", LED5, "LED verde 5 mm — trilho de 5 V"),
    "D6":  ("Amarelo", LED5, "LED amarelo 5 mm — trilho de 12 V"),
    "F1":  ("MF-RHT100", "Fuse:Fuse_Bourns_MF-RHT100", "Polyfuse radial 1 A, terminais finos (furo 0,71 mm) — VBUS das USB (MF-RHT100 / RXEF090)"),
    "F2":  ("MF-RHT200", "Fuse:Fuse_Bourns_MF-RHT200", "Polyfuse radial 2 A 16 V, terminais finos (furo 0,71 mm) — entrada de 12 V (MF-RHT200)"),
    "F3":  ("MF-RHT100", "Fuse:Fuse_Bourns_MF-RHT100", "Polyfuse radial 1 A, terminais finos (furo 0,71 mm) — saída de 12 V da tela (MF-RHT100 / RXEF090)"),
    "U2":  ("MAX3232", "Package_DIP:DIP-16_W7.62mm_Socket", "MAX3232 DIP-16 em soquete — só monte se o CN3 da TSDA for RS-232"),
}


def _pth_parts():
    from copy import deepcopy
    out = []
    for p in COMEL_PARTS:
        if p.ref in ("U3",) or p.ref in ("R15", "R16", "R17", "R18", "R19", "C6"):
            continue                                   # sem USBLC6 (só SMD) e o módulo microSD já tem pull-ups
        q = deepcopy(p)
        if q.ref in PTH_SWAP:
            q.value, q.fp, q.desc = PTH_SWAP[q.ref]
            q.mpn = q.value if q.ref.startswith(("D", "F", "U")) and q.ref not in ("D2", "D5", "D6") else ""
        elif q.lib == "Device:R":
            q.fp, q.desc = R_PTH, q.desc.replace("0805", "1/4 W")
        elif q.lib == "Device:C":
            q.fp = C_PTH
        if q.ref == "J2":
            q.lib, q.value, q.fp = "Connector:USB_A", "USB 1", "Connector_USB:USB_A_Molex_67643_Horizontal"
            q.pins = {"1": "VBUS", "2": "USB1_DM", "3": "USB1_DP", "4": "GND", "5": "GND"}
            q.desc, q.mpn = "USB-A fêmea 90° de placa — porta 1 (GP4/GP5)", ""
        if q.ref == "J5":
            q.lib, q.value = "Connector_Generic:Conn_01x06", "MÓDULO microSD"
            q.fp = "Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical"
            q.pins = {"1": "GND", "2": "+5V", "3": "SD_MISO", "4": "SD_MOSI", "5": "SD_SCK", "6": "SD_CS"}
            q.desc, q.mpn = "Barra de pinos 1×6 → módulo microSD SPI (GND VCC MISO MOSI SCK CS, VCC = 5 V)", ""
        if q.ref == "J6":
            q.lib, q.value, q.fp = "Connector_Generic:Conn_01x03", "AUDIO", XH.format(n=3)
            q.pins = {"1": "AUDIO_OUT", "2": "AUDIO_OUT", "3": "GND"}
            q.desc, q.mpn = "JST-XH 3 vias → jack P2 de painel (ponta, anel, corpo)", "B3B-XH-A"
        if q.ref == "JP1":
            q.lib, q.value = "Connector_Generic:Conn_01x03", "RX TTL|232"
            q.fp = "Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical"
            q.desc = "Barra 1×3 com jumper: 1-2 TTL (padrão) · 2-3 MAX3232"
        # Fonte única de 12 V (P4): J10 → JP2 chave → F2 → D8 (polaridade) → +12V → LM2596T-5.0 → +5V
        if q.ref == "J10":
            q.lib, q.value = "Connector:Barrel_Jack_Switch", "12V P4"
            q.fp = "Connector_BarrelJack:BarrelJack_Horizontal"
            q.pins = {"1": "+12V_IN", "2": "GND", "3": "GND"}
            q.desc, q.mpn = "Jack P4 fêmea 90° de placa (5,5 × 2,1 mm, tipo DC-005) — fonte única de 12 V, centro positivo", ""
        if q.ref == "F2":
            q.pins = {"1": "+12V_SW", "2": "+12V_F"}
        if q.ref == "F3":
            q.pins = {"1": "+12V", "2": "+12V_TELA"}
        if q.ref == "J12":
            q.pins = {"1": "+12V_TELA", "2": "GND"}
        if q.ref.startswith("TP"):
            q.fp, q.desc = "TestPoint:TestPoint_THTPad_1.5x1.5mm_Drill0.7mm", "Ponto de teste com furo"
        out.append(q)
    # VGA de monitor: DB15 fêmea na borda, em paralelo com o J1 (cabo da tela de 7")
    out.insert(next(i for i, p in enumerate(out) if p.ref == "J1") + 1,
               Part("J15", "Connector:DE15_Receptacle_HighDensity_MountingHoles", "VGA MONITOR",
                    "Connector_Dsub:DSUB-15-HD_Female_Horizontal_P2.29x1.98mm_EdgePinOffset8.35mm_Housed_MountingHolesOffset10.89mm",
                    {"1": "VGA_R", "2": "VGA_G", "3": "VGA_B", "4": None, "5": "GND", "6": "GND", "7": "GND",
                     "8": "GND", "9": None, "10": "GND", "11": None, "12": None, "13": "VGA_HS", "14": "VGA_VS",
                     "15": None, "0": "GND"},
                    "Conector VGA fêmea 90° de placa (DB15 HD) — monitor comum. Use ele OU a tela de 7\" (J1), não os dois"))
    i = next(i for i, p in enumerate(out) if p.ref == "J10") + 1
    out[i:i] = [
        Part("JP2", "Connector_Generic:Conn_01x02", "CHAVE", "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical",
             {"1": "+12V_IN", "2": "+12V_SW"},
             "Barra 1×2: jumper (sempre ligado) ou fios da chave liga/desliga do painel"),
        Part("D8", "Device:D_Schottky", "1N5822", "Diode_THT:D_DO-201AD_P15.24mm_Horizontal",
             {"1": "+12V", "2": "+12V_F"},
             "Schottky 3 A 40 V em série — protege contra fonte com a polaridade invertida", mpn="1N5822"),
        Part("U4", "Regulator_Switching:LM2596T-5", "LM2596T-5.0",
             "Package_TO_SOT_THT:TO-220-5_P3.4x3.7mm_StaggerOdd_Lead3.8mm_Vertical",
             {"1": "+12V", "2": "BUCK_SW", "3": "GND", "4": "+5V", "5": "GND"},
             "Conversor buck 5 V 3 A (TO-220-5) — gera o 5 V a partir dos 12 V; dissipador pequeno recomendado",
             mpn="LM2596T-5.0"),
        Part("D7", "Device:D_Schottky", "1N5822", "Diode_THT:D_DO-201AD_P15.24mm_Horizontal",
             {"1": "BUCK_SW", "2": "GND"}, "Schottky 3 A 40 V — diodo de roda livre do conversor", mpn="1N5822"),
        Part("L1", "Device:L", "33u/3A", "Inductor_THT:L_Radial_D12.0mm_P5.00mm_Fastron_11P",
             {"1": "BUCK_SW", "2": "+5V"}, "Indutor de potência 33 µH 3 A radial (Ø ≤ 12 mm, passo 5 mm)"),
    ]
    out.insert(next(i for i, p in enumerate(out) if p.ref == "R11"),
               Part("J8", "Connector:USB_A", "USB 2", "Connector_USB:USB_A_Molex_67643_Horizontal",
                    {"1": "VBUS", "2": "USB2_DM", "3": "USB2_DP", "4": "GND", "5": "GND"},
                    "USB-A fêmea 90° de placa — porta 2 (GP2/GP3)"))
    return out


COMEL_PTH_PARTS = _pth_parts()

# =============================================================================
# COMEL JOY — placa de ligação do joystick arcade (só furo passante, sem alimentação)
# Recebe os 5 fios da alavanca (GND + 4 direções) e os 2 botões de tiro e entrega tudo num
# DB9 fêmea 90° na borda. Um cabo extensor DB9 macho-fêmea reto (pino a pino) leva até o J7 da COMEL.
# O J7 da COMEL não tem +5 V no pino 7, então a placa é passiva: cada chave só fecha a linha para o GND.
TB = "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-{n}-5.08_1x{n:02d}_P5.08mm_Horizontal"
JOY_PARTS = [
    Part("J1", "Connector:DE9_Receptacle_MountingHoles", "PARA A COMEL",
         "Connector_Dsub:DSUB-9_Female_Horizontal_P2.77x2.84mm_EdgePinOffset9.90mm_Housed_MountingHolesOffset11.32mm",
         {"0": "GND", "1": "UP", "2": "DOWN", "3": "LEFT", "4": "RIGHT", "5": None,
          "6": "FIRE", "7": None, "8": "GND", "9": None},
         "DB9 fêmea 90° com parafusos — sai pela traseira do joystick (1 cima, 2 baixo, 3 esq., 4 dir., 6 tiro, 8 GND)"),
    Part("J2", "Connector:Screw_Terminal_01x05", "ALAVANCA", TB.format(n=5),
         {"1": "GND", "2": "UP", "3": "DOWN", "4": "LEFT", "5": "RIGHT"},
         "Borne 5 vias 5,08 mm — fios do chicote JLF-H da alavanca (GND, cima, baixo, esquerda, direita)"),
    Part("J3", "Connector:Screw_Terminal_01x02", "TIRO A", TB.format(n=2), {"1": "FIRE", "2": "GND"},
         "Borne 2 vias 5,08 mm — botão de tiro A (terminais NO e COM da microchave)"),
    Part("J4", "Connector:Screw_Terminal_01x02", "TIRO B", TB.format(n=2), {"1": "FIRE", "2": "GND"},
         "Borne 2 vias 5,08 mm — botão de tiro B, em paralelo com o A"),
] + [Part(f"H{i}", "Mechanical:MountingHole", "M3", "MountingHole:MountingHole_3.2mm_M3", {},
          "Furo de fixação M3 — parafuso autoatarraxante 2,9 × 9,5 mm no ressalto da base do joystick")
     for i in range(1, 4)]

BOARDS = {"comel": COMEL_PARTS, "comel-pth": COMEL_PTH_PARTS, "comel-joy": JOY_PARTS}


def nets_of(parts):
    nets = {}
    for p in parts:
        for pin, n in p.pins.items():
            if n:
                nets.setdefault(n, []).append(f"{p.ref}.{pin}")
    return nets
