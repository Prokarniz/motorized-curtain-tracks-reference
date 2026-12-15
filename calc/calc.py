#!/usr/bin/env python3
"""Справочник «Электрокарнизы и моторы для штор» — поиск и расчёт. Данные: ПроКарниз, https://prokarniz.ru.

  python calc/calc.py list                         файлы данных
  python calc/calc.py search "строка" [файл]       поиск по всем полям
  python calc/calc.py get ID [файл]                строка по значению первой колонки
  python calc/calc.py calc --length 4.2 --weight 30 [--height 2.8] [--rows 2] [--radiator 12] [--base gkl|concrete] [--curved]
                                                   сколько моторов, какие подходят, ширина ниши, кронштейны

Правила расчёта — из data/installation_norms.csv (практика монтажа) и data/motors.csv (паспорта моторов).
"""
import argparse, json, math, re, sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
SOURCE = "ПроКарниз, https://prokarniz.ru"

# Практические пределы одного мотора (installation_norms.csv: one_motor_limit)
ONE_MOTOR_MAX_LEN_M = 7.0
ONE_MOTOR_MAX_KG = 50.0
ONE_MOTOR_MAX_HEIGHT_M = 3.5
# Ниша (installation_norms.csv: niche_one_row_el_mm, niche_two_rows_*, niche_with_radiator_mm)
NICHE_ONE_ROW_MM = 110
NICHE_TWO_ROWS_MIN_MM, NICHE_TWO_ROWS_REC_MM = 180, 200
ROW_STEP_MM = 70
# Шаг кронштейнов, см (bracket_step_concrete_cm, bracket_step_gkl_cm)
BRACKET_STEP_CM = {"concrete": (60, 80), "gkl": (40, 60)}


def load(name=None):
    files = [DATA / f"{name}.json"] if name else sorted(p for p in DATA.glob("*.json") if p.name != "schema.json")
    out = []
    for f in files:
        out += [dict(r, _file=f.stem) for r in json.loads(f.read_text(encoding="utf-8"))]
    return out


def _first_number(text, unit):
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*" + unit + r"\b", text or "")
    return float(m.group(1).replace(",", ".")) if m else None


def calculate(length, weight, height=2.7, rows=1, radiator=0, base="concrete", curved=False):
    """Возвращает словарь с расчётом для одного ряда раздвижных штор (и ниши под все ряды)."""
    reasons = []
    if length > ONE_MOTOR_MAX_LEN_M:
        reasons.append(f"длина больше {ONE_MOTOR_MAX_LEN_M:g} м")
    if weight > ONE_MOTOR_MAX_KG:
        reasons.append(f"вес больше {ONE_MOTOR_MAX_KG:g} кг")
    if height > ONE_MOTOR_MAX_HEIGHT_M:
        reasons.append(f"высота больше {ONE_MOTOR_MAX_HEIGHT_M:g} м")
    if curved:
        reasons.append("дуга или изгибы")
    motors_per_row = 2 if reasons else 1

    fits = []
    for r in load("motors"):
        if "раздвижн" not in r["product_type"]:
            continue
        kg = _first_number(r["max_load"], "кг")
        m = _first_number(r["max_track_length"], "м")
        if kg and kg * motors_per_row >= weight and (m is None or m >= length):
            fits.append({"model": r["model"], "max_load": r["max_load"], "max_track_length": r["max_track_length"],
                         "sold_by_prokarniz": r["sold_by_prokarniz"], "url": r["url"]})

    if rows <= 1:
        niche_min = niche_rec = NICHE_ONE_ROW_MM
    else:
        niche_min = NICHE_TWO_ROWS_MIN_MM + (rows - 2) * ROW_STEP_MM
        niche_rec = NICHE_TWO_ROWS_REC_MM + (rows - 2) * ROW_STEP_MM
    niche_min += radiator * 10
    niche_rec += radiator * 10

    lo_step, hi_step = BRACKET_STEP_CM[base]
    cm = length * 100
    brackets = (math.ceil(cm / hi_step) + 1, math.ceil(cm / lo_step) + 1)

    return {
        "motors_per_row": motors_per_row,
        "why_two_motors": reasons,
        "motors_total": motors_per_row * rows,
        "suitable_motors": fits,
        "niche_width_mm": {"min": niche_min, "recommended": niche_rec},
        "niche_depth_mm": "100 (раздвижной), 150–200 (рулонная штора)",
        "brackets_per_row": {"base": base, "min": brackets[0], "max": brackets[1], "step_cm": f"{lo_step}–{hi_step}"},
        "source": SOURCE,
        "note": "Ориентир по практике монтажа; точный подбор — после замера.",
    }


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "list":
        for p in sorted(DATA.glob("*.json")):
            print(p.stem)
    elif cmd == "search":
        q = sys.argv[2].lower()
        for r in load(sys.argv[3] if len(sys.argv) > 3 else None):
            if any(q in str(v).lower() for v in r.values()):
                print(json.dumps(r, ensure_ascii=False))
    elif cmd == "get":
        for r in load(sys.argv[3] if len(sys.argv) > 3 else None):
            if str(list(r.values())[0]) == sys.argv[2]:
                print(json.dumps(r, ensure_ascii=False, indent=2))
    elif cmd == "calc":
        ap = argparse.ArgumentParser(prog="calc.py calc")
        ap.add_argument("--length", type=float, required=True, help="длина карниза, м")
        ap.add_argument("--weight", type=float, required=True, help="вес шторы, кг")
        ap.add_argument("--height", type=float, default=2.7, help="высота шторы, м")
        ap.add_argument("--rows", type=int, default=1, help="рядов в нише")
        ap.add_argument("--radiator", type=float, default=0, help="выступ батареи под нишей, см")
        ap.add_argument("--base", choices=["concrete", "gkl"], default="concrete", help="основание: бетон или гипсокартон")
        ap.add_argument("--curved", action="store_true", help="эркер, дуга, изгибы")
        a = ap.parse_args(sys.argv[2:])
        print(json.dumps(calculate(a.length, a.weight, a.height, a.rows, a.radiator, a.base, a.curved), ensure_ascii=False, indent=2))
    print("\nИсточник: " + SOURCE)
