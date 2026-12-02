"""
Generador de Arte Vectorial para la Portada (.vsg / .svg)
Ilustración: Cyberpunk / High-Tech Fraud Shield, Cyber Card, Neural Nodes & Transaction Waveform
Paleta de colores: #060814 (Navy Black), #00F2FE (Cyan), #7928CA (Electric Purple), #FF0080 (Magenta)
"""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(exist_ok=True, parents=True)

def generate_cover_svg():
    svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 700" width="100%" height="100%">
  <defs>
    <!-- Filtros de Glow Neón -->
    <filter id="glow-cyan" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="6" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <filter id="glow-magenta" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="8" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <filter id="glow-purple" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="7" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <!-- Gradientes Neón -->
    <linearGradient id="grad-shield" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00f2fe" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#7928ca" stop-opacity="0.8" />
      <stop offset="100%" stop-color="#ff0080" stop-opacity="0.95" />
    </linearGradient>

    <linearGradient id="grad-card" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0f172a" stop-opacity="0.95" />
      <stop offset="40%" stop-color="#1e1b4b" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#060814" stop-opacity="0.98" />
    </linearGradient>

    <linearGradient id="grad-card-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00f2fe" />
      <stop offset="35%" stop-color="#7928ca" />
      <stop offset="70%" stop-color="#ff0080" />
      <stop offset="100%" stop-color="#00f2fe" />
    </linearGradient>

    <linearGradient id="grad-chip" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffd700" />
      <stop offset="50%" stop-color="#ffaa00" />
      <stop offset="100%" stop-color="#b8860b" />
    </linearGradient>

    <linearGradient id="grad-grid" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7928ca" stop-opacity="0" />
      <stop offset="60%" stop-color="#00f2fe" stop-opacity="0.4" />
      <stop offset="100%" stop-color="#ff0080" stop-opacity="0.8" />
    </linearGradient>
  </defs>

  <!-- Fondo Transparente/Oscuro Integrado -->
  <rect width="900" height="700" fill="none" />

  <!-- 1. Plano de Cuadrícula en Perspectiva (Cyber Floor) -->
  <g opacity="0.35">
    <!-- Líneas convergentes hacia el centro superior (450, 360) -->
    <line x1="450" y1="360" x2="-100" y2="700" stroke="#00f2fe" stroke-width="1.2" stroke-dasharray="4,4" />
    <line x1="450" y1="360" x2="60" y2="700" stroke="#00f2fe" stroke-width="1.2" stroke-dasharray="4,4" />
    <line x1="450" y1="360" x2="200" y2="700" stroke="#7928ca" stroke-width="1.5" />
    <line x1="450" y1="360" x2="330" y2="700" stroke="#7928ca" stroke-width="1.5" />
    <line x1="450" y1="360" x2="450" y2="700" stroke="#00f2fe" stroke-width="2" filter="url(#glow-cyan)" />
    <line x1="450" y1="360" x2="570" y2="700" stroke="#7928ca" stroke-width="1.5" />
    <line x1="450" y1="360" x2="700" y2="700" stroke="#7928ca" stroke-width="1.5" />
    <line x1="450" y1="360" x2="840" y2="700" stroke="#00f2fe" stroke-width="1.2" stroke-dasharray="4,4" />
    <line x1="450" y1="360" x2="1000" y2="700" stroke="#00f2fe" stroke-width="1.2" stroke-dasharray="4,4" />

    <!-- Líneas Horizontales espaciadas en perspectiva -->
    <line x1="380" y1="410" x2="520" y2="410" stroke="#7928ca" stroke-width="1" />
    <line x1="320" y1="460" x2="580" y2="460" stroke="#7928ca" stroke-width="1.2" />
    <line x1="240" y1="520" x2="660" y2="520" stroke="#00f2fe" stroke-width="1.4" opacity="0.6" />
    <line x1="140" y1="590" x2="760" y2="590" stroke="#00f2fe" stroke-width="1.6" filter="url(#glow-cyan)" />
    <line x1="0" y1="670" x2="900" y2="670" stroke="#ff0080" stroke-width="2" filter="url(#glow-magenta)" />
  </g>

  <!-- 2. Nodos de Red Neuronal y Grafo de Decisión Superior -->
  <g opacity="0.85">
    <!-- Conexiones sinápticas / ramas de árbol -->
    <path d="M 450,110 L 290,160 L 190,240" fill="none" stroke="#00f2fe" stroke-width="1.8" stroke-dasharray="5,3" filter="url(#glow-cyan)" />
    <path d="M 450,110 L 610,160 L 710,240" fill="none" stroke="#ff0080" stroke-width="1.8" stroke-dasharray="5,3" filter="url(#glow-magenta)" />
    <path d="M 290,160 L 370,250" fill="none" stroke="#7928ca" stroke-width="1.5" />
    <path d="M 610,160 L 530,250" fill="none" stroke="#7928ca" stroke-width="1.5" />
    
    <!-- Nodos neuronales pulsantes -->
    <circle cx="450" cy="110" r="10" fill="#00f2fe" filter="url(#glow-cyan)" />
    <circle cx="450" cy="110" r="4" fill="#ffffff" />
    
    <circle cx="290" cy="160" r="8" fill="#7928ca" filter="url(#glow-purple)" />
    <circle cx="290" cy="160" r="3" fill="#ffffff" />
    
    <circle cx="610" cy="160" r="8" fill="#ff0080" filter="url(#glow-magenta)" />
    <circle cx="610" cy="160" r="3" fill="#ffffff" />
    
    <circle cx="190" cy="240" r="6" fill="#00f2fe" filter="url(#glow-cyan)" />
    <circle cx="370" cy="250" r="6" fill="#8b5cf6" filter="url(#glow-purple)" />
    <circle cx="530" cy="250" r="6" fill="#ff0080" filter="url(#glow-magenta)" />
    <circle cx="710" cy="240" r="6" fill="#00f2fe" filter="url(#glow-cyan)" />

    <!-- Etiquetas flotantes de Reglas KDD -->
    <g transform="translate(140, 205)" opacity="0.9">
      <rect x="0" y="0" width="105" height="22" rx="4" fill="#0b1021" stroke="#00f2fe" stroke-width="1" />
      <text x="52" y="15" fill="#00f2fe" font-size="9" font-family="'Courier New', monospace" font-weight="bold" text-anchor="middle">RULE_R1: LIFT 16x</text>
    </g>

    <g transform="translate(650, 205)" opacity="0.9">
      <rect x="0" y="0" width="115" height="22" rx="4" fill="#0b1021" stroke="#ff0080" stroke-width="1" />
      <text x="57" y="15" fill="#ff0080" font-size="9" font-family="'Courier New', monospace" font-weight="bold" text-anchor="middle">ANOMALY: +3.75x</text>
    </g>
  </g>

  <!-- 3. Escudo Holográfico Central (Holo-Shield) -->
  <g transform="translate(450, 260)">
    <!-- Aura de fondo del escudo -->
    <path d="M 0,-100 Q 110,-95 140,-10 Q 150,90 0,160 Q -150,90 -140,-10 Q -110,-95 0,-100 Z"
          fill="none" stroke="url(#grad-shield)" stroke-width="4" filter="url(#glow-magenta)" opacity="0.8" />

    <path d="M 0,-85 Q 90,-80 115,-10 Q 120,70 0,135 Q -120,70 -115,-10 Q -90,-80 0,-85 Z"
          fill="#060814" fill-opacity="0.85" stroke="url(#grad-shield)" stroke-width="2" />

    <!-- Círculos concéntricos de escaneo biométrico/radar -->
    <circle cx="0" cy="20" r="75" fill="none" stroke="#7928ca" stroke-width="1" stroke-dasharray="6,4" opacity="0.5" />
    <circle cx="0" cy="20" r="50" fill="none" stroke="#00f2fe" stroke-width="1.2" stroke-dasharray="10,6" opacity="0.7" />
    <circle cx="0" cy="20" r="28" fill="none" stroke="#ff0080" stroke-width="1.5" opacity="0.8" />

    <!-- Candado / Emblema de Seguridad Neón -->
    <g transform="translate(-16, 2)" filter="url(#glow-cyan)">
      <!-- Arco del candado -->
      <path d="M 5,8 A 11,11 0 0,1 27,8 L 27,14 L 5,14 Z" fill="none" stroke="#00f2fe" stroke-width="3" />
      <!-- Cuerpo del candado -->
      <rect x="0" y="14" width="32" height="24" rx="4" fill="#0f172a" stroke="#00f2fe" stroke-width="2.5" />
      <!-- Ojo de la cerradura -->
      <circle cx="16" cy="23" r="3" fill="#ff0080" filter="url(#glow-magenta)" />
      <line x1="16" y1="25" x2="16" y2="30" stroke="#ff0080" stroke-width="2" />
    </g>
  </g>

  <!-- 4. Tarjeta Cyber Inteligente en Primer Plano (Perspectiva Isométrica Flotante) -->
  <g transform="translate(260, 360)">
    <!-- Sombra proyectada con brillo magenta/púrpura -->
    <rect x="15" y="18" width="380" height="215" rx="18" fill="#7928ca" opacity="0.3" filter="url(#glow-purple)" />

    <!-- Cuerpo de la Tarjeta -->
    <rect x="0" y="0" width="380" height="215" rx="16" fill="url(#grad-card)" stroke="url(#grad-card-border)" stroke-width="2.8" filter="url(#glow-cyan)" />

    <!-- Pistas de Circuito Integrado sobre la Tarjeta -->
    <path d="M 0,65 L 75,65 L 105,95 L 210,95" fill="none" stroke="#00f2fe" stroke-width="1.2" opacity="0.5" />
    <circle cx="210" cy="95" r="3" fill="#00f2fe" />
    <path d="M 0,140 L 50,140 L 80,110 L 150,110" fill="none" stroke="#ff0080" stroke-width="1.2" opacity="0.5" />
    <circle cx="150" cy="110" r="3" fill="#ff0080" />

    <!-- Chip EMV Inteligente Dorado/Neón -->
    <g transform="translate(35, 75)">
      <rect x="0" y="0" width="48" height="38" rx="5" fill="url(#grad-chip)" stroke="#ffffff" stroke-width="0.8" />
      <!-- Líneas de contacto del chip -->
      <line x1="0" y1="13" x2="48" y2="13" stroke="#8b5a00" stroke-width="1" />
      <line x1="0" y1="25" x2="48" y2="25" stroke="#8b5a00" stroke-width="1" />
      <line x1="16" y1="0" x2="16" y2="38" stroke="#8b5a00" stroke-width="1" />
      <line x1="32" y1="0" x2="32" y2="38" stroke="#8b5a00" stroke-width="1" />
    </g>

    <!-- Símbolo Contactless Neón -->
    <g transform="translate(100, 84)" stroke="#00f2fe" fill="none" stroke-width="2" filter="url(#glow-cyan)">
      <path d="M 0,4 A 12,12 0 0,1 0,22" />
      <path d="M 5,7 A 8,8 0 0,1 5,19" />
      <path d="M 10,10 A 4,4 0 0,1 10,16" />
    </g>

    <!-- Logo del Core de Inteligencia Artificial (Top Right) -->
    <text x="350" y="38" fill="#00f2fe" font-family="'Segoe UI', Roboto, sans-serif" font-weight="900" font-size="14" text-anchor="end" letter-spacing="2">KDD·AI</text>
    <text x="350" y="52" fill="#ff0080" font-family="'Segoe UI', Roboto, sans-serif" font-weight="700" font-size="8.5" text-anchor="end" letter-spacing="1">ONLINE ENGINE</text>

    <!-- Número de Tarjeta Tokenizado -->
    <text x="35" y="152" fill="#ffffff" font-family="'Courier New', monospace" font-size="19" font-weight="bold" letter-spacing="3.5">
      4152 •••• •••• 2026
    </text>

    <!-- Titular de la Tarjeta y Metadatos -->
    <text x="35" y="180" fill="#94a3b8" font-family="'Segoe UI', sans-serif" font-size="8.5" font-weight="600" letter-spacing="1">MODELO CAMPEÓN</text>
    <text x="35" y="196" fill="#00f2fe" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="bold" letter-spacing="1">RANDOM FOREST · SMOTE</text>

    <text x="260" y="180" fill="#94a3b8" font-family="'Segoe UI', sans-serif" font-size="8.5" font-weight="600" letter-spacing="1">VEREDICTO</text>
    <text x="260" y="196" fill="#10b981" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="bold" letter-spacing="1">REAL-TIME PROTECTED</text>
  </g>

  <!-- 5. Flujo de Ondas de Transacción / Señal Electro-Financiera (Anomaly Burst) -->
  <g transform="translate(0, 560)">
    <!-- Pulso basal normal (Cyan) -->
    <path d="M 0,30 L 160,30 L 180,18 L 195,42 L 210,30 L 340,30 L 360,15 L 375,45 L 390,30 L 480,30 
             L 505,-60 L 525,90 L 545,-40 L 565,60 L 585,30 L 740,30 L 755,20 L 770,38 L 785,30 L 900,30"
          fill="none" stroke="#00f2fe" stroke-width="2.5" filter="url(#glow-cyan)" opacity="0.9" />

    <!-- Resaltado de la Anomalía de Fraude (Pico magenta violento en x=505..585) -->
    <path d="M 480,30 L 505,-60 L 525,90 L 545,-40 L 565,60 L 585,30"
          fill="none" stroke="#ff0080" stroke-width="4.5" filter="url(#glow-magenta)" />

    <!-- Etiqueta Neón del Pico Anómalo -->
    <g transform="translate(535, -75)" filter="url(#glow-magenta)">
      <polygon points="0,0 120,0 110,22 -10,22" fill="#ff0080" />
      <text x="55" y="15" fill="#ffffff" font-family="'Segoe UI', sans-serif" font-size="9.5" font-weight="900" text-anchor="middle">ANOMALY DETECTED</text>
    </g>
  </g>

  <!-- 6. Partículas Flotantes de Datos / Cripto-Bytes -->
  <g opacity="0.75">
    <circle cx="120" cy="180" r="2.5" fill="#00f2fe" filter="url(#glow-cyan)" />
    <circle cx="160" cy="130" r="1.8" fill="#ffffff" />
    <circle cx="230" cy="90" r="3" fill="#ff0080" filter="url(#glow-magenta)" />
    <circle cx="340" cy="60" r="2" fill="#7928ca" filter="url(#glow-purple)" />
    <circle cx="680" cy="80" r="2.5" fill="#00f2fe" filter="url(#glow-cyan)" />
    <circle cx="780" cy="150" r="3" fill="#ff0080" filter="url(#glow-magenta)" />
    <circle cx="830" cy="220" r="2" fill="#00f2fe" filter="url(#glow-cyan)" />
    <circle cx="790" cy="380" r="2.5" fill="#7928ca" filter="url(#glow-purple)" />
    <circle cx="110" cy="480" r="2" fill="#ff0080" filter="url(#glow-magenta)" />
  </g>
</svg>
"""
    svg_path = RESULTS_DIR / "portada_cyber_fraude.svg"
    vsg_path = RESULTS_DIR / "portada_cyber_fraude.vsg"
    svg_path.write_text(svg_content, encoding="utf-8")
    vsg_path.write_text(svg_content, encoding="utf-8")
    print(f"Portada vectorial generada: {svg_path.name} y {vsg_path.name}")

if __name__ == "__main__":
    generate_cover_svg()
