"""Local SVG graphics and outline icons for FraudLens."""
from __future__ import annotations

import html
import re


def _compact_svg(svg: str) -> str:
    """Strip HTML comments, blank lines, and indentation so Markdown never parses SVG as code."""
    no_comments = re.sub(r"<!--.*?-->", "", svg, flags=re.DOTALL)
    lines = [line.strip() for line in no_comments.splitlines() if line.strip()]
    return " ".join(lines)


BRAND_SHIELD_SVG = _compact_svg("""
<svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<defs>
<linearGradient id="fl-shield-fill" x1="4" y1="3" x2="24" y2="25" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#50EDB2" stop-opacity="0.34"/>
<stop offset="100%" stop-color="#199B6D" stop-opacity="0.14"/>
</linearGradient>
</defs>
<path d="M14 2.5L4.5 6.4V13.4C4.5 19.3 8.55 24.75 14 26C19.45 24.75 23.5 19.3 23.5 13.4V6.4L14 2.5Z" fill="url(#fl-shield-fill)" stroke="#50EDB2" stroke-width="2" stroke-linejoin="round"/>
<path d="M10.2 14.2L12.8 16.8L18.1 11.4" stroke="#50EDB2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
""")

SIDEBAR_WAVE_SVG = _compact_svg("""
<svg viewBox="0 0 260 155" fill="none" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" aria-hidden="true">
<defs>
<linearGradient id="fl-wave-a" x1="0" y1="155" x2="250" y2="15" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#50EDB2" stop-opacity="0.32"/>
<stop offset="55%" stop-color="#199B6D" stop-opacity="0.12"/>
<stop offset="100%" stop-color="#080F19" stop-opacity="0"/>
</linearGradient>
<linearGradient id="fl-wave-b" x1="0" y1="145" x2="260" y2="20" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#50EDB2" stop-opacity="0.72"/>
<stop offset="65%" stop-color="#50EDB2" stop-opacity="0.22"/>
<stop offset="100%" stop-color="#50EDB2" stop-opacity="0"/>
</linearGradient>
<filter id="fl-wave-glow" x="-10%" y="-10%" width="120%" height="120%">
<feGaussianBlur stdDeviation="3.2" result="blur"/>
<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
</defs>
<path d="M-8 128 C 46 86, 112 124, 174 68 C 212 34, 240 24, 268 30 L 268 160 L -8 160 Z" fill="url(#fl-wave-a)"/>
<path d="M-8 136 C 52 90, 114 126, 176 68 C 214 34, 242 26, 268 32" stroke="url(#fl-wave-b)" stroke-width="1.8" filter="url(#fl-wave-glow)"/>
<path d="M-8 148 C 64 108, 130 132, 194 82 C 224 58, 246 48, 268 54" stroke="url(#fl-wave-b)" stroke-width="1.2" stroke-opacity="0.75"/>
<path d="M-8 112 C 42 78, 92 98, 142 54 C 176 24, 214 10, 268 8" stroke="url(#fl-wave-b)" stroke-width="0.95" stroke-opacity="0.4"/>
</svg>
""")

