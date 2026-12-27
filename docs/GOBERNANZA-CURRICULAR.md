# Gobernanza curricular y evolución

- Fuente canónica: `data/catalog.json`. Los índices CSV y JavaScript del visor se regeneran a partir de ella. El contenido de las clases permanece en Markdown.
- Cada bloque tiene ID propio (B01, B02...). Cada bloque mantiene su propia numeración de clases C01, C02...; la cantidad depende de su contenido, no de una fórmula uniforme.
- El ID visible es Bxx-Cyy; `stable_key` identifica la unidad de forma persistente si la posición cambia. No reutilizar claves de clases retiradas. No renumerar bloques o clases existentes sin un plan explícito de migración.
- Agregar contenido en el bloque adecuado y actualizar catálogo, rutas, glosarios, índices, enlaces anterior/siguiente y documentación afectada. No crear bloques por conveniencia técnica si el tema pertenece naturalmente a uno existente.
- En un reordenamiento autorizado, conservar claves persistentes y registrar mapa de ID/ruta anterior y nuevo, fechas, enlaces afectados, pruebas y auditoría. No perder contenido validado. No mantener conteo global único.
- No cambiar automáticamente texto ya desarrollado para actualizar metadatos. Preferir modificaciones puntuales y verificar diferencias.
- Antes de cada lote de trabajo hacer inventario, análisis de brechas, plan, criterios de aceptación y checkpoint. Después del lote actualizar changelog, estados, evidencias y métricas reales.
- Ejecutar `python3 scripts/refresh_indexes.py` y `python3 scripts/validate.py`. El regenerador solo modifica índices derivados; las páginas Markdown se editan explícitamente.
- Las fuentes marcadas candidatas necesitan verificación antes de respaldar afirmaciones. Registrar fecha de vigencia y trazabilidad en referencias de cada clase.
