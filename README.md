# Programa Integral de Minería, Geología, Recursos Minerales, Metalurgia e Ingeniería de Minas

**Versión 0.1.0 · Diseño curricular preliminar**

Recorre exploración, caracterización y evaluación de recursos, planificación, operaciones, procesamiento, metalurgia, infraestructura, agua, mercados y cierre responsable, incluyendo minería de distintos tamaños y minerales.

## Alcance de esta entrega

- 30 bloques de longitud variable.
- 363 clases individuales identificadas y enlazadas.
- 11 rutas por perfil, desde iniciación hasta investigación.
- 12 voces iniciales de glosario y 8 conjuntos de fuentes candidatas.
- Catálogo JSON y CSV, índice Markdown y visor local sin dependencias externas.
- Estándar pedagógico, gobernanza del desarrollo y prompt maestro.
- **No hay clases completas de 5.000 palabras ni certificaciones, software industrial o laboratorios operativos implementados en esta versión.**

No contiene procedimientos de explosivos, acceso no autorizado, operación de maquinaria sin habilitación ni manipulación peligrosa. La energía se profundiza en el programa separado y la formación no acredita competencias reglamentadas.

## Comenzar

1. Clonar el repositorio: `git clone https://github.com/vladimiracunadev-create/integral-mining-and-mineral-resources-program.git`.
2. Abrir `viewer/index.html` en un navegador, sin servidor ni Internet, o consultar [el catálogo](docs/CATALOGO.md).
3. Elegir una [ruta](docs/RUTAS-PROFESIONALES.md) o recorrer los bloques.
4. Consultar el [prompt maestro](PROMPT-MAESTRO.md) para desarrollar clases y ampliar el programa sin dañar lo existente.

## Currículo

| Bloque | Clases |
|---|---:|
| [B01 · Cultura minera, recursos y sociedad](curriculum/B01/README.md) | 10 |
| [B02 · Matemáticas, física y química aplicada](curriculum/B02/README.md) | 13 |
| [B03 · Mineralogía, cristalografía y petrología](curriculum/B03/README.md) | 13 |
| [B04 · Geología estructural, tectónica y yacimientos](curriculum/B04/README.md) | 13 |
| [B05 · Prospección, exploración y campañas geológicas](curriculum/B05/README.md) | 14 |
| [B06 · Geoestadística, estimación y evaluación de recursos](curriculum/B06/README.md) | 13 |
| [B07 · Topografía, geodesia y sistemas de información geográfica](curriculum/B07/README.md) | 12 |
| [B08 · Mecánica de rocas, geotecnia y estabilidad](curriculum/B08/README.md) | 12 |
| [B09 · Diseño y planificación minera](curriculum/B09/README.md) | 13 |
| [B10 · Operaciones a cielo abierto y minería superficial](curriculum/B10/README.md) | 12 |
| [B11 · Minería subterránea y servicios de mina](curriculum/B11/README.md) | 12 |
| [B12 · Maquinaria, equipos y mantenimiento](curriculum/B12/README.md) | 13 |
| [B13 · Conminución, clasificación y preparación de minerales](curriculum/B13/README.md) | 12 |
| [B14 · Concentración y procesamiento mineral](curriculum/B14/README.md) | 12 |
| [B15 · Hidrometalurgia, electrometalurgia y cobre](curriculum/B15/README.md) | 12 |
| [B16 · Pirometalurgia, fundición y refinería](curriculum/B16/README.md) | 11 |
| [B17 · Litio, salares y minerales críticos](curriculum/B17/README.md) | 12 |
| [B18 · Minería no metálica, áridos y materiales industriales](curriculum/B18/README.md) | 11 |
| [B19 · Agua, hidrogeología y relaves](curriculum/B19/README.md) | 13 |
| [B20 · Gestión ambiental, biodiversidad y cierre minero](curriculum/B20/README.md) | 13 |
| [B21 · Energía, electrificación y descarbonización minera](curriculum/B21/README.md) | 11 |
| [B22 · Seguridad minera, higiene industrial y salud ocupacional](curriculum/B22/README.md) | 12 |
| [B23 · Logística, suministros y comercialización minera](curriculum/B23/README.md) | 12 |
| [B24 · Economía minera, finanzas y proyectos](curriculum/B24/README.md) | 13 |
| [B25 · Derecho minero, instituciones y gobernanza chilena](curriculum/B25/README.md) | 12 |
| [B26 · SIG, teledetección y gemelos geológicos](curriculum/B26/README.md) | 10 |
| [B27 · Programación, datos y computación minera](curriculum/B27/README.md) | 12 |
| [B28 · IA, automatización, robótica y minería digital](curriculum/B28/README.md) | 13 |
| [B29 · Economía circular, minería urbana e innovación](curriculum/B29/README.md) | 10 |
| [B30 · Investigación y proyectos integradores mineros](curriculum/B30/README.md) | 12 |

## Documentación y mantenimiento

- [Estándar pedagógico](docs/ESTANDAR-PEDAGOGICO.md)
- [Glosario inicial](docs/GLOSARIO.md)
- [Fuentes preliminares](docs/REFERENCIAS-PRELIMINARES.md)
- [Gobernanza de datos y numeración](docs/GOBERNANZA-CURRICULAR.md)
- [Hoja de ruta](docs/HOJA-DE-RUTA.md)
- [Alcance y licencias](docs/LICENCIAS.md): código MIT, contenidos y datos CC BY-SA 4.0
- [Reglas de agentes](AGENTS.md)

Estado de la validación: ![Validación curricular](https://github.com/vladimiracunadev-create/integral-mining-and-mineral-resources-program/actions/workflows/validate.yml/badge.svg)

Verificar integridad: `python3 scripts/validate.py`. Regenerar únicamente índices derivados: `python3 scripts/refresh_indexes.py`. No se requieren paquetes externos. Con pnpm o uv solo cuando se incorporen componentes que realmente los necesiten.

## Licencia

Código bajo [MIT](LICENSE-CODE.txt); contenidos educativos y datos bajo [CC BY-SA 4.0](LICENSE-CONTENT.txt). Detalles en [docs/LICENCIAS.md](docs/LICENCIAS.md).
