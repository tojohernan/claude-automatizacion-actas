# Modelo: Acta de Asamblea General Ordinaria — Designación art. 60 LGS

## Fuente
Basado en: `docs/ACTA DE ASAMBLEA GENERAL ORDINARIA - Art 60.docx`

## Texto del Modelo (con variables marcadas)

ACTA DE ASAMBLEA GENERAL ORDINARIA Nº {{NUMERO_ACTA}}. En {{CIUDAD}}, a los {{FECHA_DIA}} días del mes de {{FECHA_MES}} de {{FECHA_ANIO}}, siendo las {{HORA_INICIO}} horas, se celebra en primera convocatoria la asamblea general ordinaria de accionistas de "{{NOMBRE_SOCIEDAD}}" (en adelante, la "Sociedad") en la sede social de la compañía sita en {{DOMICILIO_SEDE_SOCIAL}}, la que fuera convocada por reunión de Directorio del día de la fecha. Toma la palabra el Sr. Presidente, {{PRESIDENTE_ASAMBLEA}}, quien manifiesta que se encuentran presentes {{CANTIDAD_ACCIONISTAS}} accionistas, {{DETALLE_ACCIONISTAS_PRESENTES}}, que representan el {{PORCENTAJE_CAPITAL}}% del capital social y derechos de voto de la Sociedad. Por tal motivo, el Sr. Presidente manifiesta que la presente asamblea reviste el carácter de unánime en los términos del artículo 237, último párrafo, de la Ley General de Sociedades. Verificado el cumplimiento del quórum requerido por la ley y los estatutos, el Sr. Presidente declara abierto el acto y somete a consideración de los presentes el primer punto del orden del día, que dice: 1. Designación de dos accionistas para suscribir el acta. Respecto del primer punto del orden del día, los accionistas resuelven por unanimidad que todos los presentes suscriban la presente acta en cuestión. A continuación, se pone a consideración de los accionistas el segundo punto del orden del día, que dice: 2. Fijación del número de directores titulares y suplentes y su designación. Toma la palabra {{ACCIONISTA_QUE_MOCIONA}} y manifiesta que, corresponde designar a las nuevas autoridades que conformarán el Directorio, atento que el mandato de los actuales integrantes se encuentra vencido. Luego de una breve deliberación, los accionistas resuelven por unanimidad de votos fijar en {{CANT_DIR_TITULARES_LETRAS}} director/es titular/es y en {{CANT_DIR_SUPLENTES_LETRAS}} director/es suplente/s el número de integrantes del Directorio. Asimismo, los accionistas resuelven por unanimidad de votos {{TIPO_DESIGNACION}} {{DIRECTORES_DESIGNADOS_CON_CARGO}}. Presentes en la asamblea los directores (i) aceptan el nombramiento de total conformidad firmando al pie de la presente, (ii) constituyen domicilio especial en los términos del artículo 256 de la Ley General de Sociedades en la sede social de la Sociedad, (iii) declaran sus datos personales; {{DATOS_PERSONALES_DIRECTORES}}; y (iv) por último declaran no ser Personas Expuestas Políticamente en cumplimiento a lo dispuesto por la Resolución U.I.F. N° 11/2011 y sus modificatorias y Resolución General IGJ 15/2024, artículo 414. {{PUNTOS_ADICIONALES_ORDEN_DEL_DIA}} Por último los accionistas por unanimidad aprueban facultar en forma especial a {{AUTORIZADOS_IGJ}} de acuerdo a la Resolución General de la I.G.J. 15/2024 y sus modificatorias complementarias posteriores, para que publiquen edictos en el Boletín Oficial, suscriban cuanto instrumento privado sea necesario para la inscripción de las resoluciones tomadas precedentemente ante la I.G.J. No habiendo más asuntos que tratar, se levanta la sesión, siendo las {{HORA_CIERRE}} horas.

---

## Catálogo de Variables