VIRTUAL_CARD_SVG = _compact_svg("""
<svg viewBox="0 0 420 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Decorative FraudLens virtual card ending in 4827">
<defs>
<linearGradient id="fl-card-metal" x1="0" y1="0" x2="420" y2="220" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#1E2B3D"/>
<stop offset="45%" stop-color="#0E1725"/>
<stop offset="100%" stop-color="#172434"/>
</linearGradient>
<linearGradient id="fl-card-specular" x1="40" y1="0" x2="360" y2="220" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.06"/>
<stop offset="45%" stop-color="#FFFFFF" stop-opacity="0.01"/>
<stop offset="100%" stop-color="#000000" stop-opacity="0.14"/>
</linearGradient>
<pattern id="fl-brushed" width="420" height="3" patternUnits="userSpaceOnUse">
<line x1="0" y1="0.5" x2="420" y2="0.5" stroke="#FFFFFF" stroke-opacity="0.032" stroke-width="0.7"/>
<line x1="0" y1="2" x2="420" y2="2" stroke="#000000" stroke-opacity="0.07" stroke-width="0.7"/>
</pattern>
<radialGradient id="fl-card-sheen" cx="72%" cy="46%" r="58%">
<stop offset="0%" stop-color="#50EDB2" stop-opacity="0.32"/>
<stop offset="52%" stop-color="#1EA87A" stop-opacity="0.11"/>
<stop offset="100%" stop-color="#0E1724" stop-opacity="0"/>
</radialGradient>
<linearGradient id="fl-card-wave-stroke" x1="55" y1="205" x2="420" y2="42" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#50EDB2" stop-opacity="0.08"/>
<stop offset="48%" stop-color="#50EDB2" stop-opacity="0.92"/>
<stop offset="100%" stop-color="#B8FBE1" stop-opacity="0.45"/>
</linearGradient>
<linearGradient id="fl-card-wave-fill" x1="95" y1="215" x2="420" y2="55" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#50EDB2" stop-opacity="0"/>
<stop offset="55%" stop-color="#50EDB2" stop-opacity="0.22"/>
<stop offset="100%" stop-color="#50EDB2" stop-opacity="0.04"/>
</linearGradient>
<filter id="fl-card-wave-glow" x="-10%" y="-10%" width="120%" height="120%">
<feGaussianBlur stdDeviation="3.2" result="blur"/>
<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<linearGradient id="fl-chip-metal" x1="28" y1="78" x2="76" y2="116" gradientUnits="userSpaceOnUse">
<stop offset="0%" stop-color="#E7EEF6"/>
<stop offset="45%" stop-color="#9BAAC0"/>
<stop offset="75%" stop-color="#CBD6E3"/>
<stop offset="100%" stop-color="#8696AA"/>
</linearGradient>
<clipPath id="fl-card-clip">
<rect x="1" y="1" width="418" height="218" rx="18"/>
</clipPath>
</defs>
<g clip-path="url(#fl-card-clip)">
<rect x="0" y="0" width="420" height="220" rx="18" fill="url(#fl-card-metal)"/>
<rect x="0" y="0" width="420" height="220" fill="url(#fl-brushed)"/>
<rect x="0" y="0" width="420" height="220" fill="url(#fl-card-specular)"/>
<rect x="0" y="0" width="420" height="220" fill="url(#fl-card-sheen)"/>
<path d="M72 224 C 154 166, 214 184, 286 122 C 334 80, 382 78, 430 92 L 430 226 Z" fill="url(#fl-card-wave-fill)"/>
<path d="M44 222 C 138 152, 208 176, 284 110 C 334 66, 382 64, 430 78" stroke="url(#fl-card-wave-stroke)" stroke-width="2.0" filter="url(#fl-card-wave-glow)"/>
<path d="M84 224 C 172 168, 236 186, 304 128 C 350 88, 392 88, 430 100" stroke="url(#fl-card-wave-stroke)" stroke-width="1.35" stroke-opacity="0.88"/>
<path d="M126 224 C 204 180, 262 194, 328 144 C 368 114, 400 112, 430 122" stroke="#50EDB2" stroke-width="1.05" stroke-opacity="0.52"/>
<path d="M168 150 C 234 112, 290 120, 344 72 C 376 44, 404 34, 430 36" stroke="#50EDB2" stroke-width="1.0" stroke-opacity="0.42"/>
<g transform="translate(26, 22)">
<path d="M11 1L2 4.6V10.6C2 15.8 5.6 20.6 11 21.8C16.4 20.6 20 15.8 20 10.6V4.6L11 1Z" fill="#50EDB2" fill-opacity="0.26" stroke="#50EDB2" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M7.6 11.4L10 13.8L14.6 9.1" stroke="#50EDB2" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
<text x="29" y="17" fill="#F3F7FC" font-family="Manrope, Segoe UI, sans-serif" font-size="16" font-weight="700" letter-spacing="-0.3">FraudLens</text>
</g>
<g transform="translate(362, 24)" stroke="#C8D6E8" stroke-width="1.8" stroke-linecap="round" fill="none">
<path d="M4 12.5 A 5 5 0 0 0 4 5.5"/>
<path d="M8.5 15 A 9 9 0 0 0 8.5 3"/>
<path d="M13 17.5 A 13 13 0 0 0 13 0.5"/>
<path d="M17.5 19.5 A 16.5 16.5 0 0 0 17.5 -1.5" stroke-opacity="0.65"/>
</g>
<g transform="translate(28, 78)">
<rect x="0" y="0" width="46" height="35" rx="6" fill="url(#fl-chip-metal)" stroke="#68788C" stroke-width="0.9"/>
<rect x="1.5" y="1.5" width="43" height="32" rx="4.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.32" stroke-width="0.7"/>
<line x1="15" y1="0.5" x2="15" y2="34.5" stroke="#4D5C6E" stroke-width="1"/>
<line x1="31" y1="0.5" x2="31" y2="34.5" stroke="#4D5C6E" stroke-width="1"/>
<line x1="0.5" y1="12" x2="15" y2="12" stroke="#4D5C6E" stroke-width="1"/>
<line x1="0.5" y1="23" x2="15" y2="23" stroke="#4D5C6E" stroke-width="1"/>
<line x1="31" y1="12" x2="45.5" y2="12" stroke="#4D5C6E" stroke-width="1"/>
<line x1="31" y1="23" x2="45.5" y2="23" stroke="#4D5C6E" stroke-width="1"/>
<rect x="15" y="10" width="16" height="15" rx="3" fill="none" stroke="#4D5C6E" stroke-width="1"/>
</g>
<text x="28" y="184" fill="#EDF3FA" font-family="Manrope, Segoe UI, monospace, sans-serif" font-size="16" font-weight="600" letter-spacing="1.6" font-variant-numeric="tabular-nums">****  ****  ****  4827</text>
<g transform="translate(322, 168)">
<text x="70" y="15" text-anchor="end" fill="#B4C6DA" font-family="Manrope, Segoe UI, sans-serif" font-size="11" font-weight="700" letter-spacing="1.8">VIRTUAL</text>
</g>
</g>
<rect x="1" y="1" width="418" height="218" rx="18" stroke="#39526D" stroke-opacity="0.75" stroke-width="1.2"/>
</svg>
""")

