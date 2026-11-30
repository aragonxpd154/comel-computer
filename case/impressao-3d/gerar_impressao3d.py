#!/usr/bin/env python3
"""
COMEL - peças para impressora 3D (mesa de 220 × 220 mm).

  1. Caixa compacta da COMEL PTH: só a placa, sem fonte, sem tela e sem TSDA.
     base + tampa + pino do reset. A fonte externa de 12 V entra direto no P4.
  2. Joystick arcade para o DB9 (J7): base + tampo, para alavanca padrão Sanwa JLF
     (furação 83 × 41 mm) e 2 botões de 30 mm.

As posições dos conectores são as da placa roteada (hardware/comel-pth). Para mudar
uma medida, edite as constantes e rode de novo:

    pip install manifold3d trimesh matplotlib
    python3 case/impressao-3d/gerar_impressao3d.py      # → case/impressao-3d/stl/*.stl

Sistema de coordenadas (destro): Y de trás (0) para a frente, Z para cima e X para a ESQUERDA de quem olha a
caixa de frente. Para a placa ficar na posição física certa, x do KiCad vira X = X0 + 160 − x.
"""
import sys
from pathlib import Path

import numpy as np
import manifold3d as mf
import trimesh
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

M, CS = mf.Manifold, mf.CrossSection
mf.set_circular_segments(72)
OUT = Path(__file__).parent / "stl"
FONTE = FontProperties(family="DejaVu Sans", weight="bold")

# ======================================================================= utilidades


def caixa(x0, y0, z0, x1, y1, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return M.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def caixa_arred(x0, y0, z0, x1, y1, z1, r):
    """Bloco com as arestas verticais arredondadas (raio r)."""
    r = min(r, (x1 - x0) / 2 - 0.01, (y1 - y0) / 2 - 0.01)
    if r <= 0:
        return caixa(x0, y0, z0, x1, y1, z1)
    cs = CS.square([x1 - x0 - 2 * r, y1 - y0 - 2 * r]).translate([r, r]).offset(r, mf.JoinType.Round)
    return cs.extrude(z1 - z0).translate([x0, y0, z0])


def cil(x, y, z0, z1, d, d2=None):
    return M.cylinder(z1 - z0, d / 2, (d2 if d2 else d) / 2).translate([x, y, z0])


def furo_parede(eixo, cx, cz, w, h, r=0.0, p0=-1.0, p1=10.0):
    """Recorte retangular (cantos de raio r) atravessando uma parede.
    eixo='y': parede de frente/trás (w ao longo de X); eixo='x': parede lateral (w ao longo de Y)."""
    cs = CS.square([w - 2 * r, h - 2 * r], center=True)
    if r > 0:
        cs = cs.offset(r, mf.JoinType.Round)
    s = cs.extrude(p1 - p0)                                       # plano (u, v), espessura em z
    if eixo == "y":                                               # u→X, v→Z, z→Y
        mat = [[1, 0, 0, cx], [0, 0, 1, p0], [0, 1, 0, cz]]
    else:                                                         # u→Y, v→Z, z→X
        mat = [[0, 0, 1, p0], [1, 0, 0, cx], [0, 1, 0, cz]]
    return s.transform(mat)


def furo_redondo_parede(eixo, cx, cz, d, p0=-1.0, p1=10.0):
    s = M.cylinder(p1 - p0, d / 2)
    mat = [[1, 0, 0, cx], [0, 0, 1, p0], [0, 1, 0, cz]] if eixo == "y" else [[0, 0, 1, p0], [1, 0, 0, cx], [0, 1, 0, cz]]
    return s.transform(mat)


def texto_cs(s, altura):
    tp = TextPath((0, 0), s, size=altura, prop=FONTE)
    polys = [p for p in tp.to_polygons() if len(p) >= 3]
    cs = CS(polys, mf.FillRule.EvenOdd)
    (x0, y0, x1, y1) = cs.bounds()
    return cs.translate([-(x0 + x1) / 2, -(y0 + y1) / 2])


def gravar(s, altura, origem, u, v, w, prof=0.6):
    """Texto gravado (para subtrair). u = direção da leitura, v = para cima do texto,
    w = para dentro da peça; origem = centro do texto na face."""
    sol = texto_cs(s, altura).extrude(prof + 1.0).translate([0, 0, -1.0])
    o, u, v, w = map(np.asarray, (origem, u, v, w))
    mat = np.column_stack([u, v, w, o])
    return sol.transform(mat.tolist())


def salvar(m, nome, cor):
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3], faces=np.asarray(mesh.tri_verts), process=True)
    OUT.mkdir(parents=True, exist_ok=True)
    tm.export(OUT / f"{nome}.stl")
    tm.visual.face_colors = cor
    bb = tm.bounds
    print(f"✓ {nome}.stl  {bb[1][0]-bb[0][0]:.1f} × {bb[1][1]-bb[0][1]:.1f} × {bb[1][2]-bb[0][2]:.1f} mm  "
          f"{tm.volume/1000:.0f} cm³  {'fechada' if tm.is_watertight else 'ABERTA'}")
    return tm


