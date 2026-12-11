# Smart Water UAB

**Gestión inteligente del agua en el campus de la UAB**

Gestión de Proyectos · Curso 2026–2027

Shengxuan Ling · Miquel Pau Yon · Albert Navarro · Arnau París

## 1. Reto y propuesta

La UAB publicó un consumo agregado de **130.700 m³ de agua en 2025** [1]. La universidad ya trabaja en la reducción del consumo y la modernización de infraestructuras [2]. El dato anual da escala al problema. Para identificar consumos anómalos y priorizar una inspección hacen falta mediciones por punto y franja horaria.

El proyecto propone un piloto en **un punto de consumo de un edificio del campus de Bellaterra**. La ubicación se decidirá con el personal de mantenimiento según el acceso, la seguridad y la disponibilidad de datos. El sistema registraría el caudal, identificaría consumos persistentes fuera del horario previsto y mostraría la serie y los avisos en un panel. Mantenimiento verificaría los avisos antes de actuar. La comunidad universitaria podría consultar indicadores agregados y conocer cómo comunicar una incidencia.

**Alcance.** Un punto de medida, un tipo de sensor, una regla de alerta, un panel y un protocolo de revisión. Un despliegue en varios edificios, el cierre automático de válvulas y la conexión a la red institucional quedan fuera del piloto.

**Criterio de aceptación de la demostración.** El escenario normal termina sin avisos. El escenario con fuga simulada señala el tercer intervalo nocturno consecutivo por encima del umbral. El panel identifica el origen de los datos y permite consultar todas las lecturas. El piloto físico requeriría permisos y calibración.

## 2. Diseño y plan de gestión

### Acta de constitución

- **Finalidad:** reducir el tiempo entre la aparición de un consumo anómalo y su revisión por mantenimiento.
- **Entregables:** memoria, plan y tablero, demostrador, protocolo de alertas y presentación oral.
- **Equipo:** Shengxuan Ling, Miquel Pau Yon, Albert Navarro y Arnau París. Los roles del plan son coordinación, datos y documentación, sensores y prototipo, y desarrollo web. La asignación nominal debe confirmarla el equipo.
- **Decisión de inicio del piloto:** el responsable del edificio autoriza el punto y mantenimiento confirma que la medición se puede instalar sin comprometer el servicio.
- **Límite:** 150 € para componentes del prototipo físico. El tiempo de trabajo y la operación del piloto se estiman por separado.

### WBS, calendario y dependencias

| Paquete | Actividades | Entregable y hito |
|---|---|---|
| Datos y diagnóstico | A–C | Inventario de puntos, serie de consumo y umbrales propuestos |
| Medición y detección | D–H | Montaje autorizado y prueba de una incidencia |
| Panel y publicación | I–M | Visualización, integración y prueba de aceptación |
| Documentación y comunicación | N–Q | Memoria, campaña, presentación e informe analítico |

El CSV del repositorio conserva fechas y dependencias por actividad. La línea base histórica estima **11,67 semanas** y la ruta **A → B → C → G → H → L → M → P** [3]. Se utiliza como referencia de planificación. Para cerrar la discrepancia con el tablero actual, Q se trata como cierre analítico posterior a P. Cualquier contenido de Q exigido en la memoria debe entrar en N antes de P. Las fechas del tablero son previsiones internas.

| Paquete · Gantt resumido | 6–20 oct. | 21 oct.–6 nov. | 7–22 nov. | 23 nov.–10 dic. | 11–28 dic. |
|---|:---:|:---:|:---:|:---:|:---:|
| Datos A–C | ● | ● | ● | | |
| Medición D–H | ● | ● | ● | ● | |
| Panel I–M | ● | ● | ● | ● | ● |
| Documentación N–Q | | | ● | ● | ● |

El Gantt agrupa las fechas del CSV por ventanas. El PERT usa para cada actividad tres estimaciones de duración: optimista, más probable y pesimista. La duración esperada es (optimista + 4 × más probable + pesimista) / 6. La actividad B, obtención de datos, concentra la mayor incertidumbre de la línea base. El detalle de las estimaciones y holguras se conserva en [3].

### RACI propuesto

