#!/usr/bin/env python3
"""
Generador de displays QR imprimibles para Estudio de Belleza Imagen y Estilo "Alma"
y Viajes La Ruta del Águila (mera-kirai.com).

Replica exactamente la estética de QR_01..QR_04:
- Tamaño individual: A5 vertical (148mm x 210mm -> PDF 420x595.92 pts + PNG 1680x2382 px)
- Planilla de impresión: Hoja Carta (612x792 pts) 2x2 con guías punteadas de corte
- Paleta: Púrpura imperial (#1f0838 -> #452566) + dorado champán (#fde047 / #d4af37)
- Tipografía: Playfair Display + Plus Jakarta Sans
- QR vectorial SVG con corrección nivel H, módulos redondeados en degradado morado y badge central.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = BASE_DIR / "qrs_salon"
HTML_TMP_DIR = OUT_DIR / "_html_tmp"
QR_NODE_MOD = Path("/media/rogerman/14befb81-4210-4134-a9a0-0ee76166e483/whatsapp-bridge/node_modules/qrcode")

CARDS = [
    {
        "slug": "QR_05_Pago_SPEI_CLABE",
        "title": "Transferencia SPEI",
        "eyebrow": "PAGO DIRECTO • TRANSFERENCIA SPEI",
        "script_sub": 'Estudio "Alma" • Ruta del Águila',
        "headline": "Transferencia SPEI",
        "subline": "Banco Azteca • Beneficiario: Alma Luis",
        "url": "https://estetica.mera-kirai.com/#pago-spei",
        "badge": "SPEI",
        "pill": (
            '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#fde047" '
            'stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0">'
            '<path d="M3 10h18M5 10v8M9 10v8M15 10v8M19 10v8M2 20h20M12 3l9 5H3l9-5z"/></svg>'
            "<span>SPEI • CLABE: 127180012120460272</span>"
        ),
        "cta_title": "Copia la CLABE en un solo toque",
        "cta_desc": (
            "Escanea para copiar los 18 dígitos al instante, o realiza tu transferencia "
            "directa y envíanos tu comprobante por WhatsApp."
        ),
        "footer_left": "CLABE 127180012120460272",
        "footer_right": "San Manuel, Puebla",
        "variant": "spei",
    },
    {
        "slug": "QR_06_Resenas_Google_Maps",
        "title": "Déjanos tu Reseña",
        "eyebrow": "TU OPINIÓN NOS IMPULSA • GOOGLE MAPS",
        "script_sub": 'Estudio "Alma"',
        "headline": "Déjanos tu Reseña",
        "subline": "Calle Río Nexapa #6101 • San Manuel, Puebla",
        "url": "https://search.google.com/local/writereview?placeid=ChIJU5G8onG_z4URr8t2STI27ZU",
        "badge": "MAPS",
        "pill": "⭐ GOOGLE MAPS • CALIFÍCANOS",
        "cta_title": "¿Te encantó tu visita con nosotros?",
        "cta_desc": (
            "Escanea el código para dejarnos tu calificación y comentario en Google Maps. "
            "¡Nos ayudas muchísimo!"
        ),
        "footer_left": "Google Maps • Estudio Alma",
        "footer_right": "San Manuel, Puebla",
        "variant": "maps",
    },
]


def generate_qr_matrix(text: str) -> list[list[int]]:
    """Usa el paquete node qrcode instalado en whatsapp-bridge para obtener la matriz ECC-H."""
    node_script = (
        f"const QR = require({json.dumps(str(QR_NODE_MOD))});"
        f"const q = QR.create({json.dumps(text)}, {{ errorCorrectionLevel: 'H' }});"
        "const size = q.modules.size;"
        "const out = [];"
        "for (let r = 0; r < size; r++) {"
        "  const row = [];"
        "  for (let c = 0; c < size; c++) row.push(q.modules.get(r, c) ? 1 : 0);"
        "  out.push(row);"
        "}"
        "console.log(JSON.stringify(out));"
    )
    res = subprocess.run(["node", "-e", node_script], capture_output=True, text=True, check=True)
    return json.loads(res.stdout.strip())


def build_qr_svg(url: str, badge_text: str, uid: str) -> str:
    """Construye el SVG del QR con esquinas redondeadas, degradado morado y pastilla central."""
    mat = generate_qr_matrix(url)
    n = len(mat)
    quiet = 2
    mod = 10
    total = (n + quiet * 2) * mod

    def is_finder(r: int, c: int) -> bool:
        return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)

    # Zona central libre para la pastilla del badge (ECC-H soporta hasta 30% de área cubierta; ~10% es muy seguro)
    badge_w_mods = max(7, len(badge_text) * 2 + 1)
    if badge_w_mods % 2 != n % 2:
        badge_w_mods += 1
    badge_h_mods = 5
    r_mid = n / 2.0
    c_mid = n / 2.0
    r0 = r_mid - badge_h_mods / 2.0
    r1 = r_mid + badge_h_mods / 2.0
    c0 = c_mid - badge_w_mods / 2.0
    c1 = c_mid + badge_w_mods / 2.0

    def in_badge_zone(r: int, c: int) -> bool:
        return (r0 - 0.35) <= (r + 0.5) <= (r1 + 0.35) and (c0 - 0.35) <= (c + 0.5) <= (c1 + 0.35)

    dots = []
    for r in range(n):
        for c in range(n):
            if mat[r][c] != 1 or is_finder(r, c) or in_badge_zone(r, c):
                continue
            x = (c + quiet) * mod + 0.7
            y = (r + quiet) * mod + 0.7
            s = mod - 1.4
            dots.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" rx="2.6"/>')

    finders = []
    for fr, fc in ((0, 0), (0, n - 7), (n - 7, 0)):
        fx = (fc + quiet) * mod
        fy = (fr + quiet) * mod
        finders.append(
            f'<rect x="{fx}" y="{fy}" width="{7*mod}" height="{7*mod}" rx="{mod*1.35:.1f}" fill="#2e1065"/>'
            f'<rect x="{fx+mod}" y="{fy+mod}" width="{5*mod}" height="{5*mod}" rx="{mod*0.95:.1f}" fill="#ffffff"/>'
            f'<rect x="{fx+2*mod}" y="{fy+2*mod}" width="{3*mod}" height="{3*mod}" rx="{mod*0.6:.1f}" fill="url(#qrGrad_{uid})"/>'
        )

    bx = (c0 + quiet) * mod
    by = (r0 + quiet) * mod
    bw = badge_w_mods * mod
    bh = badge_h_mods * mod
    font_size = bh * 0.48

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total} {total}" width="100%" height="100%">
  <defs>
    <linearGradient id="qrGrad_{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2e1065"/>
      <stop offset="55%" stop-color="#451a8a"/>
      <stop offset="100%" stop-color="#6d28d9"/>
    </linearGradient>
  </defs>
  <rect width="{total}" height="{total}" fill="#ffffff" rx="16"/>
  <g fill="url(#qrGrad_{uid})">
    {''.join(dots)}
  </g>
  {''.join(finders)}
  <rect x="{bx-4:.1f}" y="{by-4:.1f}" width="{bw+8:.1f}" height="{bh+8:.1f}" rx="12" fill="#ffffff"/>
  <rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="9" fill="#2e1065" stroke="#d4af37" stroke-width="2.2"/>
  <text x="{bx + bw/2:.1f}" y="{by + bh*0.66:.1f}" text-anchor="middle" fill="#fde047"
        font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="800"
        font-size="{font_size:.1f}" letter-spacing="1.2">{badge_text}</text>
</svg>"""