| Variable | Descripción | Valor en modelo original | Tipo |
|----------|-------------|--------------------------|------|
| NUMERO_ACTA | Número correlativo | 17 | número |
| CIUDAD | Ciudad de celebración | la Ciudad Autónoma de Buenos Aires | texto |
| FECHA_DIA | Día en números | 16 | número |
| FECHA_MES | Mes en letras | octubre | texto |
| FECHA_ANIO | Año | 2024 | número |
| HORA_INICIO | Hora de inicio | 21:00 | hora |
| HORA_CIERRE | Hora de cierre | 22:00 | hora |
| NOMBRE_SOCIEDAD | Denominación social | ALTA GAMA PAMPEANA S.A. | texto |
| DOMICILIO_SEDE_SOCIAL | Dirección de la sede social | Avenida Córdoba 2684, piso 8° | texto |
| PRESIDENTE_ASAMBLEA | Quien preside la asamblea | Roberto Abel Canale | texto |
| CANTIDAD_ACCIONISTAS | N° de accionistas presentes | dos | texto |
| DETALLE_ACCIONISTAS_PRESENTES | Descripción de presentes | ambas por su propio derecho | texto |
| PORCENTAJE_CAPITAL | % del capital representado | 100 | número |
| ACCIONISTA_QUE_MOCIONA | Quien mociona la designación | la Sra. Mariel Ivone Calles | texto |
| CANT_DIR_TITULARES_LETRAS | Cantidad titulares en letras | un | texto |
| CANT_DIR_SUPLENTES_LETRAS | Cantidad suplentes en letras | un | texto |
| TIPO_DESIGNACION | "designar" o "reelegir" | reelegir | texto |
| DIRECTORES_DESIGNADOS_CON_CARGO | Lista con cargo | al Sr. Roberto Abel Canale como director titular y presidente, y la Sra. Mariel Ivone Calles, como directora suplente | texto |

### Variables de Datos Personales por Director

Para **cada director** designado (titular y suplente), se necesita el siguiente set completo:

| Variable | Descripción | Ejemplo (Dir. Titular) | Ejemplo (Dir. Suplente) |
|----------|-------------|----------------------|------------------------|
| DIR_X_NOMBRE | Nombre completo | Roberto Abel Canale | Mariel Ivone Calles |
| DIR_X_NACIONALIDAD | Nacionalidad | argentino | argentina |
| DIR_X_DNI | DNI | 7.786.677 | 20.990.504 |
| DIR_X_CUIT | CUIT | 23-07786677-9 | 27-20990504-9 |
| DIR_X_PROFESION | Profesión/ocupación | comerciante | comerciante |
| DIR_X_FECHA_NAC | Fecha de nacimiento | 17 de septiembre de 1947 | 01 de agosto de 1969 |
| DIR_X_ESTADO_CIVIL | Estado civil | casado en primeras nupcias con María Dolores Giménez | divorciada |
| DIR_X_DOMICILIO | Domicilio completo | Belgrano 560 de la localidad y Partido de Tres Lomas, Provincia de Buenos Aires | Belgrano 944, Casbas, Guaminí, Prov. de Buenos Aires |

### Variables adicionales

| Variable | Descripción | Valor en modelo |
|----------|-------------|-----------------|
| PUNTOS_ADICIONALES_ORDEN_DEL_DIA | Puntos extra del orden del día (ej: traslado de sede) | A continuación, se pone a consideración... 3. Consideración del traslado de sede social... |
| AUTORIZADOS_IGJ | Personas autorizadas para trámites | las Dras. Lucia García, Florencia R. Jiménez, y al Dr. Ignacio García |

---

## Notas de Adaptación

- Si la asamblea **no es unánime**, omitir la referencia al art. 237 último párrafo LGS y adaptar la fórmula de quórum.
- Si es **segunda convocatoria**, cambiar "primera convocatoria" y ajustar los requisitos de quórum.
- El **tipo de designación** puede ser "designar" (primera vez) o "reelegir" (continuidad de mandato). Adaptar según lo indique el cliente.
- Si hay **más puntos en el orden del día** (ej: traslado de sede, aprobación de honorarios), insertarlos en `{{PUNTOS_ADICIONALES_ORDEN_DEL_DIA}}` siguiendo la estructura numerada del modelo.
- Los **datos personales** se listan en prosa continua, separando cada director con punto y coma. El formato sigue el orden: nombre, nacionalidad, DNI titular del..., CUIT número..., profesión, fecha de nacimiento, estado civil, domicilio.
- La concordancia de **género** es crítica: "titular del Documento Nacional de Identidad" / "titular del Documento Nacional de Identidad", pero "nacido/nacida", "casado/casada", "domiciliado/domiciliada".
