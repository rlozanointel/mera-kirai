# 📋 Bitácora de Seguimiento, Pendientes y Hoja de Ruta (`SEGUIMIENTO_PENDIENTES.md`)

> Documento vivo de memoria operativa para **Viajes La Ruta del Águila**, **Estética Alma** y el ecosistema **Mera-Kirai / Vromlix**.

---

## 📌 Punto 0: Estrategia del Cupón Cruzado `ESTETICA10` (Recordatorio Operativo)
- **Estado Actual:** El cupón `ESTETICA10` (**10% de descuento directo**) está **abierto para todos los visitantes** en `mera-kirai.com`, hayan ido o no previamente a la estética, para eliminar fricción y maximizar el cierre de ventas en viajes.
- **Acción Futura Acordada:** Imprimir tarjetas físicas de agradecimiento y colocarlas en el espejo de tocador de **Estética Alma** (*Calle Río Nexapa #6101*) para que cada clienta de corte, tinte o uñas escanee el QR hacia los viajes, y cada viajero reciba un cupón de servicio capilar en el salón.

---

## 📌 Punto 10.4: Activación Bancaria Stripe, CLABE Real y Kit de Acrílico en el Local
1. **Cuenta CLABE y Stripe México (En espera de datos de la Hermana Alma):**
   - La interfaz de cobro con tarjeta (Stripe) y transferencia SPEI en `index.html` ya está programada.
   - **Pendiente para activar liquidación real:** En cuanto la hermana Alma proporcione su **CLABE interbancaria de 18 dígitos**, **RFC (RESICO)** e **INE**, reemplazaremos la CLABE temporal (`012 650 01548796541 2`) en el modal de pago y dejaremos conectada su cuenta en Stripe México para transferencias automáticas.
2. **Kit Físico en el Salón (Calle Río Nexapa #6101):**
   - Colocar porta-acrílico en recepción con **QR de WiFi para clientas**, **QR del Catálogo de Viajes (`mera-kirai.com`)**, **QR de Reseñas en Google Maps** y datos de transferencia SPEI.

---

## 📌 Punto 17: Arquitectura de Subagentes vs. Skills vs. Scripts Python
- **`arbitro_adversarial` (Subagente Activo):** Revisa de forma crítica cada entrega (precios, enlaces, imágenes, contraste visual, políticas legales y experiencia móvil) antes de dar por cerrada una iteración.
- **Motor Diario de Cartelera (`build_master_catalog.py` + `.github/workflows/daily_catalog_sync.yml`):** Script determinista en Python + Cron diario en GitHub Actions que cruza `sectur_destinos.db` y `cdmx_events.db`, depura fechas vencidas cada 24 horas y actualiza los 908+ registros con museos, platillos típicos y costos de boletos.
- **`subagente_contable` (Próxima Fase al Registrar la Primera Venta Real):** Subagente especializado que calculará automáticamente la retención mínima de **ISR en RESICO (1.0% – 1.25%)**, deducción de gasolina/peajes/mantenimiento de la Suzuki Ertiga y el reparto transparente **50% / 50% de utilidad neta** dentro del panel administrativo `#view-gestor`.

---

## 📌 Punto 19: Ecosistema de Subdominios Futuros (`*.mera-kirai.com`)
Arquitectura preparada en Cloudflare DNS y en el panel Super-Admin (`#view-gestor`) para lanzar progresivamente los siguientes giros sin pagar hosting adicional:
1. **`estetica.mera-kirai.com`** *(Activo)* → Renderizado directo en el borde mediante Cloudflare Worker transparente hacia el Estudio de Belleza Imagen y Estilo • Estética Alma (sin redirección ni cambio de URL en el navegador).
2. **`contabilidad.mera-kirai.com`** *(En planeación — NexoContable)* → Despacho digital de asesoría fiscal RESICO, facturación CFDI 4.0 y declaraciones mensuales para pequeños negocios y transportistas.
3. **`pet.mera-kirai.com`** *(En planeación — Pet Studio AI)* → Sesiones fotográficas profesionales y retratos temáticos con IA para mascotas en Puebla, con entrega digital e impresa.
4. **`mercadito.mera-kirai.com`** *(En planeación — El Mercadito Regional)* → Venta por encargo de productos artesanales auténticos traídos directamente en nuestros viajes (sidra y pan de queso de Zacatlán, café y vainilla de Cuetzalan, plata 925 de Taxco, rompope y salsas).
5. **`belleza.mera-kirai.com`** *(En planeación — Catálogo de Insumos)* → Venta de kits post-alaciado, ampolletas, shampoos sin sal y productos traídos de *Expo Beauty Show (EBS)* en CDMX.

---

## 📌 Punto 21: Sistema de Alertas Administrativas, Permisos y Cupo Mínimo
Recordatorios integrados en el panel de control (`#view-gestor`) y programados para alertar oportunamente:
1. **Alerta de Cupo Mínimo (48 Horas Antes del Viaje):**
   - Si una salida en la **Suzuki Ertiga VIP** tiene **4 o más lugares reservados**, se marca como **Confirmada (Verde)** y se solicita liquidar el 80% restante.
   - Si a las 48 horas previas tiene **menos de 4 asientos**, dispara alerta para ofrecer cambio a traslado privado o ejecutar el **reembolso íntegro del 100% de la Pre-venta ($200 MXN)** el mismo día.
2. **Alertas de Licencias y Permisos del Local (Estética Alma - Río Nexapa #6101):**
   - Renovación anual de **Aviso de Funcionamiento COFEPRIS / Salubridad**.
   - Dictamen anual de **Protección Civil Municipal (Puebla)**, recarga de extintor vigente y señalética de ruta de evacuación.
   - Refrendo de **Licencia de Funcionamiento Municipal** del Ayuntamiento de Puebla.
3. **Alertas Vehiculares (Suzuki Ertiga VIP — Chofer Efraín):**
   - Póliza de **Seguro de Viajero con Cobertura Amplia de Pasajeros**.
   - Verificación vehicular semestral del Estado de Puebla y servicio preventivo de frenos/llantas antes de salidas largas.

---

## 📌 Punto 22: Amenidades de Conciertos ("Kit Concierto") e Inteligencia Comercial (Pata de Perro)
- **Aprendizaje Clave:** Agencias como *Pata de Perro* operan salidas exitosas a conciertos en CDMX vendiendo **exclusivamente el transporte redondo** (el cliente compra su propio boleto del evento en la zona y costo que prefiere, eliminando el riesgo de inventario y reventa para nosotros).
- **Ventaja Competitiva de La Ruta del Águila:**
  - Salida cómoda desde San Manuel (sin aglomeraciones en Parque Juárez).
  - Apartado accesible con solo **$200 MXN** (en lugar del 50% que exige la competencia).
  - **Kit Concierto Ejecutivo Incluido:** Snack pack de cortesía (botana/galleta + agua fría embotellada) + **Gafete Conmemorativo de Colección del Tour** + Seguro de Viajero con chofer sobrio asignado que espera hasta que termina la última canción.

---

## 📌 Punto 23: Protocolo de Cotizaciones Complejas (Luna de Miel, El Chepe, Cancún — fraVEO vs. Paquete Propio)
- **Diferenciación Operativa:**
  1. **Operación Propia Terrestre (Ertiga VIP):** Conciertos CDMX, Pueblos Mágicos cercanos y traslados ejecutivos. Tarifa cerrada fija ($549 - $950 MXN) y apartado directo con $200.
  2. **Grandes Expediciones / Luna de Miel (fraVEO):** El Chepe Express, Cancún, Los Cabos, Europa o cruceros. Requieren vuelos, noches de hotel y traslados privados.
- **Flujo de Atención cuando el Cliente Pide Cotización:**
  1. Alma IA (o el formulario web) recaba: **Destino, Número de Pasajeros, Fechas Tentativas y Correo/WhatsApp**.
  2. El sistema envía los datos a la Hermana Alma y se evalúan dos vías:
     - **Vía fraVEO:** Acceso a tarifas mayoristas de cadenas hoteleras, aerolíneas y operadores receptivos con comisiones negociadas.
     - **Vía Directa (Armado Propio):** En circuitos locales o combinaciones donde fraVEO añada intermediación innecesaria, armamos la propuesta directa.
  3. **Generación de Propuesta Formal en PDF:** Se entrega al cliente una cotización profesional membretada con desglose de itinerario, políticas de equipaje, hospedaje y facilidades de pago diferido.

---

## 📌 Punto 24: Sincronización Automática 05:00 AM (Pipeline Unificado)
- **Crontab Local Actualizado:**
  - `05:00 AM`: `CDMX_Event_Radar/automation/run_nightly_sync.sh` extrae eventos de CDMX y SECTUR, ejecuta `build_master_catalog.py`, actualiza el catálogo de 909 opciones y hace `git push origin main` hacia `mera-kirai.com`.
  - `05:30 AM`: `vromlix_ops.sh` (mantenimiento y sincronización).
  - `06:00 AM`: `agent_nightly_ops.py` (auditoría nocturna).
  - `10:00 AM`: `youtube_daily_digest.py` (17 canales tras la mañanera del pueblo).

---

## 📌 Punto 25: Aislamiento Móvil Estricto (`@media (max-width: 768px)`)
- Todas las adaptaciones móviles (apilado de columnas en modales, chat flotante adaptativo al 100vw - 24px, catálogo nacional vertical y distribución táctil) están aisladas en CSS responsivo, garantizando que la versión de laptop y monitores de escritorio (> 768px) permanezca **100% intacta e idéntica a la visualización aprobada**.

---

## 📌 Punto 26: Erradicación de Desbordes Móviles, Tarjetas Compactas y Paginación Instantánea (Árbitro Adversarial)
- **Bloqueo Antidesbordamiento Horizontal Estricto:**
  - `html, body` asegurados con `overflow-x: hidden !important; width: 100% !important; max-width: 100vw !important; position: relative !important;`.
  - `.slider-wrapper` configurado con `overflow: hidden; max-width: 100vw;` y `perspective: none` en móvil, eliminando la proyección 3D que expandía el ancho de página.
- **Anclaje Físico de Botones Flotantes y Chat Alma IA:**
  - WhatsApp (`.whatsapp-float` a `bottom: 18px; right: 16px; z-index: 9998`).
  - Orbe IA (`.ai-orb-trigger` a `bottom: 80px; right: 16px; z-index: 9999`).
  - Ventana Chat (`.ai-chat-window` anclada con `left: 8px; right: 8px; width: auto; max-width: calc(100vw - 16px); bottom: 74px; height: 72vh; z-index: 10005;` con `overscroll-behavior: contain` y `overflow-y: auto` táctil suave).
  - Botón de cierre `✖` ampliado con área táctil accesible de 44x44px.
  - Input con `font-size: 16px` para prevenir el zoom automático no deseado de iOS Safari.
- **Compactación de Tarjetas de Salidas Confirmadas (EBS 2026 y Xochimilco):**
  - Se eliminaron las largas listas de viñetas que duplicaban el itinerario en la vista principal.
  - Se reemplazaron por chips/pills elegantes y concisos (`🚐 Redondo San Manuel`, `🛡️ Seguro de Viajero`, `🧳 Espacio Insumos`, `🛶 Trajinera Iluminada`).
  - Botón claro `✨ Ver Itinerario y Detalles` que despliega el modal interactivo con el cronograma minuto a minuto sin forzar desplazamientos verticales infinitos en laptop ni en celular.
- **Paginación en Lotes y Carga Rápida del Catálogo Maestro:**
  - Carga inicial ultrarrápida de 24 tarjetas (< 10ms) en lugar de renderizar los 909 destinos simultáneamente.
  - Botón ergonómico `Cargar más opciones (+24)` para navegación fluida y sin congelamiento de memoria.
  - Tarjetas compactas con botón `🔍 Ver Ficha` conectado al modal interactivo de atracciones y gastronomía típica.
- **Compromiso Formal de Cotización:** Se calibró el compromiso formal de entrega en PDF a **24 a 48 horas hábiles** para cotizaciones complejas y paquetes fraVEO (hoteles + vuelos + trenes turísticos).

---

## 📌 Punto 27: Catálogo Minimalista Google-Search, Jerarquía de Modales (Z-Index) y Cotización Empática IA
- **Integridad de Información Confirmada (Punto 1):**
  - Se verificó y aseguró que ningún dato de itinerarios hora por hora, vehículos, inclusiones ni amenidades de EBS 2026, Xochimilco o destinos nacionales fue eliminado. Todo se despliega en su totalidad y con alta fidelidad dentro del modal de detalles (`openSharedElementModal()`).
- **Calibración Realista de Cotizaciones (Punto 2):**
  - Se ajustó el tiempo de promesa de entrega de cotizaciones formales desglosadas en PDF para paquetes a la medida fraVEO (El Chepe, vuelos, Cancún, circuitos) a **24 a 48 horas hábiles**, garantizando viabilidad operativa frente a horarios de mayoristas y fines de semana.
- **Jerarquía y Apilamiento de Modales (Z-Index Fix - Punto 3.d):**
  - Se resolvió el conflicto donde `#destino-detail-modal` aparecía oculto detrás del catálogo en laptop y móvil.
  - Nueva jerarquía estricta: `#modal-catalogo-nacional` (`z-index: 10000`), `#destino-detail-modal` (`z-index: 10020` y tarjeta `10021`), `.ai-chat-window` (`z-index: 10030`).
  - Al cerrar el detalle, el catálogo conserva exactamente la posición de scroll y los filtros del usuario.
- **Rediseño Minimalista del Catálogo Estilo Google Search (Punto 3.e):**
  - Se eliminaron títulos verbosos kilométricos y la leyenda fija que saturaba la pantalla.
  - Barra superior compacta (~85px en móvil): Título limpio `Catálogo de Destinos`, botón de cierre `✖`, barra de búsqueda integrada tipo píldora y selector de estados.
  - Fila horizontal única deslizable de colecciones (Pueblos Mágicos, Barrios, Rutas, Ecoturismo, UNESCO). Las sub-pills secundarias se ocultan cuando el filtro es "Todos".
  - **Resultado:** El área visible de tarjetas de destinos pasó del 3% a más del 85% del viewport en teléfonos celulares.
- **Cotización Empática e Inmediata con Alma IA (Punto 3.c):**
  - Botón renombrado a `<i class="fas fa-wand-magic-sparkles"></i> Cotizar`.
  - Al hacer clic, abre de inmediato el chat de Alma sin quedar bloqueado por el catálogo.
  - Alma saluda mencionando el destino específico y sus atractivos (playas y comida en Acapulco, magia colonial en Pueblos Mágicos, ambiente y transporte con chofer en conciertos CDMX) y formula preguntas breves de cualificación (número de personas y fecha estimada).
  - Incluye chips interactivos de respuesta rápida (`👥 2 Personas`, `👨‍👩‍👧‍👦 Familia (4-6)`, `🗓️ Fin de Semana`, `📱 WhatsApp Alma`).
- **Navegación Ergonómica y Soporte Dual Internacional (Puntos 3.a y 3.b):**
  - Botón de tarjeta renombrado a `Ver Detalles` (sustituyendo "Ver Ficha"). Se mantuvo el clic exclusivo en el botón para prevenir aperturas accidentales al deslizar con el pulgar en el móvil.
  - Soporte de contacto dual integrado: Botón de WhatsApp directo con Alma en Puebla (`+52 222 801 6244`) y botón alternativo de soporte directo con Rogerman en Irlanda (`+353 8 77 66 55 36`).

### 28. Refinamiento Integral de Filtros, Apartado $200 MXN, Modal WhatsApp Dual y Experiencia Móvil (2026-10-18)
- **Filtros Dinámicos y Deselección Toggle (Punto 1):**
  - Corregido el bug donde las sub-píldoras no eliminaban la clase `.active` al hacer clic en varias ubicaciones consecutivas.
  - Ahora cada sub-píldora cuenta con comportamiento toggle: al hacer clic sobre una activa, se desmarca regresando limpiamente a "Todas".
  - Las macro-píldoras principales (Pueblos Mágicos, Playas & Caribe, Rutas, Conciertos CDMX, VIP Internacional) se sincronizan de forma limpia y exclusiva.
- **Flujo de Apartado $200 MXN y Modal de Elección WhatsApp (Punto 2):**
  - Separación clara y profesional de acciones en la ficha del destino (`#destino-detail-modal`):
    1. **Botón Principal:** `Apartar Asiento ($200 MXN)` que abre de inmediato el modal de pago y selección de asientos Suzuki Ertiga (`#pay-modal`), con desglose SPEI BBVA, depósito en OXXO, pasarela de tarjeta y aplicación del cupón `ESTETICA10`.
    2. **Botón de Contacto:** `WhatsApp` con icono oficial que despliega un modal elegante (`#whatsapp-choice-modal`) para elegir:
       - **Hermana Alma (Puebla):** Contacto comercial fraVEO y reservaciones (`+52 222 801 6244`).
       - **Roger Man (Irlanda):** Soporte inmediato y seguimiento (`+353 8 77 66 55 36`).
       - **Enviar a Ambos:** Envía el mensaje con el itinerario y precio pre-llenado a ambos números.
- **Cotización con IA en Capa Superior sin Cerrar Catálogo (Punto 3):**
  - Se eliminó la llamada destructiva `closeCatalogoNacionalModal()` en el botón `Cotizar`.
  - La ventana del chat de IA de Alma (`.ai-chat-window`) ahora se abre directamente encima del catálogo (`z-index: 10040 !important`), saludando con los datos y atractivos específicos del destino seleccionado.
  - Al cerrar la consulta de la IA, el usuario permanece exactamente en la misma sección y tarjeta del catálogo donde estaba.
- **Optimización Móvil y Neutralización de Caché (Punto 4):**
  - Botón de cierre `✖` del catálogo fijado de forma absoluta en la esquina superior derecha (`top: 10px; right: 12px; z-index: 50`) con padding de seguridad (`padding-right: 54px`) en `.catalogo-minimal-topbar` para evitar cualquier colisión con el título o buscador.
  - Actualización de versiones de assets en `index.html` (`?v=20261018b`) y cabeceras `Cache-Control: no-cache` para forzar a los navegadores móviles (Chrome/Safari) a descargar los estilos corregidos de sombreado cyan (`.catalogo-filter-pill.active`) y la jerarquía de modales.

---

### 29. Implementación Integral de los 12 Puntos Acordados (2026-10-30)
- **1. Apertura Inmediata de Cotizar IA en Catálogo:**
  - Corregida la condición de carrera por propagación de eventos (`event.stopPropagation()`, bandera de protección por marca de tiempo y lista blanca en el listener de documento).
  - Elevado el `z-index` a `10055` en escritorio y móvil, garantizando que el chat de la IA responda instantáneamente en cualquier tarjeta del catálogo.
- **2. Sellos Diagonales de "AGOTADO" / "AGOTADOS" en Salidas Confirmadas:**
  - Integrados overlays diagonales en mayúsculas de alto impacto visual sobre las tarjetas de Expo Beauty Show (EBS Citibanamex) y La Llorona en Xochimilco en `index.html`.
- **3. Cumplimiento Exhaustivo de Requerimientos de Hermana Alma:**
  - **3a & 5. Precios Oficiales y Palabra "Desde":** Actualizados en `estetica.html` los 19 servicios oficiales manuscritos por Alma, aplicando "Desde" en los servicios capilares con costo variable y precios fijos donde ella lo especificó.
  - **3b & 12.3. Regla del Bono 10% en Viajes (`ESTETICA10`):** Establecido formalmente que aplica al realizarse cualquier Diseño de Color, Alisados Progresivos, Paquete de Faciales, Paquete de XV Años o Paquete de Novia.
  - **3c. Nombre Oficial del Salón:** Actualizado a **Estudio de Belleza Imagen y Estilo "Alma"**.
  - **3d. Cortes Gratuitos por Alumna Supervisada & Desglose:** Integrado banner de gancho comunitario para cortes sin costo supervisados paso a paso por Alma (Lun, Mié y Vie de 4:00 PM a 5:00 PM con cita previa), más desglose interactivo desplegable de qué incluye cada uno de los 19 servicios.
  - **3e & 4. Cuenta Real Banco Azteca, Deshabilitación de Stripe y Registro en localhost:8080:** Conectada la cuenta real de Banco Azteca (CLABE `127180012120460272`, Beneficiario: `Alma Luis`), deshabilitadas temporalmente las pestañas de Stripe y OXXO para no comprometer datos fiscales hasta que ella decida, y añadida tarjeta prioritaria **"Hermana Alma"** en `tasks.json` del dashboard local de Rogerman.
- **6. Generación del Catálogo Editorial de Lujo en PDF:**
  - Creada plantilla editorial de revista coleccionista de 8 páginas (`catalogo_editorial_revista.html`) y compilado `Catalogo_Editorial_La_Ruta_Del_Aguila_2026.pdf` de alta resolución (3.6 MB) listo para revisión previa del usuario antes de distribución.
- **7. Tienda Oficial Lendan Cosmetics (`tienda.html`):**
  - Creada plataforma e-commerce boutique con las 7 líneas profesionales europeas en video, selector de modalidad B2C (cuidado en casa) vs B2B (precio especial a estilistas) y checkout automatizado vía WhatsApp.
- **8. Paquetes Promocionales en Video & Cartelera en `estetica.html`:**
  - Integrados los 4 paquetes promocionales de Alma (Alisado Progresivo desde $800, Coctel Capilar + Depilación $600, Gelish + Ceja $200, Facial Profundo $400), reproductor de reel en video y galería con carteles originales.
- **9 & 10. Optimización Tipográfica y Mobile First:**
  - Aumentado tamaño de fuente base a 16.5px, interlineado a 1.7–1.75, diseño espacioso antifatiga visual y adaptabilidad completa para pantallas de hasta 360px.
- **11. Identidad Institucional:**
  - Actualizado el lema a **"Más de 30 años nos respaldan"** e incorporada la leyenda **", etc."** en la presentación del salón.
- **12. Actualización de Fechas y Sincronización Global:**
  - Salidas activas sincronizadas a Noviembre y Diciembre 2026.
  - Asistente Alma IA y Modal de WhatsApp Dual (Alma Puebla / Rogerman Soporte) integrados en `estetica.html`.
  - Preservado el acceso directo a Realidad Aumentada (`ra.html`) y enlaces permanentes a `✈️ Viajes` y `🛍️ Tienda` en el encabezado móvil.

---

### 30. Actualización Integral Noviembre 2026 & Hoja de Ruta Futura (GEO, Editorial Día 25 y Cierre de Pagos)
- **Estado de Pagos Web Confirmado por Rogerman (sobre $6,000 MXN):**
  - `29/Oct/2026`: `$3,000.00 MXN` (Folio `572026102995248356`).
  - `06/Nov/2026`: `$1,000.00 MXN` (confirmado por Rogerman).
  - `13/Nov/2026`: `$1,000.00 MXN` (Folio `3220261113162641199`).
  - **Total recibido después de los $3,000:** `$2,000.00 MXN` (**Total web acumulado:** `$5,000.00 MXN` • **Saldo pendiente:** `$1,000.00 MXN`).
- **Cadencia Mensual del Catálogo Editorial (`catalogo_editorial_revista.html` + PDF):**
  - **Día 25 de cada mes** (proceso manual asistido con Alma): definir promos/destinos del mes siguiente y regenerar la edición adelantada (en noviembre se publica Diciembre; el 25 de diciembre se publica Enero, etc.).
- **Pendiente a Futuro #1 — Guías Estáticas por Destino (SEO / GEO para IAs):**
  - Crear páginas HTML estáticas individuales dentro de rutas/subcarpetas del mismo dominio (NO subdominios por destino para no dividir autoridad), ej.: `mera-kirai.com/viajes/acapulco-fin-de-ano.html`, `mera-kirai.com/conciertos/estadio-gnp-desde-puebla.html`, conectadas en `sitemap.xml` para responder búsquedas literales en Google, ChatGPT, Perplexity y Gemini.
- **Pendiente a Futuro #2 — Psicología de Experiencias en Copy Web:**
  - Refinar encabezados de tarjetas y confirmaciones en `index.html` y `estetica.html` para vender recuerdo, anticipación y experiencia (no solo "transporte redondo").

---

### 31. Acuerdos Reunión Presencial 25/Nov/2026 (`20261125_124737.m4a`) + Audio WhatsApp 29/Nov/2026 — Saldo Pendiente (`$700`), Iguala `$1,500/mes` y Meta Muse "Nina"
- **Saldo Web Pendiente (`$700.00 MXN` tras abono de `$300.00 MXN`):**
  - El `26/Nov/2026` (`10:44 AM`) Rogerman solicitó un adelanto urgente por WhatsApp; Hermana Alma envió transferencia (*"Aunque sea esto, la próxima semana ya me emparejó por fa"*) y Rogerman confirmó haber recibido **`$300.00 MXN`** (ya ejercidos), quedando **`$700.00 MXN`** pendientes sobre el proyecto web de `$6,000.00 MXN`.
  - En su nota de voz del domingo **`29/Nov/2026` (`23:07 hrs`)**, Alma explicó que atraviesa apuro económico (*"estoy pasando un poquito economía difícil... ¿por qué crees que me he atrasado un poquito en darte abonos también a ti? ... en la semana este también te voy a transferir otro poquito, dame chance"*).
- **Acuerdo de Iguala Mensual (`$1,500.00 MXN/mes`) y Cláusula de Cobro (Día 5 vs. Fecha de Inicio):**
  - Alma propuso y Rogerman aceptó el Plan Base de **`$1,500.00 MXN/mes`** (mantenimiento 3 portales, Alma IA, actualizaciones y SEO/GEO; sin pauta ni video pagado).
  - Según [Cotizacion_MeraKirai_HnaAlma_v3.html](file:///home/rogerman/Downloads/Cotizacion_MeraKirai_HnaAlma_v3.html#L490-L491), la mensualidad se paga por adelantado **a más tardar el día 5**, pero **la primera mensualidad inicia únicamente cuando el cliente confirme, tras concluir los ajustes iniciales de la plataforma y quedar lista la etapa de promoción** (aún pendientes: Paquete de Novia, promos de diciembre, Facebook comercial en "Nina" y definición de Acapulco/Chignahuapan). No exige cobro automático el `5/Dic` mientras no acuerden fecha formal de arranque.
- **Tienda e Insumos (`tienda.html`):** Alma confirmó que **NO deben mostrarse precios públicos** en las líneas de productos (Lendan, Avyna, Veruska, etc.) y enviará material publicitario adicional.
- **Diseño de Flyers y Red de Referidos:** Alma conservará a **Giovanni** para el diseño mensual de promociones (solicitándole incluir URL/QR pequeño del sitio) y lo presentará como posible intermediario/comisionista para referir sitios web de Rogerman.
- **Asistente IA de Escritorio ("Nina" / Meta Muse):** Instalada en Windows bajo Gmail **`almaluis.sur`** + **Google Calendar** (avisos urgentes únicamente en la mañana). *Pendiente:* Vincular la página de **Facebook del salón** cuando Alma recupere sus credenciales.
- **Salidas de Diciembre 2026 en Definición:**
  - **Chignahuapan + Aguas Termales:** Tentativo 2ª semana de diciembre (miércoles o jueves; consultar tarifa de grupo en termales).
  - **Acapulco Fin de Año:** Salida miércoles `30/Dic` por la noche $\to$ `31/Dic`, `1/Ene` y `2/Ene` (`3` noches, apartado fijado en **`$500.00 MXN`**; buscar alternativa de casa disponible y sondear viabilidad de Navidad `24–26/Dic`).
- **Pendiente de Estética:** Alma enviará la hoja de desglose de **Paquete de Novia** (formato similar a XV Años).

---

### 32. Ajustes Aplicados 04/Dic/2026 — Promos Diciembre, Novia `$5,200`, Revistas Dic/Ene y Acapulco `$500`
- **Estética (`estetica.html`):** Promos de noviembre sustituidas por las 4 promos navideñas (vigencia 31/Dic/2026): Ondas + Maquillaje `$800`, Pedicure SPA + Gelish `$500`, Facial + Corte + Moldeado/Planchado `$650`, Balayage desde `$2,000` + corte gratis. Imágenes en `img/salon/promos_dic_2026/`.
- **Carrusel:** retirados 3 flyers vencidos (`promo_servicios_alma.jpg` "JULIO", `promo_ysidi_color.jpg`, `thumb_paquetes_alma.jpg`); se agregaron 3 flyers de diciembre.
- **Paquete de Novia:** `$5,000` → `$5,200` con 10 conceptos y "servicio a domicilio (costo extra)" (HTML, JSON-LD, FAQ y prompt de Alma IA). **XV Años:** se agregó peinado a elegir y domicilio costo extra.
- **No se subió** el flyer de la Hermana Lulú (decisión de Rogerman).
- **Acapulco y Chignahuapan:** siguen activos. Acapulco: apartado `$500 MXN`, hotel sencillo o casa/departamento, fecha por confirmar tras sondeo del domingo (posible inicio de enero).
- **Revistas:** `Catalogo_Editorial_La_Ruta_Del_Aguila_2026.pdf` (Diciembre, actualizada) y nueva `Catalogo_Editorial_Enero_2027.pdf` (incluye Estética con paquetes permanentes Novia/XV, corte gratis y bono 10%).
- **4 Hojas Manuscritas Verificadas al 100%:** `IMG-20261024-WA0000.jpg` y `IMG-20261024-WA0001.jpg` (menú completo de 19 servicios), `IMG-20261125-WA0005.jpg` (XV Años `$4,000 / $3,000` + domicilio extra) y `IMG-20261125-WA0008.jpg` (Novia `$5,200` + domicilio extra). Todo cuadrado contra `estetica.html`, JSON-LD y `worker_alma_ai.js`.
- **✅ Worker `alma-ai-assistant` Desplegado y Verificado en Vivo (`04/Dic/2026 20:46 CST`):** Subido `scripts/worker_alma_ai.js` vía `firefox-session-bridge` preservando bindings (`AI`, `KV_DATA`, `SEND_EMAIL`), purgada la caché de `mera-kirai.com` (`HTTP 200`) y probados ambos modos (`estetica` y `viajes`) en `https://mera-kirai.com/api/chat`.
- **Pendiente:** promos de enero de Alma (finales de dic / inicios de ene) → actualizar `estetica.html`, revista de enero y prompt de la IA.


### §33. Actualización 18 Dic 2026 — Videos Diciembre Estética + Prioridad Atlixco Villa Iluminada (25 Dic)
- **Estética (`estetica.html`):** Integrados los 2 reels verticales (`9:16`) de promociones diciembre 2026 en `#paquetes-promocionales` mediante reproductor con selector de pestañas (`#promo-video-showcase`) + botones `"Ver Video Promo"` dentro de las tarjetas Promoción 3 y Promoción 4, respetando relación `9:16` (`object-fit: contain`) para no recortar textos en móvil ni escritorio:
  - `video/salon/promo_dic_balayage_2000.mp4` (`4.7 MB`, `720x1280`, `-movflags +faststart`)
  - `video/salon/promo_dic_facial_650.mp4` (`5.3 MB`, recomprimido con `ffmpeg` CRF 24 `720x1280` desde `38.6 MB`)
- **Viaje Prioritario #1 (`index.html`, `viajes/atlixco-villa-iluminada.html`, `destinos_data.js`, `build_master_catalog.py`, `sectur_737_catalog.js`, `Catalogo_Editorial_La_Ruta_Del_Aguila_2026.pdf`, `llms.txt`, `sitemap.xml`, `ALMA_SALES_BRAIN.md`, `scripts/worker_alma_ai.js`):**
  - Nueva salida estelar en primer plano: **Atlixco Villa Iluminada + Visita a Invernadero** (**25 Dic 2026**, **$400 MXN viaje redondo**, salida **11:00 a.m.** / regreso **11:00 p.m.**, cupo limitado, aparta por WhatsApp / Pre-venta $200). Imagen editorial generada en `img/atlixco_villa_iluminada.jpg`.
  - Chignahuapan & Zacatlán y Acapulco Fin de Año permanecen activos como salidas secundarias debajo de Atlixco.
  - Corregido en `llms.txt`: Paquete Novia `$5,000` -> `$5,200 MXN`.
- **Pendiente respuesta de Alma (puntos enviados por Roger):**
  1. Confirmar si acepta mantener promo Facial `$650` en video pese al typo `"hidrtatación"` incrustado en el clip original.
  2. Confirmar si `$400 MXN` en Atlixco es solo transporte redondo + traslado al invernadero (sin entradas de paga adicionales) y tarifa niños/menores.
  3. Confirmar si se requiere anticipo/apartado `$200 MXN` o pago completo al apartar por WhatsApp y si continúa habilitado el bono cruzado del `10%` de Estética para Atlixco.
- **Confirmaciones recibidas de Alma (18 Dic 21:41):**
  - Punto de abordaje Atlixco 25 Dic: **Av. Circunvalación y 24 Sur, Jardines de San Manuel**.
  - Unidad: **Camioneta Van para 15 pasajeros** (`img/camioneta_van_15pax.jpg` retocada sin rótulos ni placas de terceros).
  - Alcance `$400 MXN`: **solo transporte redondo**, hacia invernadero y **recorrido iluminado público gratuito**.
- **Ajuste tarifa Atlixco 25 Dic (19 Dic 09:21):** Actualizado a **`$450 MXN`** solo transporte redondo en portada, Hero, slider, modal, guía, catálogo JS, revista PDF, `llms.txt`, `ALMA_SALES_BRAIN.md` y Worker `alma-ai-assistant`.

---

### §34. Actualización 25 Dic 2026 — Nuevos QRs de Salón (`QR_05` SPEI/CLABE y `QR_06` Reseñas Google Maps) + Modal 1-Clic en `estetica.html`
- **Modal Transferencia SPEI (`estetica.html#pago-spei`):** Añadido modal `#speiModal` activable al instante desde `https://estetica.mera-kirai.com/#pago-spei` (o botón **Transferencia SPEI / Copiar CLABE** en Ubicación y menú móvil) con datos oficiales (**Banco Azteca**, Beneficiario **Alma Luis**, CLABE **`127180012120460272`**), botón de copiado en 1 clic (`copySalonClabe`) y envío directo de comprobante por WhatsApp (`222 801 6244`). Preserva `#hash`/`?query` en `history.replaceState` para el subdominio `estetica.mera-kirai.com`.
- **Enlace Permanente de Reseñas en Google Maps (`Estudio de Belleza Imagen y Estilo`):** Resuelto el enlace `https://maps.app.goo.gl/kkgLpFe2aLPMexuu9` (`0x85cfbf71a2bc9153:0x95ed36324976cbaf`, KG `/g/11lmcv1694`) hasta su `Place ID` oficial **`ChIJU5G8onG_z4URr8t2STI27ZU`**, generando la ruta directa de calificación **`https://search.google.com/local/writereview?placeid=ChIJU5G8onG_z4URr8t2STI27ZU`** (permanece válida aunque actualicen el nombre comercial para incluir `"Alma"`).
- **Script Reproducible (`scripts/generate_salon_qrs.py`) y Entregables en `qrs_salon/` (A5 + PNG `1680×2382` + Planilla Carta 2×2):**
  - `QR_05_Pago_SPEI_CLABE.pdf` / `.png`
  - `QR_06_Resenas_Google_Maps.pdf` / `.png`
  - `01_Planilla_Impresion_CLABE_y_Maps.pdf` / `_preview.png` (2 copias de cada uno listas para imprimir y recortar).
- **Nota sobre `.gitignore`:** Se mantiene `qrs_salon/` ignorado en `.gitignore` para no subir PDFs/PNGs pesados al hosting estático de GitHub Pages, dejando versionado el script generador en `scripts/generate_salon_qrs.py`.
