# Escenarios de la prima de gastos de administración (IESS)

Este repositorio guarda el Excel final y genera, a partir de él, el aplicativo interactivo que se publica en GitHub Pages.

- **Primas:** se mantienen las de la C.D. 682 (ADG 0,52%, Salud 0,19%, SSC 0,07% y Riesgos 0,02%; total 0,80%).
- **Excedente de la ADG:** va solo a los tres fondos deficitarios (IVM 65,36%, Salud 30,50% y SSC 4,14%), en proporción a lo que cada uno recibe del aporte del 20,60%. Son los porcentajes de la Disposición Transitoria Única de la C.D. 682. Aplicarlos cada año requiere reformar su art. 6.

La versión anterior, con el escenario 2 (prima de 0,60%), está en el historial del repositorio (commit `7a3c520`).

## Carpetas

| Carpeta | Qué contiene |
|---|---|
| `excel/` | El Excel final. **Es la fuente de todos los datos del aplicativo.** |
| `app/` | El diseño del aplicativo (`plantilla.html`) y el logo. |
| `scripts/construir.py` | Lee el Excel y genera el aplicativo en `_site/`. |
| `.github/workflows/pages.yml` | Cada vez que cambia algo en `main`, vuelve a generar el aplicativo y lo publica. |

## Cómo actualizar un Excel

1. Edita el Excel en tu computadora y **guárdalo desde Excel** (así se guardan los valores calculados).
2. En GitHub, entra a la carpeta `excel/` → **Add file → Upload files**.
3. Sube el archivo **con el mismo nombre** (`Calculos_GA_IESS_Escenario1.xlsx`) y pulsa **Commit changes**.
4. En unos 2 minutos el aplicativo se actualiza solo. Puedes seguir el avance en la pestaña **Actions**.

Si usas GitHub Desktop, basta con reemplazar el archivo en la carpeta `excel/` del repositorio clonado, hacer *commit* y *push*.

## Qué toma el aplicativo del Excel

- Gasto histórico de cada administradora respecto a la masa salarial (hojas ADG, SGSIF, SSC, SGRT, columna G), de 2015 a 2025. Es el % utilizado (gasto ÷ ingreso del balance) × la prima que rigió ese año: C.D. 101 hasta 2024 y C.D. 682 desde 2025. El dato de 2026 está en el Excel como referencia, pero no entra en el cálculo.
- Prima C.D. 101 de cada administradora (Parámetros, columna D), solo para comparar.
- El gasto esperado es el promedio 2015-2025 de ese gasto (% de la masa salarial) × masa salarial, sin tope legal. El tope solo limita lo que recibe cada administradora.
- ALFA de cada seguro (Parámetros, columna I "ALFA aplicado").
- Masa salarial 2024-2030 (Parámetros, A27:B33).
- Ingresos y gastos reales 2024-2025 (hoja Datos).
- Porcentajes de reparto del excedente de la ADG (Resultados 1 BH121:BH126) y los ingresos base para los topes legales (Resultados 1 AQ88, AQ90:AQ92).
- Prima total (Parámetros B4).

**Primas propuestas:** se toman de la C.D. 682 (Parámetros F9:F12). El aplicativo las compara con las primas técnicas calculadas con datos 2015-2025 (promedio + 3 desviaciones estándar). Quedan por debajo, salvo la de la ADG (0,530% frente a 0,520%). La comparación también está en el Excel (Resultados 1 AG69:AI74). Riesgos supera su tope legal del 4%, así que una pequeña parte queda sin asignar. Los topes de Salud, SSC y Riesgos usan los totales por seguro del Presupuesto Consolidado del IESS 2025, llevados a cada año con la masa salarial (Parámetros C37:C39).

**Importante:** el aplicativo reproduce las fórmulas del Excel en JavaScript. Si cambias **datos** o **parámetros**, el aplicativo se actualiza solo. Si cambias la **lógica** de una fórmula (por ejemplo, cómo se reparte el excedente), también hay que ajustar `app/plantilla.html`.

## ALFA por defecto

El aplicativo abre con los ALFA del Excel (Parámetros, columna I): 3 para todos, como en el estudio de la C.D. 682. Con los datos de 2015-2025 ese margen habría cubierto el gasto en los 44 casos. El ALFA solo cambia la prima técnica, no la propuesta. La técnica de la ADG (0,530%) supera su prima (0,520%) por la mayor variabilidad que causa la reducción del gasto en 2025; la prima vigente equivale a un ALFA de 2,80 y supera el gasto de todos los años analizados.

## Generarlo en tu computadora (opcional)

```
pip install openpyxl
python scripts/construir.py
```

Luego abre `_site/index.html` en el navegador.