# ======================================================================= 1. caixa da COMEL PTH
PAREDE, PISO = 2.4, 2.0
FOLGA_LADO, FOLGA_TRAS, FOLGA_FRENTE = 1.0, 0.5, 1.0
COMPART = 26.0                     # compartimento da frente: módulo microSD, P2, LED e chave
ESPACADOR = 6.0                    # altura dos pinos de apoio da placa
PCB = 1.6
ALTURA_LIVRE = 25.0                # acima da placa (LM2596 com dissipador, C15 de 10 × 20 mm)
TAMPA, ABA, ABA_ESP, ABA_FOLGA = 2.4, 3.0, 1.6, 0.3
FURO_AUTO = 2.6                    # M3 autoatarraxante (use 4,0 para inserto térmico M3)
R_CANTO = 4.0

X0, Y0 = PAREDE + FOLGA_LADO, PAREDE + FOLGA_TRAS          # origem da placa na caixa
W = X0 + 160 + FOLGA_LADO + PAREDE
D = Y0 + 100 + FOLGA_FRENTE + COMPART + PAREDE
Z_PLACA = PISO + ESPACADOR                                  # face de baixo da placa
Z_TOPO_PLACA = Z_PLACA + PCB
H = Z_TOPO_PLACA + ALTURA_LIVRE                             # altura das paredes da base
Y_FRENTE_INT = D - PAREDE

XP = lambda bx: X0 + 160.0 - bx                             # x da placa (KiCad) → X da caixa
B = lambda bx, by: (XP(bx), Y0 + by)                        # placa (KiCad) → caixa

# conectores na borda de trás (medidos na placa roteada)
CON_TRAS = [  # (nome, x na placa, z acima da placa, forma)
    ("USB 1", 18.0, 3.5, ("ret", 15.0, 7.6, 1.0)),
    ("USB 2", 36.5, 3.5, ("ret", 15.0, 7.6, 1.0)),
    ("JOYSTICK", 74.95, 6.6, ("db", 19.0, 9.0, 2.0)),
    ("VGA", 108.0, 6.6, ("db", 19.0, 9.0, 2.0)),
    ("12 V", 140.0, 6.5, ("cir", 11.0)),
]
FUROS_PLACA = [(4, 4), (156, 4), (156, 96), (4, 96)]
SW1 = (37.25, 23.75)               # centro do botão de reset
PICO_USB = (40.0, 10.8)            # y na placa, altura do conector micro-USB do Pico acima da placa
SD = dict(c=42.0, l=24.4, folga=0.5)  # módulo microSD SPI (42 × 24 mm)
# frente (X medido na caixa; de frente, X cresce para a esquerda): chave, LED e áudio à direita de quem olha,
# longe do módulo microSD, que fica no canto da frente à esquerda (lado do USB do Pico)
FRENTE = [("AUDIO", 95.0, "cir", 6.5), ("LIGADO", 62.0, "cir", 5.2), ("LIGA", 32.0, "ret", (19.2, 13.0))]
Z_FRENTE = 20.0
PARAFUSOS_TAMPA = [(XP(52.0), PAREDE + 3.6, "pend"), (XP(128.6), PAREDE + 3.6, "pend"),
                   (12.0, Y_FRENTE_INT - 4.0, "piso"), (112.0, Y_FRENTE_INT - 4.0, "piso")]


