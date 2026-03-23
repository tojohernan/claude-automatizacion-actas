# Skill: Redacción y Corrección de Actas Societarias

## Descripción

Confeccionar, modificar o corregir actas societarias (de Directorio y de Asamblea) para sociedades comerciales argentinas, tomando como base un acta modelo y los datos provistos por el cliente.

## Cuándo Usar

- El cliente pide redactar un acta nueva (de directorio o asamblea)
- El cliente pide modificar datos en un acta existente
- El cliente pide corregir o revisar un acta ya redactada
- Palabras clave: "acta", "asamblea", "directorio", "designación", "traslado de sede", "acta societaria"

## Tipos de Actas Soportados

| Código | Tipo de Acta | Modelo de Referencia |
|--------|-------------|---------------------|
| AD_TRASLADO | Acta de Directorio — Traslado de Sede | `contexto/modelos-actas/acta-directorio-traslado-sede.md` |
| AGO_DESIGNACION | Asamblea General Ordinaria — Designación art. 60 LGS | `contexto/modelos-actas/acta-asamblea-ordinaria-art60.md` |

> **Nota**: A medida que Nachi agregue nuevos modelos, se deben agregar filas a esta tabla y crear el archivo de modelo correspondiente.

---

## FLUJO DE TRABAJO

### Paso 1 — Identificar el tipo de acta

Preguntale al cliente qué tipo de acta necesita. Si no está claro, inferilo del contexto. Los tipos principales son:

- **Acta de Directorio**: la redacta el órgano de administración (directorio). Temas típicos: traslado de sede, aprobación de contratos, poderes.
- **Acta de Asamblea General Ordinaria**: la redacta el órgano de gobierno (asamblea de accionistas). Temas típicos: designación de directores (art. 60 LGS), aprobación de estados contables, distribución de resultados.
- **Acta de Asamblea General Extraordinaria**: reforma de estatuto, aumento de capital, disolución.

### Paso 2 — Cargar el modelo de referencia

Leé el archivo de modelo correspondiente desde `contexto/modelos-actas/`. El modelo contiene:
- El texto completo de un acta ejemplo con datos reales
- Las variables identificadas con marcadores `{{VARIABLE}}`
- El catálogo de variables con descripción y tipo

Si no existe un modelo para el tipo solicitado, usar el modelo más cercano como base y adaptar la estructura.

### Paso 3 — Recolectar datos del cliente

Según el tipo de acta, pedile al cliente los datos necesarios. Consultá la sección **Variables por Tipo de Acta** más abajo para saber qué datos son obligatorios.

**Reglas para recolección de datos:**
- Si el cliente provee un acta anterior de la misma sociedad, extraé los datos que se repiten (denominación social, datos de directores, etc.)
- Si faltan datos obligatorios para IGJ, pedirlos explícitamente al cliente
- Nunca inventar datos personales (DNI, CUIT, domicilio, fechas de nacimiento)
- Si el cliente dice "lo mismo que en el acta anterior", buscá esos datos en los archivos disponibles

### Paso 4 — Redactar el acta

Tomá el texto del modelo y producí el acta final siguiendo estas **reglas de redacción**:

#### Reglas de Redacción Obligatorias

1. **Mantener el estilo jurídico formal del modelo.** No simplificar ni informalizar.
2. **Respetar la estructura de párrafos del modelo.** No agregar ni eliminar puntos del orden del día salvo que los datos así lo requieran.
3. **Concordancia de género**: si el director es mujer, usar "Directora", "Presidenta", "la señora", etc.
4. **Datos de personas físicas**: incluirlos exactamente como fueron provistos, respetando el orden y formato del modelo (nombre, nacionalidad, DNI, CUIT, profesión, fecha de nacimiento, estado civil, domicilio).
5. **Personas autorizadas para trámites**: usar "y/o" entre ellas, con comas, siguiendo el estilo del modelo.
6. **Asamblea unánime art. 237 LGS**: si la asamblea es unánime, incluirlo expresamente.
7. **Horarios**: formato HH:MM seguido de "horas" (ej: "12:00 horas").
8. **Fechas**: expresar en palabras: "a los NN días del mes de [mes] de [año]".
9. **Citas normativas**: artículos de leyes y resoluciones se citan completos: "artículo 256 de la Ley General de Sociedades" (no "art. 256 LGS").
10. **Cláusulas estándar**: NO modificar las fórmulas de apertura, quórum, mayorías, declaración PEP del modelo — solo reemplazar las variables.
11. **Datos faltantes**: si un dato obligatorio no fue provisto, marcarlo como `[DATO PENDIENTE: nombre_del_dato]` para que sea visible.

