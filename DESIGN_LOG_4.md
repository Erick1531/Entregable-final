# 🧭 Rumbo — Navegación Activa en Tiempo Real  
**Explora, marca y registra rutas de forma intuitiva y visual.**

Rumbo es una aplicación web de navegación interactiva que permite a los usuarios **guardar puntos estratégicos y grabar rutas directamente sobre un mapa**, con una interfaz moderna, minimalista y de alto contraste enfocada en la usabilidad.

---

### Pasos para ejecutar

1. Clona el repositorio:

- En la termial se debe correr el comando git clone https://github.com/Erick1531/Entregable-final.git

2. Se debe buscar la carpeta donde se guardo el proyecto

3. Una vez dentro de la carpeta del proyecto se debe crear un entorno virtual con el comando python -m venv Lab1

3. Se debe activar el entorno virtual con el comando:

- Windos: Lab1\Scripts\activate

- Linux: source Lab1/bin/activate

4. Instalar flask dentro del entorno virtual utilizando el comando pip install flask

5. Despues se debe ejecutar el proyecto con el comando: Python main.py 

6. Abrir con un control click la ip que la terminal te proporciona para entrar a RUMBO

7. Usar RUMBO

- Al iniciar veras un boton en grande de color verde que te llevara al mapa de rumbo

- Al cargar la página, verás el mapa de Tijuana

- Haz clic en cualquier parte del mapa para añadir puntos

- Usa el botón "GRABAR" para trazar rutas

- Los puntos guardados aparecen en la lista lateral

---

### Stack tecnologico

- Flask: Backend ligero para servir la aplicación y manejar la lógica base.

- Leaflet.js: Librería de mapas interactivos para visualización, puntos y rutas.

- Tailwind CSS: Framework de estilos utility-first para una interfaz moderna, responsiva y consistente.

- Font Awesome: Iconografía clara para acciones y estados del sistema.

---

### Justificacion del diseño

- La interfaz de RUMBO sigue principios de usabilidad aprendidos en actividades anteriores:

1. Landing Page (Vista 1): Diseño inspirador que "vende" la experiencia antes de usar la app

2. Simplicidad Visual (Actividad 1)

- Contraste alto: Colores neón sobre fondo oscuro para máxima legibilidad

- Jerarquía clara: Botones principales más grandes y centrados

- Espacio negativo: Elementos no amontonados, respiración visual

3. Feedback Inmediato (Actividad 2)

- Toasts animados: Confirmación de acciones en centro de pantalla

- Cambios de estado: Botones cambian color según su función

- Animaciones: Marcadores con pulso, rutas con efectos visuales

4. Flujo Intuitivo (Actividad 3)

- Dos modos claros: "PUNTO" (click único) vs "GRABAR" (ruta continua)

- Confirmaciones: Popups preguntan antes de guardar

- Deshacer fácil: Botón visible durante grabación

### Diseño Responsive

- Escritorio: Mapa grande (75%) + Lista lateral (25%)

- Móvil: Pestañas inferiores para alternar entre vista mapa y lista

- Tablet: Layout adaptativo según orientación

### Accesibilidad

- Contraste 4.5:1 entre texto y fondo

- Tamaños de toque > 44px en versión móvil

- Etiquetas ARIA para lectores de pantalla

- Navegación por teclado habilitada

### Experiencia del Usuario

- Primer uso: Interface auto-explicativa, no requiere tutorial

- Acciones principales visibles y accesibles

- Errores prevenidos: Validación de rutas mínimas

- Carga rápida: Sin esperas, interacción inmediata

---

### Requisitos / dependencias

- Git

- Navegador web

- Python 3.9+

- pip

- Flask

---

### Creditos a la IA

### Este proyecto fue co-creado iterativamente con Gemini Canvas mediante los siguientes prompts:

- Fase 1: Conceptualización y Diseño Inicial

Crea una Landing Page HTML para una app de mapas llamada 'Rumbo'. Debe tener un Hero con imagen de fondo de mapa estilizado, título grande y botón CTA 'Explorar Mapa'. Usa Tailwind CSS. El diseño debe inspirar aventura y seguridad."

"Modifica la paleta de colores hacia un diseño más profesional y atractivo visualmente, manteniendo la usabilidad."

"Refina el diseño actual haciéndolo visualmente impactante pero manteniendo la accesibilidad para todos los usuarios."

- Fase 2: Integración de Funcionalidad de Mapas

"Genera un archivo HTML que incluya Leaflet.js vía CDN. Crea un mapa centrado en Tijuana (32.5149, -117.0382) con OpenStreetMap. Asegura que los controles de zoom estén posicionados según principios de ergonomía."

"Implementa un sistema de marcadores interactivos: al hacer clic en el mapa, aparece un marcador temporal con popup de confirmación. Al aceptar, envía las coordenadas a un endpoint Flask simulando guardado en servidor."

- Fase 3: Sistema de Grabación de Rutas

"Extiende la funcionalidad para permitir grabación de rutas. Implementa un modo grabación donde los clics sucesivos creen una línea conectada, con visualización en tiempo real."

"Corrige el sistema de grabación para que los puntos se conecten automáticamente y añade un botón para terminar la grabación con confirmación."

- Fase 4: Interfaz Dual y Refinamiento UX
 
"Transforma la interfaz a diseño de dos columnas: Mapa (75%) y Lista de Lugares (25%). En móvil, implementa pestañas para alternar entre vistas."

"Implementa sincronización bidireccional: los marcadores en el mapa aparecen en la lista, y al hacer clic en la lista el mapa se centra en ese punto."

- Fase 5: Optimización Visual y Accesibilidad
 
"Mejora la visibilidad de marcadores cambiando el color verde a azul neón (#00f3ff) para mayor contraste sobre cualquier fondo del mapa."

"Implementa sistema de estados visuales: marcadores temporales (gris), guardados (azul neón), error (rojo), con animaciones diferenciadas."

"Añade atributos ARIA a todos los controles y optimiza para navegación por teclado."

- Fase 6: Manejo de Estados y Robustez

"Implementa manejo de errores de red: cuando falle la conexión, muestre mensaje claro y permita reintentar."

"Añade sistema de toast notifications para feedback de acciones: guardando, éxito, error, con iconografía clara."

- Fase 7: Refinamiento Final

"Optimiza botones según Ley de Fitts: botón principal 'PUNTO' más grande y central, controles secundarios accesibles pero menos prominentes."

"Asegura que todos los elementos interactivos tengan hover states y feedback táctil en dispositivos móviles."