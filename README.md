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

- % utilizado histórico de cada administradora (hojas ADG, SGSIF, SSC, SGRT, columna E).
- Prima C.D. 101 de cada administradora (Parámetros, columna D) y prima MS (C21 de cada hoja).
- ALFA de cada seguro con el que abre cada escenario (Parámetros, columna I "ALFA aplicado").
- Masa salarial 2024-2030 (Parámetros, A27:B33).
- Ingresos y gastos reales 2024-2025 (hoja Datos).
- Porcentajes de reparto art. 6 (Resultados BH121:BH126), del excedente a Salud/SSC (Resultados L32:L33), del 0,20% liberado (Resultados O36:O38) y los ingresos base para los topes legales (Resultados AQ88, AQ90:AQ92).
- Prima total de cada escenario (Parámetros B4 y B5).

**Primas del escenario 1:** se toman de la C.D. 682 (Parámetros F9:F12). El aplicativo repite el proceso de la resolución con datos 2015-2026 (promedio + 3 desviaciones estándar, y el sobrante a Salud y SSC 88,05% / 11,95%) y lo compara con la C.D. 682, con 2 decimales. El dato de 2026 es de enero a noviembre, llevado a 12 meses. La comprobación también está en el Excel (Resultados 1 AG69:AI74). SSC y Riesgos superan su tope legal estimado del 4%, así que una parte queda sin asignar; ese tope depende de los otros ingresos escritos en Resultados AQ91 y AQ92.

**Reparto en el escenario 2:** las primas propuestas van con 2 decimales: la ADG y Riesgos toman su prima técnica redondeada (0,46% y 0,02%). Lo que sobra de la ADG y Riesgos, menos el 0,20% liberado, se reparte a Salud y SSC 88,05% / 11,95%. Si después de liberar el 0,20% el resultado es negativo, el recorte lo asume SSC y Salud conserva su prima C.D. 101 (0,08%); SSC queda en 0,04%. Riesgos supera su tope legal estimado del 4%, así que una parte queda sin asignar. La misma regla está en el Excel del escenario 2 (Resultados AB66:AB67).

**Importante:** el aplicativo reproduce las fórmulas de los Excel en JavaScript. Si cambias **datos** o **parámetros**, el aplicativo se actualiza solo. Si cambias la **lógica** de una fórmula (por ejemplo, cómo se reparte el excedente), también hay que ajustar `app/plantilla.html`.

## ALFA por defecto

El aplicativo abre cada escenario con los ALFA del Excel (Parámetros, columna I).

- **Escenario 1:** ALFA 3 para todas, el del proceso de la C.D. 682. Solo cambia la prima técnica y la comprobación, no las primas propuestas.
- **Escenario 2:** ALFA 2, un margen de 2 desviaciones estándar que cubre cerca del 97,7% de los casos si el % utilizado sigue una distribución normal. La excepción es la ADG, con 1,65 (cerca del 95%): con 2, lo que queda del 0,600% no alcanza para el gasto real de 2025 de Salud y SSC. Las primas propuestas quedan en la prima técnica o por encima de ella.

En el escenario 2, los ALFA de Salud y SSC no cambian sus primas propuestas.

## Generarlo en tu computadora (opcional)

```
pip install openpyxl
python scripts/construir.py
```

Luego abre `_site/index.html` en el navegador.