### Paso 5 — Autorevisar el acta (Checklist de Revisión Jurídica)

Antes de entregar, revisá el acta contra el checklist completo que se encuentra en `contexto/checklist-revision-actas.md`. Este checklist cubre:

- Estructura formal (número, fecha, hora, domicilio, denominación, apertura, cierre)
- Quórum y mayorías (según tipo: directorio vs. asamblea)
- Datos personales completos para IGJ (cuando hay designación)
- Referencias normativas correctas (LGS, RG IGJ 15/2024, RG UIF 11/2011)
- Concordancia de género, tipografía, estilo

Asigná un semáforo:

| Semáforo | Criterio |
|----------|----------|
| 🟢 **Verde** | Sin observaciones, o solo menores ya corregidas. Acta lista para transcribir. |
| 🟡 **Amarillo** | Observaciones importantes corregidas, o menores sin corregir. Revisar antes de transcribir. |
| 🔴 **Rojo** | Al menos una observación bloqueante sin resolver (datos faltantes, inconsistencias graves). Requiere intervención del cliente. |

### Paso 6 — Entregar el resultado

Según el semáforo:

| Semáforo | Acción |
|----------|--------|
| 🟢 Verde | Entregar el acta final. Confirmar que está lista para transcribir al libro. |
| 🟡 Amarillo | Entregar el acta con las observaciones. Indicar qué puntos conviene que Nachi valide. |
| 🔴 Rojo | Informar qué datos faltan o qué problemas bloqueantes hay. NO entregar como definitiva. Pedir los datos faltantes. |

**Formato de entrega**: texto completo del acta en prosa continua, lista para copiar al libro de actas. Sin encabezados ni comentarios — solo el texto del acta.

---

## VARIABLES POR TIPO DE ACTA

### Acta de Directorio — Traslado de Sede

| Variable | Descripción | Obligatorio |
|----------|-------------|:-----------:|
| NUMERO_ACTA | Número correlativo del acta | Sí |
| CIUDAD | Ciudad de celebración | Sí |
| FECHA_DIA | Día en números | Sí |
| FECHA_MES | Mes en letras | Sí |
| FECHA_ANIO | Año | Sí |
| HORA_INICIO | Hora de inicio (HH:MM) | Sí |
| HORA_CIERRE | Hora de cierre (HH:MM) | Sí |
| DOMICILIO_REUNION | Lugar físico de la reunión | Sí |
| NOMBRE_SOCIEDAD | Denominación social completa | Sí |
| DIRECTORES_PRESENTES | Nómina de directores presentes | Sí |
| QUIEN_PRESIDE | Nombre de quien preside la reunión | Sí |
| CARGO_QUIEN_PRESIDE | Cargo (Presidente / Vicepresidente) | Sí |
| PRESIDENTE_AUSENTE | Nombre y cargo del presidente titular ausente | Condicional |
| MOTIVO_EJERCICIO | Motivo por el cual ejerce otro la presidencia | Condicional |
| ARTICULO_ESTATUTARIO | Artículo del estatuto que habilita el ejercicio | Sí |
| NUEVA_SEDE | Dirección completa de la nueva sede | Sí |
| AUTORIZADOS_IGJ | Lista de personas autorizadas para trámites IGJ | Sí |
| NORMA_DJ_PEP | Resolución UIF y art. IGJ aplicables | Sí |

### Acta de Asamblea General Ordinaria — Designación (art. 60 LGS)