def comel_base():
    casca = caixa_arred(0, 0, 0, W, D, H, R_CANTO)
    vazio = caixa_arred(PAREDE, PAREDE, PISO, W - PAREDE, D - PAREDE, H + 1, R_CANTO - PAREDE + 0.4)
    b = casca - vazio

    # pinos de apoio da placa
    for hx, hy in FUROS_PLACA:
        x, y = B(hx, hy)
        b += cil(x, y, PISO - 0.1, Z_PLACA, 7.0)
        b -= cil(x, y, PISO - 0.6 + 1.0, Z_PLACA + 0.1, FURO_AUTO)

    # suportes dos parafusos da tampa: atrás, pendurados na parede (sobre a placa); na frente, desde o piso
    for x, y, tipo in PARAFUSOS_TAMPA:
        if tipo == "pend":
            z0 = Z_TOPO_PLACA + 10.0
            b += cil(x, y, z0, H, 8.0) + cil(x, y, z0 - 4.0, z0, 0.1, 8.0)          # cone de 45° (imprime sem suporte)
            b += caixa(x - 4.0, PAREDE - 0.2, z0, x + 4.0, y, H)                      # liga na parede
        else:
            b += cil(x, y, PISO - 0.1, H, 8.0) + caixa(x - 4.0, y, PISO - 0.1, x + 4.0, Y_FRENTE_INT + 0.2, H)
        b -= cil(x, y, H - 12.0, H + 0.1, FURO_AUTO)

    # parede de trás: conectores + nomes gravados por fora (quem olha de trás tem +X à direita)
    for nome, bx, dz, forma in CON_TRAS:
        x = XP(bx)
        z = Z_TOPO_PLACA + dz
        if forma[0] == "cir":
            b -= furo_redondo_parede("y", x, z, forma[1], -1, PAREDE + 1)
        else:
            b -= furo_parede("y", x, z, forma[1], forma[2], forma[3], -1, PAREDE + 1)
            if forma[0] == "db":                                                     # pinos sextavados do DB
                for s in (-1, 1):
                    b -= furo_redondo_parede("y", x + s * 12.5, z, 6.0, -1, PAREDE + 1)
        zt = z + (forma[2] if forma[0] != "cir" else forma[1]) / 2 + 4.0
        b -= gravar(nome, 3.4, (x, 0, zt), (1, 0, 0), (0, 0, 1), (0, 1, 0))

    # lateral esquerda (X = W): USB do Pico e fenda do microSD (quem olha de fora tem +Y à direita)
    yp = Y0 + PICO_USB[0]
    zp = Z_TOPO_PLACA + PICO_USB[1]
    b -= furo_parede("x", yp, zp, 12.0, 9.0, 1.5, W - PAREDE - 1, W + 1)
    b -= gravar("USB PICO", 3.0, (W, yp, zp + 8.5), (0, 1, 0), (0, 0, 1), (-1, 0, 0))
    ysd = Y0 + 100 + FOLGA_FRENTE + COMPART / 2
    zsd = PISO + 1.0 + 1.6 + 1.2                                                     # apoio + placa + meio do cartão
    b -= furo_parede("x", ysd, zsd, 15.0, 4.5, 0.8, W - PAREDE - 1, W + 1)
    b -= furo_parede("x", ysd, zsd, 22.0, 10.0, 3.0, W - 0.9, W + 1)                # rebaixo para a unha
    b -= gravar("microSD", 3.0, (W, ysd, zsd + 9.0), (0, 1, 0), (0, 0, 1), (-1, 0, 0))
    # berço do módulo microSD no piso
    xc = W - PAREDE - SD["folga"]                     # ponta do soquete do cartão (encostada na parede)
    xh = xc - SD["c"]                                 # ponta dos pinos do módulo
    for s in (-1, 1):
        yr = ysd + s * (SD["l"] / 2 + 0.3 + 0.8)
        b += caixa(xh + 6, yr - 0.8, PISO - 0.1, xc - 4, yr + 0.8, PISO + 3.5)
        b += caixa(xh - 1.9, yr - s * 3.8, PISO - 0.1, xh - 0.3, yr + s * 0.8, PISO + 3.5)
    b += caixa(xh + 8, ysd - SD["l"] / 2 + 3, PISO - 0.1, xc - 4, ysd + SD["l"] / 2 - 3, PISO + 1.0)

    # parede da frente: P2, LED e chave (quem olha de frente tem −X à direita)
    for nome, x, forma, med in FRENTE:
        if forma == "cir":
            b -= furo_redondo_parede("y", x, Z_FRENTE, med, D - PAREDE - 1, D + 1)
            topo = med / 2
        else:
            b -= furo_parede("y", x, Z_FRENTE, med[0], med[1], 0.5, D - PAREDE - 1, D + 1)
            topo = med[1] / 2
        b -= gravar(nome, 3.4, (x, D, Z_FRENTE + topo + 4.5), (-1, 0, 0), (0, 0, 1), (0, -1, 0))
    b -= gravar("COMEL", 7.0, (W - 30.0, D, Z_FRENTE + 2.0), (-1, 0, 0), (0, 0, 1), (0, -1, 0), 0.8)

    # lateral direita (X = 0): ventilação ao lado do LM2596
    for i in range(7):
        b -= furo_parede("x", Y0 + 28 + i * 5.0, Z_TOPO_PLACA + 13.0, 2.6, 16.0, 1.3, -1, PAREDE + 1)

    # rebaixos para pés de borracha (Ø 10 mm)
    for x, y in ((12, 12), (W - 12, 12), (12, D - 12), (W - 12, D - 12)):
        b -= cil(x, y, -0.1, 0.8, 10.6)
    return b


