# Dinámica de Tandas CliniQ (EUNACOM / MINSAL)

Cuando el usuario pida ejecutar una **nueva tanda** (por ejemplo, "siguiente tanda con 8 agentes"), seguir este pipeline de 8 pasos/agentes en paralelo/secuencia según corresponda, consultando primero `ESTADO_PROYECTO.md` para conocer el conteo actual por especialidad.

## Pipeline de 8 Agentes / Pasos

| # | Agente / Paso | Modelo (`invoke_subagent`) | Pensamiento | Función |
|---|---|---|---|---|
| 01 | `planificador-temario-eunacom` | `flash` (Gemini 4 Carbon) | Medium | Revisa `curatedMinsalBank` en `index.html`, evita subtemas saturados y define 20 subtemas nuevos por especialidad. |
| 02 | `redactor-eunacom` (×5–7 paralelo) | `flash` (Gemini 4 Carbon) | Low | Redacta las viñetas clínicas 100% originales con enfoque de médico general (APS / Urgencia / Sala). |
| 03 | `auditor-nivel-atencion` | `flash` (Gemini 4 Carbon) | Medium | Filtra hiper-especialización (exige sospecha, manejo inicial o derivación oportuna). |
| 04 | `auditor-clinico-minsal` | `pro` (Gemini 4 Neon) | Medium | Valida conductas, dosis y criterios contra guías vigentes MINSAL / GES / PNI (2024–2026). |
| 05 | `auditor-psicometrico` | `pro` (Gemini 4 Neon) | Low | Mejora distractores, elimina absolutos (siempre/nunca) y califica 1,0–7,0 (umbral `>= 5,5`). |
| 06 | `equilibrador-alternativas` (paralelo) | `flash_lite` (Gemini 4 Hydrogen) | Low | Iguala el largo de las 5 opciones (`<= 25%` correcta más larga) y quita paréntesis explicativos. |
| 07 | `generador-feedbacks` (post-aprobación) | `flash_lite` (Gemini 4 Hydrogen) | Low | Redacta justificación + descarte breve de distractores + Perla EUNACOM (`pearl`). |
| 08 | QA Técnico Automático (Python + Node `vm`) | Script determinista (sin LLM) | — | Anti-duplicados (`id` y enunciado) respecto a `index.html`, rebalanceo 20% A–E, verificación de ejecución en Node `vm` y actualización de `ESTADO_PROYECTO.md`. |
