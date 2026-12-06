---
name: idea-mining
language: es
description: "Usar cuando un problema difícil lleva tiempo estancado y se quieren nuevos enfoques contrastados con lo ya intentado, llevando uno hasta el final: preguntas de investigación, demostraciones, bloqueos de arquitectura o diseño, rondas de innovación ('damos vueltas en círculo', 'llevamos semanas atascados', 'explora enfoques nuevos', 'no repitamos callejones sin salida', /idea-mining). Llena IDEENSPEICHER.md con diez técnicas (incl. proyección de sombra con segundo modelo, inversión de expectativas y ficha de herramienta deseada), filtra con la documentación, ejecuta una idea y documenta fracasos. En problemas matemáticos o físicos de demostración, co-invocar automáticamente deep-idea-search; con varias rutas competidoras, combinar con navigate-proof-routes. NO usar para listas libres sin filtro (brainstorm), elegir entre opciones dadas (decide), diagnosticar un error concreto (think) ni análisis-ideas-decisión (structured-thinking)."
---

<img src="banner.png" width="100%" alt="idea-mining banner">

> **Español** — Versión oficial en español de `idea-mining`.


# Idea-Mining — Extraer ideas, filtrar, ejecutar una

## Enrutamiento automático por dominio (comprobar antes de la Fase A)

- **¿Problema matemático, físico o científico-formal (demostración, teorema, desigualdad, modelo formal)?** → **Co-invocar automáticamente `deep-idea-search`!** Su experimento mental por subcampos (mapa de expectativas, proyección de sombra ciega con segundo modelo, inversión de priors en los campos peor valorados, «ramos» alto+alto, paquetes alto+bajo y diagnóstico dual de bloqueos con ficha del objeto deseado) amplía la Fase A y alimenta el mismo `IDEENSPEICHER.md`.
- **¿Varias rutas de demostración o investigación compitiendo por prioridad?** → **Combinar con `navigate-proof-routes`** para que cada candidato reciba una compuerta mínima de falsación, un rango y una condición de salto antes de invertir gran esfuerzo.

## Descripción general y propósito

Ante problemas complejos, la generación de ideas raras veces falla por falta de ocurrencias, sino por tres razones: las ideas no se **registran**, no se comprueban contra **lo que ya se ha intentado** (volviendo a caer en los mismos callejones sin salida) y ninguna se **persigue de forma consistente hasta el final**. Este flujo de trabajo separa estrictamente las tres fases: primero, extraer de forma divergente (sin evaluación); luego, filtrar (contra la documentación del proyecto); y, finalmente, explorar SUBSTANCIALMENTE UNA idea.

Origen: destilado de una sesión de automatización de investigación productiva sobre problemas matemáticos abiertos; funciona de igual manera para bloqueos de arquitectura, diseño y conceptos.

## Fase A — Llenar el depósito de ideas (divergente, sin evaluación)

Escribir todos los hallazgos en un archivo `IDEENSPEICHER.md` en la carpeta del proyecto (palabras clave + 2–3 frases, anotar fuente/disparador). Recorrer las diez técnicas secuencialmente —se dirigen a diferentes espacios asociativos, por lo que en problemas verdaderamente bloqueados no se debe omitir ninguna (para bloqueos menores o tiempo limitado, basta con un subconjunto justificado, pero al menos una técnica blanda de la 3–5 más investigación, y la técnica 9 o 10 en bloqueos tercos):