| Entregable | R · ejecuta | A · aprueba | C · consulta | I · informado |
|---|---|---|---|---|
| Diagnóstico y línea base | Datos | Coordinación | Sostenibilidad y mantenimiento | Equipo |
| Medición y alertas | Sensores | Responsable del edificio para el piloto | Mantenimiento | Coordinación |
| Panel y datos públicos | Web | Coordinación para la demo, propietario de datos para publicación institucional | Datos y sostenibilidad | Comunidad |
| Memoria, campaña y defensa | Coordinación y documentación | Coordinación | Equipo y actores consultados | Docencia |

### Implementación

1. Seleccionar el punto y acordar acceso, permisos y formatos de datos.
2. Recoger una línea base de cuatro semanas y registrar horarios, cierres y riego previsto. Ajustar el periodo si la muestra carece de semanas representativas.
3. Calibrar el medidor con un volumen conocido y probar pérdida de datos, consumo habitual y flujo continuo.
4. Operar cuatro semanas en modo supervisado. Mantenimiento clasifica cada alerta y registra el motivo.
5. Comparar resultados con la línea base y decidir si ampliar, recalibrar o retirar el piloto.

## 3. Coste, financiación, riesgos e impacto

### Coste orientativo

Las cifras son hipótesis presupuestarias para un punto. Deben contrastarse con el inventario UAB y las cotizaciones antes de comprar.

| Concepto | Estimación |
|---|---:|
| Caudalímetro para banco de pruebas | 28 € |
| Microcontrolador | 18 € |
| Alimentación | 15 € |
| Caja y protección | 20 € |
| Racores, tubo y cableado | 24 € |
| Provisión para imprevistos | 25 € |
| **Total estimado de componentes** | **130 €** |
| Tiempo técnico imputado, 4 h × 30 €/h | 120 € |
| **Coste inicial orientativo con tiempo técnico** | **250 €** |

La simulación utiliza un navegador y no requiere compra. Para el piloto físico, se propone reutilizar material de laboratorio antes de solicitar apoyo en especie a la UAB. La financiación queda por acordar. La operación se estima en una hora mensual de revisión a 30 €/h, pendiente de validación. El beneficio monetario se calcularía con el volumen evitado verificado y la tarifa marginal aplicable al punto.

### Matriz de riesgos

Probabilidad e impacto de 1 a 3. Prioridad = probabilidad × impacto. Se revisan al cerrar cada hito.

| Riesgo | P × I | Respuesta y responsable |
|---|---:|---|
| Acceso o serie de datos insuficiente | 3 × 3 = 9 | Coordinación solicita acceso y define el mínimo necesario. La demo conserva datos simulados identificados. |
| Lecturas inexactas o interrumpidas | 2 × 3 = 6 | Sensores calibra con volumen conocido y marca intervalos faltantes. |
| Falsas alarmas por limpieza o riego | 3 × 2 = 6 | Datos contrasta horarios y mantenimiento valida las causas. |
| Retraso de montaje o compra | 2 × 2 = 4 | Sensores revisa existencias y prueba primero en banco. |
| Nadie recibe o resuelve un aviso | 2 × 3 = 6 | Coordinación acuerda propietario, suplente y canal antes de iniciar el piloto. |
| Publicación de información operativa sensible | 2 × 3 = 6 | Web deja lecturas detalladas para uso interno y comparte agregados autorizados. |

### Teoría del cambio

Recursos, acceso y sensores permiten medir y contextualizar consumos. Las mediciones producen un panel y alertas verificables. Si mantenimiento recibe avisos útiles y puede intervenir, se acorta el tiempo de detección y podría reducirse el volumen perdido. La visualización agregada puede mejorar la comprensión del problema entre estudiantes y personal. El ahorro solo se atribuye al proyecto tras contrastarlo con horarios, ocupación, riego y cambios externos.

- **Efecto directo:** lecturas disponibles y revisión documentada de alarmas.
- **Efecto indirecto esperado:** menos tiempo de fuga y mejor priorización de reparaciones.
- **Efecto inducido posible:** más avisos de la comunidad o ampliación a otros edificios si el piloto resulta útil.

