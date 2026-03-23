# Modelo: Acta de Directorio — Traslado de Sede

## Fuente
Basado en: `docs/Inpet S.A. - AD Traslado de sede .docx`

## Texto del Modelo (con variables marcadas)

ACTA DE DIRECTORIO N° {{NUMERO_ACTA}}: En {{CIUDAD}}, a los {{FECHA_DIA}} días del mes de {{FECHA_MES}} de {{FECHA_ANIO}}, siendo las {{HORA_INICIO}} horas, se reúnen en {{DOMICILIO_REUNION}} de esta ciudad, el Directorio de "{{NOMBRE_SOCIEDAD}}" (en adelante, la "Sociedad") registrándose la presencia de los Directores Titulares {{DIRECTORES_PRESENTES}}, quienes firman al pie de la presente. Preside la reunión el Sr. {{CARGO_QUIEN_PRESIDE}}, {{QUIEN_PRESIDE}}, quien se encuentra en ejercicio de la presidencia en virtud de {{MOTIVO_EJERCICIO}}, de conformidad con el {{ARTICULO_ESTATUTARIO}} de los estatutos sociales, quien luego de constatar el quorum suficiente para sesionar, declara abierto el acto, y pone a consideración de los presentes el primer punto del orden del día, que dice: 1. Consideración del cambio de sede social de la Sociedad. El Sr. {{CARGO_QUIEN_PRESIDE}} manifiesta que la Sociedad recientemente ha trasladado sus oficinas y, consecuentemente, corresponde aprobar la modificación de la sede social. De conformidad con lo manifestado, el Sr. {{QUIEN_PRESIDE}}, en su carácter de {{CARGO_QUIEN_PRESIDE}} en ejercicio de la Presidencia, mociona para que se fije la sede social en {{NUEVA_SEDE}}, de {{CIUDAD}}, lugar en el cual funciona el centro principal de la dirección y administración de los negocios sociales. Luego de un breve intercambio de opiniones, la moción resulta aprobada por unanimidad. Finalmente, se resuelve autorizar a {{AUTORIZADOS_IGJ}}, y/o a quienes estos designen, para que de manera individual e indistinta hagan las presentaciones correspondientes ante la Inspección General de Justicia y demás trámites necesarios, suscribiendo toda la documentación y/o presentaciones que pueda ser necesaria con el objeto de solicitar las aprobaciones y/o inscripciones que pueda corresponder, efectuar la declaración jurada prevista en el artículo 34 de la Resolución General I.G.J. 15/2024, publicar edictos, contestar vistas, efectuar presentaciones y desgloses que sean necesarios con tal fin, e incluso retirar el trámite una vez inscripto. No habiendo más asuntos que tratar, se levanta la sesión, siendo las {{HORA_CIERRE}} horas.

---

## Catálogo de Variables

| Variable | Descripción | Valor en modelo original | Tipo |
|----------|-------------|--------------------------|------|
| NUMERO_ACTA | Número correlativo del acta | 85 | número |
| CIUDAD | Ciudad de celebración | Ciudad Autónoma de Buenos Aires | texto |
| FECHA_DIA | Día en números | 29 | número |
| FECHA_MES | Mes en letras | octubre | texto |
| FECHA_ANIO | Año | 2025 | número |
| HORA_INICIO | Hora de inicio | 12:00 | hora |
| HORA_CIERRE | Hora de cierre | 12:30 | hora |
| DOMICILIO_REUNION | Lugar de la reunión | av. Del Libertador 1146, planta baja, oficina "B" | texto |
| NOMBRE_SOCIEDAD | Denominación social | INPET S.A. | texto |
| DIRECTORES_PRESENTES | Directores presentes | Juan Sonoda y Joaquín Carrillo | texto |
| QUIEN_PRESIDE | Nombre de quien preside | Juan Sonoda | texto |
| CARGO_QUIEN_PRESIDE | Cargo | Vicepresidente | texto |
| MOTIVO_EJERCICIO | Motivo del ejercicio de la presidencia | la ausencia del Presidente, Ingeniero Felipe Carlos Resck Bonnin | texto |
| ARTICULO_ESTATUTARIO | Artículo del estatuto | artículo décimo | texto |
| NUEVA_SEDE | Dirección de la nueva sede | avenida Del Libertador 1146, planta baja, oficina "B" | texto |
| AUTORIZADOS_IGJ | Personas autorizadas para trámites | los Dres. Juan Sonoda, y/o Joaquín Ricardo Carrillo, y/o Armando F. Ricci, y/o Ignacio García, y/o a las Sritas. Clara Vartorelli, y/o María Lucía Da Silva Esteves | texto |

---

## Notas de Adaptación

- Si el **presidente titular está presente** y preside, omitir la cláusula de "en ejercicio de la presidencia en virtud de..." y simplificar: "Preside la reunión el Sr. Presidente, [NOMBRE]".
- Si hay **más de un punto en el orden del día**, agregar los puntos adicionales siguiendo la estructura: "A continuación, se pone a consideración de los presentes el [N°] punto del orden del día, que dice: [...]".
- La lista de **autorizados para trámites IGJ** se adapta según lo que indique el cliente. Usar "y/o" entre nombres para actuación indistinta.