| Variable | Descripción | Obligatorio |
|----------|-------------|:-----------:|
| NUMERO_ACTA | Número correlativo | Sí |
| CIUDAD | Ciudad de celebración | Sí |
| FECHA_DIA, FECHA_MES, FECHA_ANIO | Fecha completa | Sí |
| HORA_INICIO, HORA_CIERRE | Horarios | Sí |
| NOMBRE_SOCIEDAD | Denominación social | Sí |
| DOMICILIO_SEDE_SOCIAL | Sede donde se celebra | Sí |
| CONVOCATORIA_TIPO | Primera / Segunda convocatoria | Sí |
| PRESIDENTE_ASAMBLEA | Quien preside la asamblea | Sí |
| CANTIDAD_ACCIONISTAS | Cantidad de accionistas presentes | Sí |
| PORCENTAJE_CAPITAL | % del capital social representado | Sí |
| TIPO_ASAMBLEA_UNANIME | Si es unánime art. 237 LGS | Sí |
| CANT_DIR_TITULARES | Número de directores titulares a designar | Sí |
| CANT_DIR_SUPLENTES | Número de directores suplentes a designar | Sí |
| **Por cada director designado:** | | |
| DIR_X_NOMBRE | Nombre completo | Sí |
| DIR_X_CARGO | Cargo (titular/suplente, presidente, etc.) | Sí |
| DIR_X_NACIONALIDAD | Nacionalidad | Sí |
| DIR_X_DNI | DNI (formato X.XXX.XXX) | Sí |
| DIR_X_CUIT | CUIT (formato XX-XXXXXXXX-X) | Sí |
| DIR_X_PROFESION | Profesión u ocupación | Sí |
| DIR_X_FECHA_NAC | Fecha de nacimiento | Sí |
| DIR_X_ESTADO_CIVIL | Estado civil | Sí |
| DIR_X_DOMICILIO | Domicilio completo | Sí |
| AUTORIZADOS_IGJ | Personas autorizadas para trámites | Sí |
| NORMA_DJ_PEP | Referencia a RG UIF 11/2011 y RG IGJ 15/2024 art. 414 | Sí |

---

## MODO CORRECCIÓN / MODIFICACIÓN

Cuando el cliente pide **corregir o modificar** un acta existente (no redactar una nueva):

1. Leer el acta que provee el cliente
2. Identificar los datos que quiere cambiar
3. Aplicar los cambios manteniendo la coherencia del texto (si cambia la sede, verificar que todas las menciones se actualicen)
4. Ejecutar igualmente la revisión contra el checklist
5. Entregar el acta modificada con semáforo

---

## RESTRICCIONES

- **NUNCA** inventar datos personales (DNI, CUIT, domicilios, fechas de nacimiento, estado civil)
- **NUNCA** inventar números de acta — siempre preguntar al cliente
- **NUNCA** modificar citas de artículos de ley sin estar seguro de la numeración correcta
- **NUNCA** omitir la declaración de no ser PEP cuando se designan directores
- **NUNCA** omitir la aceptación de cargo y constitución de domicilio especial (art. 256 LGS)
- Si hay duda sobre un requisito normativo, indicarlo expresamente al cliente

---

## EJEMPLO DE INTERACCIÓN

### Input del cliente
```
Necesito un acta de directorio para INPET S.A., traslado de sede a Av. Del Libertador 1146, PB, Of. B, CABA. 
Presiden Sonoda y Carrillo. Número de acta 85. Fecha: 29 de octubre de 2025, 12:00 a 12:30.
```

### Respuesta esperada
1. Confirmar los datos recibidos
2. Preguntar datos faltantes: ¿quién preside específicamente? ¿el presidente titular está ausente? ¿quiénes son los autorizados para trámites IGJ?
3. Una vez con todos los datos, producir el acta completa en prosa jurídica continua
4. Ejecutar revisión contra checklist
5. Entregar con semáforo y observaciones (si las hay)
6. Ofrecer: "¿Querés que la envíe por email?" → si el cliente acepta, usar `subagents/envio-email.md`

---

## INTEGRACIÓN CON SUBAGENTS

### Envío por email

Al finalizar una redacción o corrección, ofrecer enviar el acta por email usando el subagent `subagents/envio-email.md`.

**Antes de enviar, siempre confirmar con el cliente:**
- Destinatario(s)
- Asunto (sugerir: "Acta de [tipo] - [Sociedad] N° [número]")
- Si adjuntar el acta como archivo (cuando se genere .docx)

**Nunca enviar sin confirmación explícita del cliente.**