def comel_tampa():
    t = caixa_arred(0, 0, H, W, D, H + TAMPA, R_CANTO)
    g = ABA_FOLGA
    aba = caixa_arred(PAREDE + g, PAREDE + g, H - ABA, W - PAREDE - g, D - PAREDE - g, H + 0.1, R_CANTO - PAREDE)
    aba -= caixa_arred(PAREDE + g + ABA_ESP, PAREDE + g + ABA_ESP, H - ABA - 1, W - PAREDE - g - ABA_ESP,
                       D - PAREDE - g - ABA_ESP, H + 1, R_CANTO - PAREDE - ABA_ESP)
    t += aba
    for x, y, tipo in PARAFUSOS_TAMPA:                     # recortes da aba nos suportes + furo escareado
        t -= cil(x, y, H - ABA - 1, H, 9.0)
        if tipo == "pend":
            t -= caixa(x - 4.6, PAREDE - 0.5, H - ABA - 1, x + 4.6, y, H)
        else:
            t -= caixa(x - 4.6, y, H - ABA - 1, x + 4.6, D, H)
        t -= cil(x, y, H - 1, H + TAMPA + 0.1, 3.4)
        t -= cil(x, y, H + TAMPA - 1.7, H + TAMPA + 0.01, 3.4, 6.8)
    # ventilação sobre o LM2596 e o indutor
    for i in range(9):
        x = XP(100 + i * 5.5)
        t -= caixa_arred(x - 1.3, Y0 + 30, H - 1, x + 1.3, Y0 + 54, H + TAMPA + 1, 1.29)
    # guia do pino de reset
    rx, ry = B(*SW1)
    t += cil(rx, ry, H - 8.0, H, 9.0)
    t -= cil(rx, ry, H - 8.1, H + TAMPA + 0.1, 6.4)
    # nome gravado (a face de cima vai para a mesa: o fatiador já imprime certo)
    # (quem olha de cima, de frente para a caixa, tem −X à direita e −Y para cima)
    t -= gravar("COMEL", 16.0, (W * 0.40, D * 0.62, H + TAMPA), (-1, 0, 0), (0, -1, 0), (0, 0, -1), 0.8)
    t -= gravar("COMMODORE 64 · RASPBERRY PI PICO", 3.6, (W * 0.40, D * 0.62 + 15, H + TAMPA), (-1, 0, 0), (0, -1, 0), (0, 0, -1), 0.6)
    t -= gravar("RESET", 3.0, (rx, ry - 8.0, H + TAMPA), (-1, 0, 0), (0, -1, 0), (0, 0, -1), 0.6)
    return t


