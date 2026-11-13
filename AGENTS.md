# AGENTS.md

Última modificación: 2026-11-13

Repo personal de **investigación** para un viaje a España en 2027 (opciones: abril–mayo o septiembre–octubre). No hay reservas ni fechas decididas: se relevan variables y posibilidades. Documento cómo se trabaja este repo, no qué hacer en el viaje.

## Convenciones de docs

- `itinerario.md` es la **única fuente de la secuencia día a día** (Día 1 a Día 25), común a todas las opciones de fecha. Cualquier cambio de orden de actividades se refleja acá primero.
- `opciones.md` guarda las fechas de cada Día en cada ventana, la comparación y las variables abiertas. Una opción nueva (otra ventana) se agrega ahí, no como copia del itinerario.
- `cotizaciones.md` guarda los precios relevados, siempre con fecha de consulta. `presupuesto.md` los convierte en una estimación por opción.
- `destinos/*.md` describen **qué hacer en cada parada**, no cuándo se visita. No duplican la numeración de `itinerario.md`.
- Sin subcarpetas `v1/`, `old/`, `drafts/`, `_borrador/`. Lo que no sirve se borra.
- Los archivos son la verdad vigente: se editan en el lugar, sin registro de cambios, sin "post-auditoría" ni historial. A lo sumo, una línea arriba con "Última modificación: YYYY-MM-DD".

## Reglas de contenido

- `equipamiento.md` se cierra 30 días antes de la salida, una vez elegida la ventana. Después del cierre, lo que falte se compra en Santiago, no se reabre el doc.
- `presupuesto.md` es una estimación por opción. Cuando una cotización nueva cambia un número, se reemplaza el valor y se actualizan los totales; no se mantiene doble columna con valores viejos.
- `cotizaciones.md` tiene fecha de consulta y las columnas de cada opción. Un precio vencido se reemplaza por el nuevo, no se acumula.
- `logistica.md` documenta **cómo** se hace (vuelos, equipaje, Compostela). El **cuándo** de cada Día está en `itinerario.md` y `opciones.md`.
- Información que se vuelve obsoleta (un restaurante cerrado, un horario cambiado) se borra, no se marca como "deprecated".

## Trabajo con Claude

- **Mavis (yo):** estructura del repo, extracción de info a los archivos definitivos, mantenimiento de docs.
- **Claude:** tareas puntuales que requieren navegación en vivo: comparar precios de vuelos, trenes y alojamientos, verificar horarios de la Misa del Peregrino, redactar mails a alojamientos en español (consultas de precio y disponibilidad), chequear disponibilidad de la credencial. Vuelca lo relevado en `cotizaciones.md` cuando se le pide.

## Antes de pedirle algo a la IA

Decir "revisá X" significa **leer el archivo X** y trabajar sobre su contenido actual. No empezar por `git log`/`git diff` del archivo.