ICONS = {
    "analyze": (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<rect x="2" y="5" width="20" height="14" rx="2.5"/><line x1="2" y1="10" x2="22" y2="10"/>'
        '<line x1="6" y1="15" x2="10" y2="15"/></svg>'
    ),
    "activity": (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>'
    ),
    "intelligence": (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<circle cx="12" cy="5" r="2.5"/><circle cx="5.5" cy="18" r="2.5"/><circle cx="18.5" cy="18" r="2.5"/>'
        '<line x1="10.7" y1="7.2" x2="6.8" y2="15.8"/><line x1="13.3" y1="7.2" x2="17.2" y2="15.8"/>'
        '<line x1="8" y1="18" x2="16" y2="18"/></svg>'
    ),
    "layers": (
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 12 12 17 22 12"/>'
        '<polyline points="2 17 12 22 22 17"/></svg>'
    ),
    "shield": (
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
    ),
    "alert": (
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/>'
        '<line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>'
    ),
    "chart": (
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/>'
        '<line x1="6" y1="20" x2="6" y2="14"/></svg>'
    ),
    "gauge": (
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M12 14l4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/></svg>'
    ),
    "check": (
        '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<polyline points="20 6 9 17 4 12"/></svg>'
    ),
    "info": (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/>'
        '<line x1="12" y1="8" x2="12.01" y2="8"/></svg>'
    ),
}


def icon_svg(name: str, color: str | None = None) -> str:
    """Return an inline outline SVG icon, optionally tinted via style color."""
    svg = ICONS.get(name, ICONS["info"])
    if color:
        return f'<span class="fl-icon" style="color:{html.escape(color)}">{svg}</span>'
    return f'<span class="fl-icon">{svg}</span>'