1. **Reconocimiento:** ¿Me resulta familiar? ¿He visto esta estructura antes en otro contexto?
2. **Disciplina distante:** ¿Existe un problema o fórmula similar en una disciplina lejana (Física↔Economía, Biología↔Informática, …)? ¿Dónde reside exactamente la conexión?
3. **Alegoría cotidiana:** Contar el problema en una alegoría inspirada en la naturaleza (olas, arena, corriente, crecimiento…). Efectivo: hacer que un **subagente imparcial** invente la alegoría y ver a dónde conduce —la propia visión ya está deformada por el problema.
4. **Incomodidad / Rana→Príncipe:** ¿Qué me molesta del estado actual, qué me parece feo? ¿Qué tendría que cambiar para que de repente me parezca hermoso? El malestar estético a menudo señala una representación mal elegida.
5. **Reencuadre de cuento de hadas:** Contar el problema como un cuento de hadas: ¿Quién es el héroe, quiénes los villanos, qué peligros acechan, qué podría ayudar al héroe? La asignación de roles fuerza una estructura causal que permanece invisible en el formalismo.
6. **Investigación:** Buscar en la web, bases de datos especializadas, servidores de preprints, foros (Reddit/ResearchGate/GitHub) nuevas publicaciones, scripts y enfoques. Cargar fuentes relevantes en una carpeta `_sources/` y leer en busca de innovaciones —mantener una postura crítica con los preprints.
7. **Proyectos hermanos:** Revisar proyectos personales/internos relacionados en busca de ideas de solución retrotransferibles (subproblemas resueltos allí, herramientas construidas allí).
8. **Revisión transversal del inventario:** Revisar todo el inventario de proyectos propios (pipeline) en busca de enfoques que puedan encajar en ESTE problema.
9. **Inversión de expectativas y proyección de sombra con otro modelo (Anti-sesgo):** Estimar de qué subcampos es más probable que surja una solución —y plantear exactamente la misma pregunta **a ciegas** a un segundo modelo (preferiblemente de **otro proveedor**). Trabajar en coincidencias y divergencias (proyección de sombra), y explorar deliberadamente los **campos marginales peor valorados** así como **combinaciones alto+bajo** para romper el sesgo de los datos de entrenamiento. *(Desarrollado por completo para demostraciones en `deep-idea-search`.)*
10. **Ficha de herramienta deseada (especificación inversa):** Distinguir si el bloqueo proviene de una *conexión faltante* (→ reencuadre y campos marginales) o de una *falta de método*. Ante una brecha metodológica, describir con precisión: *¿Qué propiedades y criterios exactos debería cumplir la herramienta/concepto que falta para resolver el bloqueo?* Luego buscar en la literatura y la web algo estructuralmente similar (quizá bajo otro nombre).

## Fase B — Filtro (contra lo ya intentado)

Cotejar el depósito de ideas con la documentación del proyecto: notas de prueba, registros de decisiones, TODO/DONE, depósitos de ideas anteriores. **Se elimina aquello que esté documentado como ya intentado y finalizado** —no lo que simplemente "suene poco probable" (la evaluación por atractivo llega solo en la Fase C). Guardar las ideas supervivientes en `IDEENSPEICHER_FILTERED.md`.

Es requisito previo contar con una documentación de experimentos bien mantenida —si no existe, el primer paso es crearla (de lo contrario, cada ejecución futura producirá duplicación de esfuerzos).

## Fase C — Elegir y ejecutar

1. Explorar brevemente de una a tres ideas del filtrado (un párrafo cada una: ¿cuál sería el primer paso concreto, cuál la señal de éxito?).
2. Elegir **una** —la que tenga la mayor atracción. La atracción es aquí un criterio legítimo: en problemas difíciles, solo una idea que *desees* seguir te llevará adelante.
3. Llevar la elección hasta el final o al menos hacerla avanzar sustancialmente —no saltar a la siguiente idea ante el primer obstáculo (eso sería un comportamiento de Fase A durante la Fase C). Con varias rutas de demostración en competencia, clasificar candidatos con compuertas mínimas mediante `navigate-proof-routes`.

## Fase D — Documentar

- Registrar los hallazgos en la documentación del proyecto (nota de prueba, registro de decisiones, ADR) —**incluidos los fallos**, ya que constituyen el filtro para la siguiente ejecución.
- Devolver las ideas de seguimiento abiertas a `IDEENSPEICHER.md` o TODO.
- Informe breve: extraídas (cantidad) | filtradas (supervivientes) | exploradas | resultado | siguiente paso.

## Fase E — Siembra (transferencia externa opcional)

La Técnica 7 trae ideas DESDE proyectos hermanos —la Fase E invierte la dirección: Si la exploración ha dado un resultado transferible (método, herramienta, patrón de solución), revisar brevemente el inventario de proyectos propios: ¿A quién ayudaría esto?

- **Sembrar de forma selectiva, no dispersar:** Como máximo ~3 proyectos receptores provistos directamente de una entrada TODO concreta (qué adoptar, dónde se encuentra, por qué encaja); anotar otros candidatos solo como una lista priorizada en el proyecto propio.
- Razón del límite: La dispersión amplia crea tareas difusas en muchos proyectos que nadie asume —tres semillas precisas superan a diez difusas.

## Como ejecución periódica