def comel_pino_reset():
    """Pino do reset: apoia no botão (6 × 6 × 5 mm) e passa 1,5 mm acima da tampa."""
    z_botao = Z_TOPO_PLACA + 5.0
    comp = (H + TAMPA + 1.5) - (z_botao + 0.5)
    p = cil(0, 0, 0, comp, 5.6) + cil(0, 0, 10.3, 11.5, 9.0)
    return p


# ======================================================================= 2. joystick arcade
JW, JD, JH = 200.0, 125.0, 55.0     # base (fora) · altura da base
JP, JPISO, JTAMPO, JR = 3.0, 3.0, 4.0, 8.0
ALAVANCA = (62.0, 62.5)             # centro da alavanca
FURACAO = (83.0, 41.0)              # Sanwa JLF e similares "tipo Sanwa" (centro a centro)
FOLGA_FURACAO = 2.0                 # oblongos: aceita de 79 a 87 mm no lado longo
BOTOES = [(140.0, 70.0), (172.0, 50.0)]
D_BOTAO = 30.0                      # botões de 30 mm de encaixe (use 28 para os de rosca)
J_PARAFUSOS = [(JP + 5.5, JP + 5.5), (JW - JP - 5.5, JP + 5.5), (JW - JP - 5.5, JD - JP - 5.5), (JP + 5.5, JD - JP - 5.5)]
# O jogador fica do lado Y = 0 (frente): alavanca à esquerda, botões à direita.
# Placa COMEL JOY (hardware/comel-joy, 72 × 32 mm) atrás dos botões, com o DB9 fêmea saindo pela parede de trás.
# Vista de cima ela fica como no KiCad: x da placa → +X, y da placa (de trás para a frente) → −Y.
JOY_PCB = (72.0, 32.0)
JOY_X0 = 110.0                      # X da borda esquerda da placa
JOY_YB = JD - JP - 0.5              # Y da borda de trás da placa (0,5 mm da parede)
JOY_ESPACADOR = 5.0
JOY_ZP = JPISO + JOY_ESPACADOR      # face de baixo da placa
JOY_FUROS = [(42.0, 4.0), (68.0, 4.0), (68.0, 27.5)]
JOY_DB9 = (19.54, 6.6)              # centro do DB9 na placa (x) e altura do centro acima da placa
JB = lambda bx, by: (JOY_X0 + bx, JOY_YB - by)          # placa (KiCad) → joystick


def joy_base():
    b = caixa_arred(0, 0, 0, JW, JD, JH, JR) - caixa_arred(JP, JP, JPISO, JW - JP, JD - JP, JH + 1, JR - JP)
    for x, y in J_PARAFUSOS:
        b += cil(x, y, JPISO - 0.1, JH, 10.0)
        b -= cil(x, y, JH - 14.0, JH + 0.1, FURO_AUTO)
    # ressaltos da placa COMEL JOY (parafuso autoatarraxante M3 / 2,9 mm)
    for hx, hy in JOY_FUROS:
        x, y = JB(hx, hy)
        b += cil(x, y, JPISO - 0.1, JOY_ZP, 7.0)
        b -= cil(x, y, JPISO + 0.6, JOY_ZP + 0.1, FURO_AUTO)
    # DB9 na parede de trás: boca do conector + passagem dos pinos sextavados do cabo
    x = JOY_X0 + JOY_DB9[0]
    z = JOY_ZP + PCB + JOY_DB9[1]
    b -= furo_parede("y", x, z, 19.0, 9.0, 2.0, JD - JP - 1, JD + 1)
    for sx in (-1, 1):
        b -= furo_redondo_parede("y", x + sx * 12.5, z, 6.0, JD - JP - 1, JD + 1)
    # de trás, +X fica à esquerda de quem olha
    b -= gravar("PARA A COMEL", 4.0, (x, JD, z + 10.5), (-1, 0, 0), (0, 0, 1), (0, -1, 0), 0.6)
    b -= gravar("COMEL", 6.0, (JW - 30, 0, JH / 2), (1, 0, 0), (0, 0, 1), (0, 1, 0), 0.8)
    for x, y in ((15, 15), (JW - 15, 15), (15, JD - 15), (JW - 15, JD - 15)):
        b -= cil(x, y, -0.1, 1.0, 16.5)
    return b