CARD_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

.qr-card {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
  text-align: center;
  color: #ffffff;
  font-family: 'Plus Jakarta Sans', 'DejaVu Sans', sans-serif;
  background:
    radial-gradient(circle at 78% 18%, rgba(126, 34, 206, 0.58) 0%, rgba(126, 34, 206, 0) 48%),
    radial-gradient(circle at 18% 84%, rgba(109, 40, 217, 0.42) 0%, rgba(109, 40, 217, 0) 45%),
    linear-gradient(155deg, #452566 0%, #380e4f 45%, #1f0838 100%);
  padding: 36px 34px 28px;
}

.qr-card::before {
  content: "";
  position: absolute;
  inset: 14px;
  border: 1.3px solid rgba(212, 175, 55, 0.58);
  border-radius: 18px;
  pointer-events: none;
}

.qr-card::after {
  content: "";
  position: absolute;
  inset: 19px;
  border: 0.7px solid rgba(253, 224, 71, 0.24);
  border-radius: 14px;
  pointer-events: none;
}

.header-block {
  position: relative;
  z-index: 2;
  width: 100%;
}

.eyebrow {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2.3px;
  text-transform: uppercase;
  color: rgba(255, 255, 255, 0.92);
  margin-bottom: 8px;
}

.script-row {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  margin-bottom: 4px;
}

.script-line {
  height: 1px;
  width: 56px;
  background: linear-gradient(90deg, transparent, rgba(253, 224, 71, 0.85), transparent);
}

.script-sub {
  font-family: 'Playfair Display', Georgia, serif;
  font-style: italic;
  font-weight: 600;
  font-size: 15px;
  color: #fde047;
  letter-spacing: 0.3px;
}

.headline {
  font-family: 'Playfair Display', Georgia, serif;
  font-weight: 700;
  font-size: 38px;
  line-height: 1.08;
  color: #ffffff;
  margin-bottom: 6px;
}

.headline-gold {
  color: #fde047;
}

.subline {
  font-size: 12.5px;
  font-weight: 500;
  color: rgba(243, 232, 255, 0.88);
}

.center-block {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 14px;
}

.qr-frame {
  width: 266px;
  height: 266px;
  padding: 13px;
  border-radius: 30px;
  background: #f8f5fb;
  box-shadow:
    0 18px 40px rgba(10, 2, 22, 0.55),
    0 0 0 5px rgba(248, 245, 251, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
}

.qr-inner {
  width: 100%;
  height: 100%;
  background: #ffffff;
  border-radius: 20px;
  padding: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.pill-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 8px 18px;
  border-radius: 999px;
  background: linear-gradient(135deg, #7420bd 0%, #9548da 100%);
  border: 1.2px solid rgba(253, 224, 71, 0.72);
  color: #ffffff;
  font-size: 10.5px;
  font-weight: 800;
  letter-spacing: 1.45px;
  text-transform: uppercase;
  box-shadow: 0 8px 20px rgba(15, 4, 30, 0.4);
}

.footer-block {
  position: relative;
  z-index: 2;
  width: 100%;
}

.cta-title {
  font-family: 'Playfair Display', Georgia, serif;
  font-weight: 700;
  font-size: 20.5px;
  line-height: 1.2;
  color: #ffffff;
  margin-bottom: 6px;
}

.cta-desc {
  font-size: 11.4px;
  line-height: 1.48;
  color: rgba(243, 232, 255, 0.88);
  max-width: 390px;
  margin: 0 auto 14px;
}

.bottom-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 10px;
  border-top: 1px solid rgba(255, 255, 255, 0.16);
  font-size: 11.2px;
  font-weight: 700;
}

.bottom-left {
  color: #fde047;
}

.bottom-right {
  color: rgba(243, 232, 255, 0.82);
  font-weight: 600;
}
"""


def render_card_inner(card: dict, uid: str) -> str:
    qr_svg = build_qr_svg(card["url"], card["badge"], uid)
    # Resaltar la segunda palabra clave en dorado suave para armonía visual
    if card["variant"] == "spei":
        headline_html = 'Transferencia <span class="headline-gold">SPEI</span>'
    else:
        headline_html = 'Déjanos tu <span class="headline-gold">Reseña</span>'
    return f"""
    <div class="qr-card">
      <div class="header-block">
        <div class="eyebrow">{card['eyebrow']}</div>
        <div class="script-row">
          <div class="script-line"></div>
          <div class="script-sub">{card['script_sub']}</div>
          <div class="script-line"></div>
        </div>
        <h1 class="headline">{headline_html}</h1>
        <div class="subline">{card['subline']}</div>
      </div>

      <div class="center-block">
        <div class="qr-frame">
          <div class="qr-inner">
            {qr_svg}
          </div>
        </div>
        <div class="pill-badge">{card['pill']}</div>
      </div>

      <div class="footer-block">
        <div class="cta-title">{card['cta_title']}</div>
        <p class="cta-desc">{card['cta_desc']}</p>
        <div class="bottom-bar">
          <span class="bottom-left">{card['footer_left']}</span>
          <span class="bottom-right">{card['footer_right']}</span>
        </div>
      </div>
    </div>
    """


def build_single_html(card: dict) -> str:
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>{card['slug']}</title>
<style>
{CARD_CSS}
@page {{
  size: 148mm 210mm;
  margin: 0;
}}
html, body {{
  width: 148mm;
  height: 210mm;
  background: #1f0838;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}}
</style>
</head>
<body>
{render_card_inner(card, card['slug'])}
</body>
</html>"""


def build_sheet_html(cards: list[dict]) -> str:
    # Hoja Carta 2x2: 2 copias de CLABE SPEI (izq) y 2 copias de Reseñas Google Maps (der)
    grid_cards = [cards[0], cards[1], cards[0], cards[1]]
    cells = []
    for idx, c in enumerate(grid_cards):
        cells.append(f'<div class="sheet-cell">{render_card_inner(c, f"sheet_{idx}")}</div>')

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Planilla 4 Displays QR - CLABE SPEI y Google Maps - Estudio Alma</title>
<style>
{CARD_CSS}
@page {{
  size: letter;
  margin: 0;
}}
html, body {{
  width: 215.9mm;
  height: 279.4mm;
  background: #ffffff;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}}
.sheet-grid {{
  width: 100%;
  height: 100%;
  padding: 7mm;
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr 1fr;
  gap: 6mm;
  background: #ffffff;
}}
.sheet-cell {{
  border-radius: 14px;
  overflow: hidden;
  border: 1.5px dashed rgba(31, 8, 56, 0.45);
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
}}
.sheet-cell .qr-card {{
  padding: 20px 18px 15px;
}}
.sheet-cell .qr-card::before {{
  inset: 8px;
  border-radius: 12px;
}}
.sheet-cell .qr-card::after {{
  inset: 11px;
  border-radius: 9px;
}}
.sheet-cell .eyebrow {{
  font-size: 7.5px;
  letter-spacing: 1.5px;
  margin-bottom: 5px;
}}
.sheet-cell .script-sub {{
  font-size: 10.5px;
}}
.sheet-cell .script-line {{
  width: 34px;
}}
.sheet-cell .headline {{
  font-size: 24px;
  margin-bottom: 3px;
}}
.sheet-cell .subline {{
  font-size: 8.6px;
}}
.sheet-cell .center-block {{
  gap: 9px;
}}
.sheet-cell .qr-frame {{
  width: 170px;
  height: 170px;
  padding: 8px;
  border-radius: 20px;
}}
.sheet-cell .qr-inner {{
  border-radius: 14px;
  padding: 5px;
}}
.sheet-cell .pill-badge {{
  padding: 5px 12px;
  font-size: 7.4px;
  letter-spacing: 1px;
}}
.sheet-cell .cta-title {{
  font-size: 13.5px;
  margin-bottom: 3px;
}}
.sheet-cell .cta-desc {{
  font-size: 7.9px;
  margin-bottom: 8px;
  max-width: 260px;
}}
.sheet-cell .bottom-bar {{
  padding-top: 6px;
  font-size: 7.6px;
}}
</style>
</head>
<body>
<div class="sheet-grid">
  {''.join(cells)}
</div>
</body>
</html>"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    HTML_TMP_DIR.mkdir(parents=True, exist_ok=True)

    for c in CARDS:
        html_path = HTML_TMP_DIR / f"{c['slug']}.html"
        html_path.write_text(build_single_html(c), encoding="utf-8")
        print(f"HTML escrito: {html_path}")

    sheet_html = HTML_TMP_DIR / "01_Planilla_Impresion_CLABE_y_Maps.html"
    sheet_html.write_text(build_sheet_html(CARDS), encoding="utf-8")
    print(f"HTML planilla escrito: {sheet_html}")


if __name__ == "__main__":
    main()