El flujo de trabajo es muy adecuado como automatización recurrente para un proyecto fijo (ronda de innovación). Para ello, combinarlo con la estructura de rotación (skill `rotation-check`): el registro evita que las mismas ideas sean "redescubiertas" múltiples veces —el depósito de ideas y la documentación de experimentos actúan aquí como memoria.

## Ejemplo y aplicación

```text
Problema: Una prueba de convergencia lleva semanas atascada en una estimación.
Enrutamiento: Problema matemático de demostración → co-invocar automáticamente deep-idea-search.

A) Extracción → IDEENSPEICHER.md: p. ej., (2) ¿estructura similar en la teoría
   de colas?; (3) Alegoría de subagente "la arena cae a través de tamices cada vez más finos" →
   idea: estimar paso a paso en lugar de globalmente; (6) Preprint de 2026 con nuevo
   lema, descargado en _sources/; (9) proyección de sombra ciega con segundo proveedor +
   paquete alto+bajo de deep-idea-search; (10) ficha de herramienta deseada → búsqueda bibliográfica.
B) Filtro contra BEWEISNOTIZ.md: "reforzar estimación global" se intentó 2 veces
   y se descartó de forma documentada → eliminado. Supervivientes → IDEENSPEICHER_FILTERED.md.
C) Elección principal: la idea del tamiz (mayor atracción) — llevada a cabo hasta un resultado
   parcial (o evaluada por compuertas mediante navigate-proof-routes si compiten varias rutas).
D) BEWEISNOTIZ.md actualizado (incluidos los fallos), informe breve.
```

## Banderas rojas (Red Flags)

| Pensamiento | Realidad |
| --- | --- |
| "Las técnicas 3–5 son un juego" | Las técnicas blandas aportan las ideas que la investigación no puede proporcionar —abordan diferentes espacios asociativos. |
| "Evalúo mientras recopilo" | La evaluación en la Fase A destruye el rendimiento divergente. Guardar primero, filtrar después. |
| "El filtro tarda demasiado, ya me acuerdo" | La memoria suaviza los intentos fallidos —solo la documentación cuenta. |
| "Basta con el campo mejor valorado" | Los sesgos de entrenamiento suelen reflejar los callejones sin salida convencionales —incluir deliberadamente proyección de sombra y campos poco valorados. |
| "La idea se atasca, tomo la siguiente" | En la Fase C se sigue adelante; volver a la Fase A solo con un motivo documentado. |

## Skills relacionadas (Enrutamiento triangular y vecinas)

- `deep-idea-search` — **co-invocar automáticamente en problemas matemáticos/físicos de demostración** (experimento mental de subcampos, proyección de sombra, inversión de priors, ramos, paquetes alto+bajo, ficha de objeto deseado).
- `navigate-proof-routes` — **combinar cuando compiten varias rutas de demostración/investigación** (línea de agua, compuertas mínimas, clases No-Go, re-ranking completo).
- `brainstorm` — métodos creativos amplios (SCAMPER, Six Hats) sin pipeline de filtro/exploración.
- `think` / `decide` — análisis y decisión de selección, utilizables dentro de la Fase C.
- `rotation-check` — estructura para despliegue periódico.
- `swarm-operations` — subagentes imparciales y otros proveedores para las técnicas 3, 9 y exploración paralela.

## Registro de cambios

### 1.3.0 (2026-12-02)
- Enrutamiento automático añadido: co-invocar `deep-idea-search` en problemas matemáticos/físicos de demostración y combinar con `navigate-proof-routes` cuando compiten varias rutas.
- Fase A ampliada con las técnicas 9 (*Inversión de expectativas y proyección de sombra*) y 10 (*Ficha de herramienta deseada*); banderas rojas y skills relacionadas actualizadas.

### 1.2.1 (2026-11-22)
- Aviso de idioma corregido.

### 1.2.0 (2026-11-06)
- Descripción reescrita con un desencadenante claro y delimitación (regla de docs/CONVENTIONS.md): situación de uso, frases típicas del usuario y el comando slash al principio, y los skills vecinos en una cláusula NO usar.

### 1.1.0 (2026-07-03)
- Fase E "Siembra": transferencia externa opcional de resultados transferibles a
  proyectos hermanos (máx. ~3 receptores directos) —integrada en lugar de un skill
  cross-project-transfer independiente (decisión de deduplicación).

### 1.0.0 (2026-07-03)
- Versión inicial. Abstraído de la automatización Codex "ultra-deep-idea-search-single-project"
  (depósito de ideas → filtro → elección principal → exploración) y generalizado para ser neutro al usuario.
