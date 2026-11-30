#!/usr/bin/env python3
"""Exporta os arquivos de fabricação e documentação via kicad-cli (KiCad ≥ 7).

Saída por placa em hardware/<placa>/fab/:
    gerbers/ + <placa>-gerbers.zip   Gerber X2 + Excellon (pronto p/ JLCPCB/PCBWay)
    <placa>-pos.csv                  pick-and-place (face superior)
    <placa>-bom.csv                  lista de materiais agrupada
    <placa>-jlcpcb-bom.csv           BOM no formato da montagem da JLCPCB (Comment, Designator, Footprint, LCSC)
    <placa>-jlcpcb-cpl.csv           posições no formato da JLCPCB (Designator, Mid X, Mid Y, Layer, Rotation)
    <placa>.step                     modelo 3D completo (placa + componentes)
    <placa>-schematic.pdf            esquemático
    <placa>-assembly.pdf             desenho de montagem (F.Fab)
"""
from __future__ import annotations

import csv
import os
import shutil
import subprocess
import sys
import zipfile
from collections import OrderedDict
from pathlib import Path

from designs import COMEL_PARTS, COMEL_PTH_PARTS, JOY_PARTS

ROOT = Path(__file__).resolve().parents[2]
ENV = dict(os.environ,
           KICAD6_3DMODEL_DIR=os.environ.get("KICAD6_3DMODEL_DIR", "/usr/share/kicad/3dmodels"),
           KICAD7_3DMODEL_DIR=os.environ.get("KICAD7_3DMODEL_DIR", "/usr/share/kicad/3dmodels"),
           KICAD7_FOOTPRINT_DIR=os.environ.get("KICAD7_FOOTPRINT_DIR", "/usr/share/kicad/footprints"))
LAYERS = "F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts"


def cli(*args):
    r = subprocess.run(["kicad-cli", *args], env=ENV, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout, r.stderr)
        raise SystemExit(f"kicad-cli falhou: {' '.join(args[:3])}")


def generic(p):
    fp = p.fp.split(":")[1]
    size = fp.split("_")[1] if "_" in fp else fp
    if fp.startswith("R_Axial"):
        return "Resistor de filme metálico 1/4 W 1 % (axial)"
    if fp.startswith("C_Disc"):
        return "Capacitor cerâmico disco 50 V, passo 5 mm (104 = 100 nF, 103 = 10 nF)"
    if fp.startswith("CP_Radial"):
        d = fp.split("_")[2].replace("D", "Ø ").replace(".0mm", " mm").replace("mm", " mm").replace("  ", " ")
        v = p.value.split("/")[1] if "/" in p.value else ""
        return f"Capacitor eletrolítico radial {v} 105 °C, {d}".replace(", Ø", ", Ø")
    if p.lib == "Device:R":
        return f"Resistor SMD {size} 1 %"
    if p.lib == "Device:C":
        return f"Capacitor cerâmico SMD {size} " + ("X5R 16 V" if p.value.endswith("u") else "X7R")
    if p.lib == "Device:C_Polarized":
        return f"Capacitor eletrolítico SMD {fp.replace('CP_Elec_', '')} mm"
    return p.desc


def bom(parts, path: Path):
    """BOM de compra: agrupada por valor + footprint."""
    groups: "OrderedDict[tuple, list]" = OrderedDict()
    prio = {"U": 0, "Q": 1, "D": 2, "F": 3, "R": 4, "C": 5, "J": 6, "S": 6, "T": 7, "H": 8}
    key_ref = lambda p: (prio.get(p.ref[0], 3), p.lib, p.fp, p.value)
    for p in sorted(parts, key=key_ref):
        val = "—" if p.lib in ("Connector:TestPoint", "Mechanical:MountingHole_Pad") else p.value
        groups.setdefault((val, p.fp.split(":")[1], generic(p), p.mpn, p.dnp), []).append(p)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Item", "Qtd", "Referências", "Valor", "Footprint", "Descrição", "MPN", "Nota"])
        for i, ((val, fp, desc, mpn, _dnp), ps) in enumerate(groups.items(), 1):
            refs = sorted((p.ref for p in ps), key=lambda r: (r.rstrip("0123456789"), int("".join(c for c in r if c.isdigit()) or 0)))
            notes = sorted({p.note for p in ps if p.note} | ({"NÃO MONTAR (opcional)"} if all(p.dnp for p in ps) else set()))
            w.writerow([i, len(ps), " ".join(refs), val, fp, desc, mpn, " / ".join(notes)])
    # Tabela detalhada (função de cada referência)
    with path.with_name(path.stem.replace("-bom", "-parts") + ".csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Referência", "Valor", "Footprint", "Função", "Redes (pino:rede)", "Nota"])
        for p in sorted(parts, key=lambda p: (p.ref.rstrip("0123456789"), int("".join(c for c in p.ref if c.isdigit()) or 0))):
            w.writerow([p.ref, p.value, p.fp.split(":")[1], p.desc,
                        " ".join(f"{k}:{v or 'NC'}" for k, v in p.pins.items()), p.note])
    return len(groups), len(parts)


