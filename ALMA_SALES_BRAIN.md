# 🧠 Manual de Entrenamiento Comercial y Base de Conocimiento de Alma IA (`ALMA_SALES_BRAIN.md`)

> **Propósito:** Este documento define las reglas comerciales, psicología de cierre, manejo de artistas virales/nuevos, integración con la base de datos de destinos/cartelera y manejo de objeciones del agente de ventas **Alma IA** (`@cf/meta/llama-3.3-70b-instruct-fp8-fast` en `https://mera-kirai.com/api/chat`).
> Cualquier ajuste o nueva regla que agregues aquí se sincroniza con el Worker en la nube para perfeccionar el comportamiento del asistente.

---

## 1. Arquitectura de Conocimiento en 3 Capas (Cómo sabe Alma IA qué responder)

1. **Capa 1: Inyección Dinámica de Base de Datos y RAG Multi-Turno (Tiempo Real):**
   - Cada vez que un cliente escribe en el chat, `js/app_interactive.js` analiza los últimos turnos + destino activo sobre los **1,046 registros enriquecidos** de `js/sectur_737_catalog.js` y `js/destinos_data.js` (`gastronomy`, `attractions`, `price_ref`, fechas vigentes).
   - Los carruseles de inicio muestran cartelera vigente (`>= HOY`) ordenada en tiempo real por popularidad (`/api/popular` + `/api/telemetry` en Cloudflare KV).

2. **Capa 2: Tres Modos Comerciales + Cierre Estructurado (`[LEAD_CARD]` + KV + Email):**
   - El Worker `alma-ai-assistant` (`/api/chat`) atiende en 3 modos (`viajes`, `estetica`, `tienda`) con matriz oficial inmutable anti-alucinación de precios.
   - Al reunir datos clave, emite un bloque `[LEAD_CARD]` que el widget unificado (`js/alma_ai_widget.js`) renderiza en tarjeta con botón 1-toque a WhatsApp (`522228016244`), guardando respaldo en **Cloudflare KV** y enviando aviso por correo a Alma.

3. **Capa 3: Psicología Comercial y Cierre Consultivo:**
   - Tono cálido, cercano y vendedor desde **Jardines de San Manuel, Puebla** (`Calle Río Nexapa #6101`), cerrando siempre con una pregunta accionable.

---

## 2. Reglas de Cotización y Tarifas Oficiales

| Modalidad | Capacidad / Confirmación | Tarifa Base | Regla de Pre-venta |
| :--- | :--- | :--- | :--- |
| **Salidas Aseguradas Fin de Año 2026** (*Acapulco Fin de Año* / *Chignahuapan & Zacatlán*) | Acapulco: Autobús 40–45 pax o Camioneta 12–15 pax<br>Chignahuapan: Ertiga / Van | Acapulco: **Ref. $980 MXN solo transporte fin de semana**; Fin de Año (30 dic o inicios de enero, por confirmar con sondeo del grupo) y paquetes con hotel sencillo o casa/departamento se cotizan con Alma.<br>Chignahuapan & Zacatlán: **Desde $650 MXN** (+ opción Aguas Termales por confirmar) | Chignahuapan: **$200 MXN** en Pre-venta.<br>Acapulco Fin de Año: **apartado $500 MXN**; tarifa cerrada según hotel o casa y transporte, cotizada con Alma. |
| **Conciertos y Eventos CDMX** (Ida y vuelta el mismo día) | Suzuki Ertiga VIP o Van | **$499 – $750 MXN** redondo solo transporte | Pre-venta con **$200 MXN** (100% reembolsable si no se reúne cupo 48h antes). |
| **Excursiones Nacionales Cortas** | Ertiga VIP o Van | Tolantongo **$790**, Cuetzalan **$820**, Querétaro **$890**, Taxco/Cacahuamilpa **$1,160**, Huasca **$790**, Orizaba **$780** | Pre-venta con **$200 MXN**. |
| **Estudio de Belleza Imagen y Estilo "Alma"** | Cita previa + promociones navideñas de diciembre (vigentes al 31 dic) | Promos Dic: **Ondas sueltas + Maquillaje Social $800**, **Pedicure SPA + Gelish manos y pies $500**, **Facial hidratación + Corte + Moldeado/Planchado express $650**, **Balayage desde $2,000 + Corte GRATIS**. Permanentes: Novia **$5,200** (servicio a domicilio costo extra), XV Años: **$4,000** (c/prueba) / **$3,000** (sin prueba; domicilio costo extra). Corte gratis alumna Lun/Mié/Vie 4–5 PM: **corte únicamente** | Cita directa por WhatsApp (`222 801 6244`). |

---

## 3. Manejo de Objeciones y Candados Estrictos

- **Candado Anti-Alucinación (Acapulco Fin de Año):** Nunca prometer hotel incluido por `$980 MXN`; `$980` es solo transporte base de fin de semana. Para Fin de Año con hospedaje o autobús/camioneta, calificar personas y fechas y enviar ficha a Alma.
- **Candado Corte Sin Costo (Estética):** Aclarar siempre que es supervisado por Alma Lun/Mié/Vie de 4:00 a 5:00 PM e **incluye únicamente el corte** (sin lavado, secado ni tinte), ofreciendo upsell opcional.
- **Candado Beneficio 10% del Salón:** Nunca revelar códigos promocionales por texto en el chat público; explicar que se entrega personalmente en el salón al realizarse Diseño de Color, Alisados, Faciales, XV Años o Novia.



## Actualización Salida Prioritaria & Reels (18 Dic 2026)
- **Prioridad #1 de Diciembre (Viajes):** **Atlixco Villa Iluminada + Visita a Invernadero** — **25 de Diciembre de 2026**, **$400 MXN** viaje redondo por persona saliendo de San Manuel (`11:00 a.m.` salida — `11:00 p.m.` regreso). Cupo limitado; aparta por WhatsApp (`222 801 6244`) o Pre-venta `$200 MXN`. *(Chignahuapan y Acapulco pasan a salidas secundarias de temporada).*
- **Videos Promocionales Estética (Diciembre al 31 Dic 2026):** Integrados en `estetica.html` en formato vertical `9:16` optimizado (`promo_dic_balayage_2000.mp4` 4.7 MB + `promo_dic_facial_650.mp4` 5.3 MB).
- **Confirmación de Hermana Alma (18 Dic 2026 21:41):**
  - Punto de salida Atlixco 25 Dic: **Av. Circunvalación y 24 Sur, San Manuel** (11:00 a.m. – 11:00 p.m.).
  - Unidad: **Camioneta van para 15 pasajeros** (`img/camioneta_van_15pax.jpg`, foto retocada sin rótulos ajenos).
  - Alcance: `$400 MXN` cubre **únicamente el transporte redondo**; el recorrido iluminado por Atlixco es **público gratuito**.
- **Ajuste tarifa Atlixco 25 Dic (19 Dic 09:21):** Por solicitud de Hermana Alma en WhatsApp, actualizado de `$400` a **`$450 MXN`** solo transporte redondo en todo el ecosistema (`index.html`, guía dedicada, `destinos_data.js`, `build_master_catalog.py`, revista PDF, `llms.txt`, `ALMA_SALES_BRAIN.md`, Worker `worker_alma_ai.js`).