def joy_tampo():
    t = caixa_arred(0, 0, JH, JW, JD, JH + JTAMPO, JR)
    g = ABA_FOLGA
    aba = caixa_arred(JP + g, JP + g, JH - 4, JW - JP - g, JD - JP - g, JH + 0.1, JR - JP)
    aba -= caixa_arred(JP + g + 2, JP + g + 2, JH - 5, JW - JP - g - 2, JD - JP - g - 2, JH + 1, JR - JP - 2)
    t += aba
    for x, y in J_PARAFUSOS:
        t -= cil(x, y, JH - 5, JH, 11.0)
        t -= cil(x, y, JH - 1, JH + JTAMPO + 0.1, 3.4)
        t -= cil(x, y, JH + JTAMPO - 1.8, JH + JTAMPO + 0.01, 3.4, 7.0)
    # nervura entre a alavanca e os botões
    t += caixa(112.0, JP + g + 2, JH - 8.0, 114.0, JD - JP - g - 2, JH + 0.1)
    ax, ay = ALAVANCA
    t -= cil(ax, ay, JH - 1, JH + JTAMPO + 1, 24.0)
    t -= cil(ax, ay, JH + JTAMPO - 1.0, JH + JTAMPO + 0.01, 24.0, 26.0)
    lx, ly = FURACAO[0] / 2, FURACAO[1] / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = ax + sx * lx, ay + sy * ly
            ob = CS.square([2 * FOLGA_FURACAO, 0.01], center=True).offset(2.15, mf.JoinType.Round)
            t -= ob.extrude(JTAMPO + 2).translate([x, y, JH - 1])
            ob2 = CS.square([2 * FOLGA_FURACAO, 0.01], center=True).offset(4.3, mf.JoinType.Round)
            t -= ob2.extrude(2.2).translate([x, y, JH + JTAMPO - 2.15]) ^ M.cylinder(5, 50).translate([x, y, JH])
    for x, y in BOTOES:
        t -= cil(x, y, JH - 1, JH + JTAMPO + 1, D_BOTAO)
    t -= gravar("FIRE", 4.0, (156.0, 27.0, JH + JTAMPO), (1, 0, 0), (0, 1, 0), (0, 0, -1), 0.6)
    t -= gravar("COMEL", 9.0, (38.0, 13.0, JH + JTAMPO), (1, 0, 0), (0, 1, 0), (0, 0, -1), 0.7)
    return t


if __name__ == "__main__":
    print(f"Caixa COMEL PTH: {W:.1f} × {D:.1f} × {H + TAMPA:.1f} mm (placa {Z_PLACA:.1f} mm acima da mesa)")
    pecas = [
        (comel_base(), "comel-pth-caixa-base", [196, 160, 98, 255]),
        (comel_tampa(), "comel-pth-caixa-tampa", [214, 186, 132, 255]),
        (comel_pino_reset(), "comel-pth-pino-reset", [179, 38, 30, 255]),
        (joy_base(), "joystick-base", [30, 30, 34, 255]),
        (joy_tampo(), "joystick-tampo", [44, 44, 52, 255]),
    ]
    so = sys.argv[1] if len(sys.argv) > 1 else None
    for m, nome, cor in pecas:
        if so and so not in nome:
            continue
        salvar(m, nome, cor)