# Fora da montagem da fábrica: o que não é componente (furos, pontos de teste, jumpers de solda),
# o Pico (vai encaixado nas barras fêmea) e o que só se monta com RS-232 (dnp).
def jlc_skip(p) -> bool:
    return p.dnp or p.ref.startswith(("H", "TP", "JP")) or p.ref in ("U1", "J4")


def jlcpcb(parts, pos_csv: Path, fab: Path, name: str):
    use = {p.ref: p for p in parts if not jlc_skip(p)}
    groups: "OrderedDict[tuple, list]" = OrderedDict()
    for p in sorted(use.values(), key=lambda p: (p.ref[0], int("".join(c for c in p.ref if c.isdigit()) or 0))):
        # conectores: o MPN no Comment ajuda a JLCPCB a achar a peça
        comment = p.mpn if p.ref.startswith("J") and p.mpn else p.value
        groups.setdefault((comment, p.fp.split(":")[1], p.mpn or ""), []).append(p.ref)
    with open(fab / f"{name}-jlcpcb-bom.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #", "MPN"])
        for (val, fp, mpn), refs in groups.items():
            w.writerow([val, ",".join(refs), fp, "", mpn])
    n = 0
    with open(pos_csv, newline="", encoding="utf-8") as fi, \
         open(fab / f"{name}-jlcpcb-cpl.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.writer(fo)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for r in csv.DictReader(fi):
            if r["Ref"] not in use:
                continue
            w.writerow([r["Ref"], f'{float(r["PosX"]):.3f}mm', f'{float(r["PosY"]):.3f}mm',
                        "Top" if r["Side"] == "top" else "Bottom", f'{float(r["Rot"]) % 360:.0f}'])
            n += 1
    return len(groups), n


def export(name: str, parts):
    hw = ROOT / "hardware" / name
    pcb, sch = hw / f"{name}.kicad_pcb", hw / f"{name}.kicad_sch"
    fab = hw / "fab"
    if fab.exists():
        shutil.rmtree(fab)
    g = fab / "gerbers"
    g.mkdir(parents=True)

    cli("pcb", "export", "gerbers", "--layers", LAYERS, "--subtract-soldermask", "-o", f"{g}/", str(pcb))
    cli("pcb", "export", "drill", "--format", "excellon", "--excellon-separate-th", "--generate-map",
        "--map-format", "pdf", "-o", f"{g}/", str(pcb))
    with zipfile.ZipFile(fab / f"{name}-gerbers.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(g.iterdir()):
            z.write(f, f.name)
    cli("pcb", "export", "pos", "--format", "csv", "--units", "mm", "--side", "front",
        "-o", str(fab / f"{name}-pos.csv"), str(pcb))
    cli("pcb", "export", "step", "--force", "--user-origin", "100x100mm", "-o", str(fab / f"{name}.step"), str(pcb))
    cli("sch", "export", "pdf", "-o", str(fab / f"{name}-schematic.pdf"), str(sch))
    cli("pcb", "export", "pdf", "--layers", "F.Fab,Edge.Cuts", "--include-border-title",
        "-o", str(fab / f"{name}-assembly.pdf"), str(pcb))
    n_lines, n_parts = bom(parts, fab / f"{name}-bom.csv")
    if any(p.fp.startswith(("Resistor_SMD", "Capacitor_SMD")) for p in parts):   # só a versão SMD vai para montagem
        j_lines, j_parts = jlcpcb(parts, fab / f"{name}-pos.csv", fab, name)
        print(f"  JLCPCB: BOM {j_lines} linhas, CPL {j_parts} posições")
    print(f"✓ {name}: {len(list(g.iterdir()))} arquivos Gerber/drill, BOM {n_lines} linhas / {n_parts} itens, STEP, PDFs")


if __name__ == "__main__":
    export("comel", COMEL_PARTS)
    export("comel-pth", COMEL_PTH_PARTS)
    export("comel-joy", JOY_PARTS)
    import lista_compras                                  # lista de compras por etapa da versão PTH
    lista_compras.main()
