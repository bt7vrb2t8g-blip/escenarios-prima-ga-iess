# Escenarios de la prima de gastos de administración (IESS)

Este repositorio guarda los Excel finales de los dos escenarios y genera, a partir de ellos, el aplicativo interactivo que se publica en GitHub Pages.

- **Escenario 1:** la prima de gastos de administración se mantiene en 0,80%. Salud queda en 0,190%, como en la C.D. 682, y el sobrante va a la ADG.
- **Escenario 2:** la prima baja a 0,60% y el 0,20% liberado va completo al IVM.

## Carpetas

| Carpeta | Qué contiene |
|---|---|
| `excel/` | Los dos Excel finales. **Son la fuente de todos los datos del aplicativo.** |
| `app/` | El diseño del aplicativo (`plantilla.html`) y el logo. |
| `scripts/construir.py` | Lee los Excel y genera el aplicativo en `_site/`. |
| `.github/workflows/pages.yml` | Cada vez que cambia algo en `main`, vuelve a generar el aplicativo y lo publica. |

## Cómo actualizar un Excel

1. Edita el Excel en tu computadora y **guárdalo desde Excel** (así se guardan los valores calculados).
2. En GitHub, entra a la carpeta `excel/` → **Add file → Upload files**.
3. Sube el archivo **con el mismo nombre** (`Calculos_GA_IESS_Escenario1.xlsx` o `Calculos_GA_IESS_Escenario2.xlsx`) y pulsa **Commit changes**.
4. En unos 2 minutos el aplicativo se actualiza solo. Puedes seguir el avance en la pestaña **Actions**.

Si usas GitHub Desktop, basta con reemplazar el archivo en la carpeta `excel/` del repositorio clonado, hacer *commit* y *push*.

## Qué toma el aplicativo de los Excel

- % utilizado histórico de cada administradora (hojas ADG, SGSIF, SSC, SGRT, columna E).
- Prima C.D. 101 de cada administradora (Parámetros, columna D) y prima MS (C21 de cada hoja).
- ALFA de cada seguro con el que abre cada escenario (Parámetros, columna I "ALFA aplicado").
- Masa salarial 2024-2030 (Parámetros, A27:B33).
- Ingresos y gastos reales 2024-2025 (hoja Datos).
- Porcentajes de reparto art. 6 (Resultados BH121:BH126), del excedente a Salud/SSC (Resultados L32:L33), del 0,20% liberado (Resultados O36:O38) y los ingresos base para los topes legales (Resultados AQ88, AQ90:AQ92).
- Prima total de cada escenario (Parámetros B4 y B5).

**Reparto en el escenario 1:** Salud queda en su prima de la C.D. 682 (Parámetros F10), SSC conserva su prima C.D. 101 (0,050%), Riesgos queda con su prima técnica y la ADG recibe el resto hasta 0,80%. La misma regla está en el Excel del escenario 1 (Resultados 1 AB66:AB67 y AE70). El ALFA de la ADG mueve su prima técnica, no su prima propuesta.

**Reparto en el escenario 2:** lo que sobra de la ADG y Riesgos, menos el 0,20% liberado, se reparte a Salud y SSC 88,05% / 11,95%. Si después de liberar el 0,20% el resultado es negativo, el recorte lo asume SSC y Salud conserva su prima C.D. 101 (0,080%). La misma regla está en el Excel del escenario 2 (Resultados AB66:AB67).

**Importante:** el aplicativo reproduce las fórmulas de los Excel en JavaScript. Si cambias **datos** o **parámetros**, el aplicativo se actualiza solo. Si cambias la **lógica** de una fórmula (por ejemplo, cómo se reparte el excedente), también hay que ajustar `app/plantilla.html`.

## ALFA óptimo

Al abrir cada escenario, el aplicativo busca entre todas las combinaciones de ALFA de la ADG y de Riesgos (de 0 a 4, en pasos de 0,1 en el escenario 1 y de 0,05 en el escenario 2) la que lleva **más dinero a los fondos deficitarios** (IVM, Salud y Campesino) en 2026-2030, con estas condiciones:

- cada administradora cubre su gasto real de 2024 y 2025 con su prima propuesta, con un sobrante de al menos 0,3 millones cada año;
- ninguna queda por debajo de su prima técnica;
- la ADG mantiene un sobrante en 2026 de al menos 35 millones en el escenario 1 y 30 millones en el escenario 2. Si ninguna combinación cumple todo, se muestra la de menor faltante y se indica qué administradora y año quedan descubiertos.

Esa combinación se usa como valor inicial. Los ALFA de Salud y SSC se toman del Excel, porque no cambian sus primas propuestas.

## Generarlo en tu computadora (opcional)

```
pip install openpyxl
python scripts/construir.py
```

Luego abre `_site/index.html` en el navegador.