| Indicador | Base y medición | Meta de evaluación |
|---|---|---|
| Disponibilidad de lecturas | Intervalos recibidos / intervalos previstos, por semana | ≥95 % en el piloto, objetivo provisional |
| Caudal fuera de horario | L/h por franja. Comparar semanas equivalentes antes y después | Reducir el caudal anómalo si se confirma y repara una fuga |
| Valor de los avisos | Avisos confirmados / avisos revisados. Registro de mantenimiento | Medir falsos positivos antes de escalar |
| Tiempo de respuesta | Desde el aviso hasta la primera revisión. Registro de incidencias | Acordar objetivo con mantenimiento |
| Volumen evitado | Diferencia frente a la línea base ajustada, en m³ | Informar de la estimación y su incertidumbre |

### Tres supuestos que requieren validación

1. **Hay una serie a escala de edificio.** La UAB publica consumo agregado [1]. Verificar con el responsable de datos si existe desglose, resolución y permiso de uso.
2. **El flujo nocturno persistente es una señal útil.** Contrastar con horarios, limpieza y riego. Calibrar el umbral con lecturas del punto.
3. **Mantenimiento puede actuar a tiempo.** Confirmar el circuito con el servicio y ensayar un aviso de principio a fin.

## 4. Actores, gobernanza y comunicación

| Actor | Poder / interés estimados | Acuerdo o acción | Canal |
|---|---|---|---|
| Responsable del edificio e infraestructuras | Alto / alto | Autoriza el punto y evalúa seguridad y continuidad | Reunión de inicio y acta de decisión |
| Mantenimiento | Alto / alto | Revisa avisos, confirma incidencias y conserva el registro | Canal interno acordado y revisión semanal |
| Oficina de Sostenibilidad | Alto / alto | Aconseja sobre indicadores y contexto de consumo | Resumen mensual y revisión antes de publicar |
| Personal de limpieza y gestión del edificio | Medio / alto | Comunica horarios y excepciones que afecten a las alertas | Calendario operativo y contacto de referencia |
| Estudiantes y personal usuario | Bajo / medio | Consulta datos agregados y comunica anomalías observadas | Panel y aviso de cierre del piloto |

Coordinación mantiene el registro de decisiones y convoca una revisión semanal durante el piloto. Mantenimiento es el responsable operativo de cada aviso. El propietario del dato decide qué puede salir del entorno interno. Al cierre se documentan resultados, calibración, coste de operar y condiciones de continuidad. La ampliación exige un responsable estable y financiación.

## 5. Demostrador y aceptación

Abrir `prototipo/index.html` en un navegador. Elegir **Normal** y comprobar que el panel muestra cero alertas. Cambiar a **Posible fuga** y revisar la alerta de las **03:00**, junto con la serie y la tabla. El escenario contiene 24 lecturas horarias de caudal medio. La regla usa más de 20 L/h en tres intervalos nocturnos seguidos entre las 00:00 y las 05:00. El panel suma caudal × una hora para estimar litros diarios.

Arquitectura de la demo: lecturas simuladas → cálculo de consumo y detección → visualización y revisión humana. En el piloto la fuente se sustituiría por mediciones calibradas. El umbral es ilustrativo, la demo no recibe datos en directo y un aviso requiere comprobación humana.

## Fuentes y trazabilidad

1. [UAB · Consums d’aigua](https://www.uab.cat/web/aigua/consums-1345825587601.html). Dato agregado de 2025.
2. [UAB · Actuaciones en materia de agua](https://www.uab.cat/web/agua/actuaciones-1345849197191.html). Contexto institucional.
3. [Línea base histórica · WBS, Gantt, PERT y RACI](https://github.com/ShengxuanLing/Gestio-de-projectes/blob/47a3d10f5ed77e468bb72a1149ef2d4e08035e90/docs/PLAN-DE-GESTION.md). El tablero actual se conserva en `docs/tablero.csv`.
4. Dario Cottafava, *Group Work Description*, pp. 4–5, y *Tutorial IA: Prototipar el proyecto final*, pp. 7–12. Material del curso.
5. El modelo lógico y los supuestos iniciales del equipo están en `docs/Teoria_del_cambio_UAB_agua.docx`.

Los valores de simulación, el presupuesto, las puntuaciones de riesgo y las metas provisionales se identifican como supuestos. El registro `docs/Registro_IA.md` documenta la asistencia y la revisión pendiente del equipo.
