"""Genera el aplicativo (_site/index.html) a partir del Excel final.

Lee los datos de entrada y los ALFA de excel/Calculos_GA_IESS_Escenario1.xlsx
y los inserta en app/plantilla.html.

Uso:  python scripts/construir.py
"""
import json
import shutil
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parent.parent
EXCEL = RAIZ / "excel" / "Calculos_GA_IESS_Escenario1.xlsx"
PLANTILLA = RAIZ / "app" / "plantilla.html"
SALIDA = RAIZ / "_site"

ADM = ["ADG", "SGSIF", "SSC", "SGRT"]          # hojas de cada administradora
FILA_PARAM = {"ADG": 9, "SGSIF": 10, "SSC": 11, "SGRT": 12}  # filas en Parámetros
ULTIMO_ANIO = 2025                             # último año que entra en el promedio (B25 y B26 de cada hoja)


def num(v, donde):
    if not isinstance(v, (int, float)):
        raise SystemExit(
            f"Falta un número en {donde} (se leyó {v!r}). "
            "Abre el Excel, revisa la celda y guárdalo desde Excel para que se guarden los valores calculados."
        )
    return v


def hoja_resultados(wb):
    for nombre in ("Resultados", "Resultados 1"):
        if nombre in wb.sheetnames:
            return wb[nombre]
    raise SystemExit("No encuentro la hoja 'Resultados' ni 'Resultados 1'.")


def alfas(wb, archivo):
    p = wb["Parámetros"]
    return [num(p[f"I{FILA_PARAM[a]}"].value, f"{archivo} > Parámetros!I{FILA_PARAM[a]}") for a in ADM]


def leer():
    wb = load_workbook(EXCEL, data_only=True)
    p = wb["Parámetros"]
    r = hoja_resultados(wb)
    n = EXCEL.name

    # % utilizado histórico de cada administradora (columna E, 2015 a ULTIMO_ANIO)
    years, E = [], {}
    for a in ADM:
        ws = wb[a]
        filas = [f for f in range(5, 40) if isinstance(ws[f"A{f}"].value, int) and ws[f"A{f}"].value <= ULTIMO_ANIO]
        ys = [ws[f"A{f}"].value for f in filas]
        if not years:
            years = ys
        E[a] = [num(ws[f"E{f}"].value, f"{n} > {a}!E{f}") for f in filas]

    prima = {a: num(wb[a]["C21"].value, f"{n} > {a}!C21") for a in ADM}
    actual = [num(p[f"D{FILA_PARAM[a]}"].value, f"{n} > Parámetros!D{FILA_PARAM[a]}") for a in ADM]

    # Primas de la C.D. 682: son las primas propuestas
    cd682 = [num(p[f"F{FILA_PARAM[a]}"].value, f"{n} > Parámetros!F{FILA_PARAM[a]}") for a in ADM]

    MS = {}
    for f in range(27, 45):
        y = p[f"A{f}"].value
        if isinstance(y, int):
            MS[str(y)] = num(p[f"B{f}"].value, f"{n} > Parámetros!B{f}")

    anterior = [num(r[c].value, f"{n} > Resultados!{c}") for c in ("AQ88", "AQ90", "AQ91", "AQ92")]
    BH = [num(r[f"BH{f}"].value, f"{n} > Resultados!BH{f}") for f in range(121, 127)]

    # Ingresos y gastos reales (hoja Datos) de los años con dato real después de 2023
    d = wb["Datos"]
    gasto, ingreso = {}, {}
    for f in range(5, 60):
        y = d[f"A{f}"].value
        if isinstance(y, int) and 2024 <= y <= 2025:
            ingreso[str(y)] = [num(d.cell(f, 2 + 2 * i).value, f"{n} > Datos fila {f}") for i in range(4)]
            gasto[str(y)] = [num(d.cell(f, 3 + 2 * i).value, f"{n} > Datos fila {f}") for i in range(4)]

    datos = {
        "E": E, "years": years, "primaMS": prima, "MS": MS, "anterior": anterior,
        "BH": BH, "actual": actual, "cd682": cd682, "gasto": gasto, "ingreso": ingreso,
        "B4": num(p["B4"].value, f"{n} > Parámetros!B4"),
    }
    return datos, alfas(wb, n)


def main():
    datos, defs = leer()
    html = PLANTILLA.read_text(encoding="utf-8")
    html = html.replace("__DATOS__", json.dumps(datos, ensure_ascii=False))
    html = html.replace("__ALFAS__", json.dumps(defs))
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    shutil.copytree(RAIZ / "app", SALIDA, ignore=shutil.ignore_patterns("plantilla.html"))
    (SALIDA / "index.html").write_text(html, encoding="utf-8")
    (SALIDA / "datos.json").write_text(json.dumps({"datos": datos, "alfas": defs}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Aplicativo generado en", SALIDA / "index.html")
    print("ALFA:", defs)


if __name__ == "__main__":
    main()
