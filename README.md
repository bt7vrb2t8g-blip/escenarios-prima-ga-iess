# Escenarios de la prima de gastos de administración (IESS)

Este repositorio guarda los Excel finales de los dos escenarios y genera, a partir de ellos, el aplicativo interactivo que se publica en GitHub Pages.

- **Escenario 1:** la prima de gastos de administración se mantiene en 0,80%. Las primas son las mismas de la C.D. 682: ADG 0,52%, Salud 0,19%, SSC 0,07% y Riesgos 0,02%.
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

- % utilizado histórico de cada administradora (hojas ADG, SGSIF, SSC, SGRT, columna E). En 2025 y 2026 es el gasto ÷ (prima C.D. 101 × masa salarial), porque los ingresos de esos años ya siguen la C.D. 682.
- Prima C.D. 101 de cada administradora (Parámetros, columna D) y prima MS (C21 de cada hoja).
- ALFA de cada seguro con el que abre cada escenario (Parámetros, columna I "ALFA aplicado").
- Masa salarial 2024-2030 (Parámetros, A27:B33).
- Ingresos y gastos reales 2024-2025 (hoja Datos).
- Porcentajes de reparto art. 6 (Resultados BH121:BH126), del 0,20% liberado (Resultados O36:O38) y los ingresos base para los topes legales (Resultados AQ88, AQ90:AQ92).
- Prima total de cada escenario (Parámetros B4 y B5).

**Primas del escenario 1:** se toman de la C.D. 682 (Parámetros F9:F12). El aplicativo las compara con las primas técnicas calculadas con datos 2015-2026 (promedio + 2 desviaciones estándar), que quedan por debajo. El dato de 2026 es de enero a noviembre, llevado a 12 meses. La comparación también está en el Excel (Resultados 1 AG69:AI74). SSC y Riesgos superan su tope legal estimado del 4%, así que una parte queda sin asignar; ese tope depende de los otros ingresos escritos en Resultados AQ91 y AQ92.

**Reparto en el escenario 2:** las primas propuestas van con 2 decimales. La ADG y Riesgos quedan en su prima técnica redondeada (0,46% y 0,02%). El 0,12% que resta hasta el 0,60% se reparte entre Salud y SSC en proporción a su gasto real de 2025 (66,9% / 33,1%, hoja Datos): Salud 0,08% y SSC 0,04%. Riesgos supera su tope legal estimado del 4%, así que una parte queda sin asignar. La misma regla está en el Excel del escenario 2 (Resultados Z64 y AB65:AD68).

**Importante:** el aplicativo reproduce las fórmulas de los Excel en JavaScript. Si cambias **datos** o **parámetros**, el aplicativo se actualiza solo. Si cambias la **lógica** de una fórmula (por ejemplo, cómo se reparte el excedente), también hay que ajustar `app/plantilla.html`.

## ALFA por defecto

El aplicativo abre cada escenario con los ALFA del Excel (Parámetros, columna I).

- **ALFA 2 en los dos escenarios:** un margen de 2 desviaciones estándar. Con los datos de 2015-2026 habría cubierto el gasto en 47 de 48 casos (97,9%); la excepción es Salud en 2025, que queda cubierta con la prima propuesta. En el escenario 1 el ALFA solo cambia la prima técnica, no la propuesta.
- **ADG en el escenario 2:** ALFA 1,50 (habría cubierto 11 de sus 12 años), porque con 2 las primas técnicas suman 0,613% y no caben en el 0,600%.

En el escenario 2, los ALFA de Salud y SSC no cambian sus primas propuestas.

## Generarlo en tu computadora (opcional)

```
pip install openpyxl
python scripts/construir.py
```

Luego abre `_site/index.html` en el navegador.
