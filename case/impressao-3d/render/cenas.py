#!/usr/bin/env python3
"""Monta as cenas 3D (GLB) das peças impressas para as imagens do README. Rodar de dentro desta pasta."""
import sys
from pathlib import Path

import numpy as np
import trimesh

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import gerar_impressao3d as g  # noqa: E402

STL = AQUI.parent / "stl"
REPO = AQUI.parents[2]
OUT = AQUI / "cenas"
OUT.mkdir(exist_ok=True)


def peca(nome, cor, mover=(0, 0, 0), metal=0.0, rug=0.55):
    m = trimesh.load(STL / f"{nome}.stl")
    m.apply_translation(mover)
    m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
        baseColorFactor=[c / 255 for c in cor] + [1.0], metallicFactor=metal, roughnessFactor=rug))
    return m


def placa():
    s = trimesh.load(REPO / "docs/3d/comel-pth.glb")
    T = np.array([[-1, 0, 0, g.X0 + 160.0], [0, 0, 1, g.Y0], [0, 1, 0, g.Z_PLACA], [0, 0, 0, 1]], float)  # sem espelhar
    s.apply_transform(T)
    return s


def placa_joy():
    """Placa COMEL JOY no joystick: vista de cima igual à do KiCad (x → +X, y → −Y)."""
    s = trimesh.load(REPO / "docs/3d/comel-joy.glb")
    T = np.array([[1, 0, 0, g.JOY_X0], [0, 0, -1, g.JOY_YB], [0, 1, 0, g.JOY_ZP], [0, 0, 0, 1]], float)
    s.apply_transform(T)
    return s


def cena(nome, itens):
    sc = trimesh.Scene()
    for it in itens:
        if isinstance(it, trimesh.Scene):
            for nn in it.graph.nodes_geometry:
                tf, gn = it.graph[nn]
                geo = it.geometry[gn].copy()
                geo.apply_transform(tf)
                sc.add_geometry(geo)
        else:
            sc.add_geometry(it)
    sc.export(OUT / f"{nome}.glb")
    print("✓", nome)


def cil(r, h, cor, pos, metal=0.0):
    m = trimesh.creation.cylinder(radius=r, height=h, sections=64)
    m.apply_translation([pos[0], pos[1], pos[2] + h / 2])
    m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
        baseColorFactor=[c / 255 for c in cor] + [1.0], metallicFactor=metal, roughnessFactor=0.35))
    return m


def esfera(r, cor, pos):
    m = trimesh.creation.icosphere(subdivisions=4, radius=r)
    m.apply_translation(pos)
    m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
        baseColorFactor=[c / 255 for c in cor] + [1.0], metallicFactor=0.0, roughnessFactor=0.25))
    return m


AREIA, TAMPA, PRETO, GRAFITE, VERMELHO = [205, 170, 110], [222, 196, 146], [36, 36, 40], [52, 52, 60], [190, 30, 35]

if __name__ == "__main__":
    base = lambda: peca("comel-pth-caixa-base", AREIA)
    tampa = lambda dz=0: peca("comel-pth-caixa-tampa", TAMPA, (0, 0, dz))
    rx, ry = g.B(*g.SW1)
    pino = lambda dz=0: peca("comel-pth-pino-reset", VERMELHO, (rx, ry, g.Z_TOPO_PLACA + 5.5 + dz))
    cena("caixa-explodida", [base(), placa(), tampa(55), pino(55)])
    cena("caixa-fechada", [base(), placa(), tampa(), pino()])
    cena("caixa-aberta", [base(), placa()])
    # joystick: alavanca (bastão + bola) e 2 botões simplificados
    ax, ay = g.ALAVANCA
    z0 = g.JH + g.JTAMPO
    joy = [peca("joystick-base", PRETO), peca("joystick-tampo", GRAFITE),
           cil(13, 1.2, [20, 20, 22], (ax, ay, z0)), cil(4, 33, [200, 200, 205], (ax, ay, z0), metal=0.8),
           esfera(17.5, VERMELHO, (ax, ay, z0 + 33 + 15))]
    for x, y in g.BOTOES:
        joy += [cil(16.5, 3.0, [235, 235, 235], (x, y, z0)), cil(12.0, 5.5, VERMELHO, (x, y, z0))]
    cena("joystick", joy)
    joy_exp = [peca("joystick-base", PRETO), placa_joy(), peca("joystick-tampo", GRAFITE, (0, 0, 60))]
    cena("joystick-explodido", joy_exp)
    cena("joystick-aberto", [peca("joystick-base", PRETO), placa_joy()])
