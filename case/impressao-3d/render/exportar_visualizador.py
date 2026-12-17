#!/usr/bin/env python3
"""
Exporta as peças impressas para o visualizador 3D (docs/3d/impressao-3d.glb + .json).

O visualizador usa o sistema do glTF: y para cima e a placa com x = x_KiCad, z = y_KiCad.
A caixa é gerada com Z para cima e Y de trás para a frente, então aqui vai (X, Y, Z) → (X, Z, −Y),
uma rotação (sem espelhar). O .json diz onde pôr a placa e quanto levantar a tampa.
"""
import json
import sys
from pathlib import Path

import numpy as np
import trimesh

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import gerar_impressao3d as g  # noqa: E402

REPO = AQUI.parents[2]
STL = AQUI.parent / "stl"
R = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]], float)    # (X, Y, Z) → (X, Z, −Y)


def mat(cor, metal=0.0, rug=0.6):
    return trimesh.visual.material.PBRMaterial(baseColorFactor=[c / 255 for c in cor] + [1.0],
                                               metallicFactor=metal, roughnessFactor=rug)


def colorir(m, cor, metal=0.0, rug=0.6):
    m.visual = trimesh.visual.TextureVisuals(material=mat(cor, metal, rug))
    return m


def peca(nome, cor):
    m = trimesh.load(STL / f"{nome}.stl")
    m.apply_transform(R)
    return colorir(m, cor)


def cil(r, h, cor, x, y, z, metal=0.0, rug=0.4):
    m = trimesh.creation.cylinder(radius=r, height=h, sections=48)
    m.apply_translation([x, y, z + h / 2])
    m.apply_transform(R)
    return colorir(m, cor, metal, rug)


AREIA, TAMPA, PRETO, GRAFITE, VERMELHO, BRANCO = [205, 170, 110], [222, 196, 146], [36, 36, 40], [58, 58, 66], [190, 30, 35], [235, 235, 235]

if __name__ == "__main__":
    sc = trimesh.Scene()
    sc.add_geometry(peca("comel-pth-caixa-base", AREIA), node_name="caixa-base", geom_name="caixa-base")
    sc.add_geometry(peca("comel-pth-caixa-tampa", TAMPA), node_name="caixa-tampa", geom_name="caixa-tampa")
    pino = peca("comel-pth-pino-reset", VERMELHO)
    rx, ry = g.B(*g.SW1)
    pino.apply_translation([rx, g.Z_TOPO_PLACA + 5.5, -ry])
    sc.add_geometry(pino, node_name="pino-reset", geom_name="pino-reset")

    sc.add_geometry(peca("joystick-base", PRETO), node_name="joystick-base", geom_name="joystick-base")
    sc.add_geometry(peca("joystick-tampo", GRAFITE), node_name="joystick-tampo", geom_name="joystick-tampo")
    ax, ay = g.ALAVANCA
    z0 = g.JH + g.JTAMPO
    bola = trimesh.creation.icosphere(subdivisions=4, radius=17.5)
    bola.apply_translation([ax, ay, z0 + 33 + 15])
    bola.apply_transform(R)
    alav = [cil(13, 1.2, [20, 20, 22], ax, ay, z0), cil(4, 33, [200, 200, 205], ax, ay, z0, metal=0.8, rug=0.3),
            colorir(bola, VERMELHO, rug=0.25)]
    for i, m in enumerate(alav):
        sc.add_geometry(m, node_name=f"joystick-alavanca-{i}", geom_name=f"joystick-alavanca-{i}")
    for i, (x, y) in enumerate(g.BOTOES):
        sc.add_geometry(cil(16.5, 3.0, BRANCO, x, y, z0), node_name=f"joystick-aro-{i}", geom_name=f"joystick-aro-{i}")
        sc.add_geometry(cil(12.0, 5.5, VERMELHO, x, y, z0), node_name=f"joystick-botao-{i}", geom_name=f"joystick-botao-{i}")

    out = REPO / "docs/3d/impressao-3d.glb"
    sc.export(out)
    meta = dict(
        caixa=dict(W=g.W, D=g.D, H=g.H + g.TAMPA),
        placa=dict(x=g.X0 + 160.0, y=g.Z_PLACA, z=-g.Y0, girar=180),   # placa girada 180° em torno do eixo y
        joystick=dict(W=g.JW, D=g.JD, H=g.JH + g.JTAMPO),
        placaJoy=dict(x=g.JOY_X0, y=g.JOY_ZP, z=-g.JOY_YB),          # COMEL JOY sem girar
    )
    # conectores da parede de trás, para os cabos da cena "mesa" (monitor VGA e fonte de 12 V)
    con = {n: (g.XP(x), g.Z_TOPO_PLACA + z) for n, x, z, _ in g.CON_TRAS}
    meta["vga"] = dict(x=round(con["VGA"][0], 2), y=round(con["VGA"][1], 2))
    meta["p4"] = dict(x=round(con["12 V"][0], 2), y=round(con["12 V"][1], 2))
    (REPO / "docs/3d/impressao-3d.json").write_text(json.dumps(meta, indent=1))
    print(f"✓ {out.relative_to(REPO)} ({out.stat().st_size / 1e6:.1f} MB) + impressao-3d.json")
