# Contexto científico: quemas del Delta y humo en Rosario

**Mapa de lectura, no reemplazo de la lectura.** Lo armó Claude con resúmenes de búsqueda, sin leer los
artículos completos. Cada cifra se verifica en la fuente original antes de usarla; las conclusiones van en
`docs/cuaderno.md`.

## Qué se quema y por qué
- Las islas del Delta del Paraná frente a Rosario son humedales con pastizales. Las quemas se usan
  sobre todo para renovar pasturas para ganado, y se descontrolan con la sequía.
- **2020**: sequía severa y bajante extraordinaria. Morandeira contó focos de FIRMS en el Bajo Paraná
  ([ISPRS 2021](https://isprs-archives.copernicus.org/articles/XLVI-4-W2-2021/109/2021/)).
  Se citan unas 90 000 ha quemadas a agosto de 2020
  ([Wikipedia, fuente secundaria](https://en.wikipedia.org/wiki/2020_Delta_del_Paran%C3%A1_wildfires)) y
  más del 17 % de la superficie del Delta afectada ([ONU](https://www.un.org/en/academic-impact/researching-environment-argentinian-university-monitors-impact-fires-wetlands)).
- **2022**: cerca de 100 000 ha en dos semanas alrededor de Rosario según Copernicus/Sentinel-2
  ([copernicus.eu](https://www.copernicus.eu/en/node/12166)).
- **Nivel del río**: Montico et al. (UNR, 2023) muestran que la bajante combinada con la sequía
  redujo fuertemente la superficie cubierta por agua. Esto respalda usar la altura del Paraná como
  variable de fondo.

## Transporte del humo hacia Rosario
- **Binet et al. (2025)**, *Atmospheric Pollution Research*, doi:10.1016/j.apr.2025.102712: humo del
  Delta medido en San Lorenzo (sitio industrial) y Fighiera (rural) entre el 6 y el 17 de septiembre de 2022.
  Suba de NO₂, CO, carbono negro y AOD; NO₂ +759 % en el sitio rural frente a días sin fuego
  ([ScienceDirect](https://sciencedirect.com/science/article/abs/pii/S1309104225003149),
  [PDF en repositorio UCA](https://repositorio.uca.edu.ar/handle/123456789/20819)).
- **Propagación de NO₂** con TROPOMI y trayectorias HYSPLIT hacia adelante desde los focos, a 20–2000 m
  sobre el suelo ([Advances in Space Research, 2024](https://www.sciencedirect.com/science/article/abs/pii/S0273117724003776)).
  Es un antecedente directo para la Fase 3.
- **Contaminantes en Rosario por teledetección** (incendios y cuarentena COVID): trayectorias HYSPLIT
  hacia atrás para vincular píxeles de fuego con masas de aire que llegan a la ciudad
  ([Remote Sensing Applications, 2024](https://www.sciencedirect.com/science/article/abs/pii/S2352938524001903)).
- **Evento extremo previo**: detección satelital y en superficie de nubes de humo muy densas del Delta
  que afectaron el centro del país ([Advances in Space Research, 2011](https://www.sciencedirect.com/science/article/abs/pii/S0273117711008313)).

## Magnitud e impacto sanitario
- **Junio de 2020**: el Laboratorio de Medio Ambiente de la FCEIA-UNR midió PM10 y PM2.5 hasta cinco
  veces por encima de los límites (fuente de prensa,
  [rebelion.org](https://rebelion.org/?p=731822)).
- **Agosto de 2022**: partículas entre 6 y 9 veces más altas con humo que sin humo (prensa,
  [La Capital](https://www.lacapital.com.ar/la-ciudad/humo-las-islas-el-aire-rosario-es-seis-veces-mas-toxico-que-el-otras-grandes-urbes-n10025464.html)).
- **Infartos 2022**: un estudio *case-crossover* publicado en *International Journal of Environmental
  Health Research*, doi:10.1080/09603123.2024.2434208, encontró más síndromes coronarios agudos en días
  con humo del Delta; la prensa cita PM2.5 de ~34 µg/m³ en días de quema
  ([Meteored](https://www.meteored.com.ar/noticias/ciencia/incendios-en-el-delta-el-humo-de-las-quemas-aumento-el-numero-de-infartos-en-rosario-indica-un-estudio.html),
  [El Litoral](https://ellitoral.com/informacion-general/salud-rosario-quema-estudios-publicacion-infartos_0_4Ed97gIuDL.amp.html)).
  Ese estudio tuvo que **clasificar días con y sin humo**: si el paper publica esas fechas, son una
  verdad de campo independiente para validar nuestras etiquetas METAR.

## Implicancias para el proyecto
1. **Episodios de referencia** para validar: junio de 2020, agosto–septiembre de 2022 (sobre todo del 6
   al 17 de septiembre).
2. La literatura ya usa HYSPLIT y TROPOMI. Nuestro aporte distintivo es el **pronóstico probabilístico
   operativo** con etiquetas METAR, no el análisis retrospectivo.
3. Variables respaldadas por evidencia: focos FIRMS, viento, nivel del río y sequía.

## Para leer completo (prioridad)
1. Binet et al. 2025: el más cercano a nuestro problema.
2. El paper de propagación de NO₂ con HYSPLIT, antes de la Fase 3.
3. El estudio de infartos, para buscar la lista de días con humo.
