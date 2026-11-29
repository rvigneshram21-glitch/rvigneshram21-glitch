"""Generate the animated SVGs for the GitHub profile README (dark + light themes)."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": dict(bg1="#0d1117", bg2="#101c2e", dot="#1c2a3d", trace="#22324a", text="#e6edf3",
                 muted="#8b949e", acc="#22d3ee", grn="#34d399", vio="#a78bfa", amb="#fbbf24",
                 card="#0d1117", border="#30363d", chip="#0f2236", tagbg="#132538", tagtx="#7dd3fc"),
    "light": dict(bg1="#ffffff", bg2="#eef5ff", dot="#dbe4f0", trace="#c9d6e6", text="#1f2328",
                  muted="#57606a", acc="#0891b2", grn="#059669", vio="#7c3aed", amb="#d97706",
                  card="#ffffff", border="#d0d7de", chip="#e6f2fb", tagbg="#e7f3fb", tagtx="#0e6a86"),
}

FONT = "font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO = "font-family:'JetBrains Mono','Cascadia Code',Consolas,'SFMono-Regular',Menlo,monospace"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def sine(x0, x1, y, period, amp):
    d = f"M{x0} {y} Q{x0 + period / 4} {y - 2 * amp} {x0 + period / 2} {y}"
    x = x0 + period / 2
    while x < x1:
        x += period / 2
        d += f" T{x} {y}"
    return d


# ---------------------------------------------------------------- header
TRACES = [  # (path, colour key, duration s, delay s)
    ("M1050 90 H1095 L1115 70 H1200", "acc", 3.2, 0.0),
    ("M1050 115 H1200", "grn", 2.6, 1.1),
    ("M1050 140 H1110 L1130 160 H1200", "vio", 3.6, 0.6),
    ("M1050 165 H1090 L1110 185 V240 L1130 260 H1200", "acc", 4.2, 2.0),
    ("M1050 190 H1075 L1095 210 V300", "grn", 3.0, 1.6),
    ("M930 70 V50 L910 30 V0", "vio", 2.8, 0.3),
    ("M955 70 V0", "acc", 2.2, 1.4),
    ("M1005 70 V45 L1025 25 H1080 L1105 0", "grn", 3.4, 0.9),
    ("M1030 70 V55 L1045 40 H1160 L1180 20 H1200", "amb", 3.8, 2.4),
    ("M930 210 V250 L910 270 V300", "acc", 2.9, 0.7),
    ("M980 210 V300", "vio", 2.4, 1.9),
    ("M1030 210 V300", "grn", 2.7, 0.2),
    ("M910 115 H880 L860 95 V0", "amb", 3.3, 1.2),
    ("M910 165 H870 L850 185 V300", "acc", 3.5, 2.6),
]
VIAS = [(1115, 70), (1130, 160), (1110, 185), (1095, 210), (910, 30), (1025, 25), (1045, 40), (860, 95), (850, 185), (910, 270)]
ROLES = ["Embedded Firmware Developer", "IoT Systems Engineer", "TinyML &amp; Edge AI Builder", "PCB &amp; Hardware Designer"]


def header(t):
    c = THEMES[t]
    pins = []
    for i in range(5):
        p = 90 + i * 25
        pins.append(f'<rect x="900" y="{p - 3}" width="10" height="6" rx="1" fill="{c["trace"]}"/>')
        pins.append(f'<rect x="1050" y="{p - 3}" width="10" height="6" rx="1" fill="{c["trace"]}"/>')
        q = 930 + i * 25
        pins.append(f'<rect x="{q - 3}" y="60" width="6" height="10" rx="1" fill="{c["trace"]}"/>')
        pins.append(f'<rect x="{q - 3}" y="210" width="6" height="10" rx="1" fill="{c["trace"]}"/>')
    base = "".join(f'<path class="trace" d="{d}"/>' for d, *_ in TRACES)
    pulses = "".join(
        f'<path class="pulse" pathLength="1000" stroke="{c[k]}" style="animation-duration:{dur}s;animation-delay:{dl}s" d="{d}"/>'
        for d, k, dur, dl in TRACES)
    vias = "".join(f'<circle class="via" cx="{x}" cy="{y}" r="4"/>' for x, y in VIAS)
    roles = "".join(
        f'<text class="m role r{i + 1}" x="64" y="204" font-size="26" fill="{c["text"]}">'
        f'<tspan fill="{c["acc"]}">&gt; </tspan>{r}<tspan class="cursor" fill="{c["acc"]}">_</tspan></text>'
        for i, r in enumerate(ROLES))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="R. Vignesh: Embedded Systems, IoT and Edge AI">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg1"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{c["dot"]}"/></pattern>
<linearGradient id="wf" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".12" stop-color="#fff"/><stop offset=".75" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="wm"><rect x="0" y="250" width="860" height="50" fill="url(#wf)"/></mask>
<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{c["text"]}"/><stop offset=".55" stop-color="{c["text"]}"/><stop offset="1" stop-color="{c["acc"]}"/></linearGradient>
<clipPath id="clip"><rect width="1200" height="300" rx="16"/></clipPath>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>
.t{{{FONT}}}.m{{{MONO}}}
.trace{{fill:none;stroke:{c["trace"]};stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.pulse{{fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:70 930;stroke-dashoffset:1000;animation:flow 3s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:0}}}}
.via{{fill:{c["bg2"]};stroke:{c["trace"]};stroke-width:2}}
.role{{opacity:0;animation:role 12s infinite}}.r1{{opacity:1}}.r2{{animation-delay:3s}}.r3{{animation-delay:6s}}.r4{{animation-delay:9s}}
@keyframes role{{0%{{opacity:0;transform:translateY(10px)}}4%{{opacity:1;transform:translateY(0)}}21%{{opacity:1;transform:translateY(0)}}25%{{opacity:0;transform:translateY(-10px)}}100%{{opacity:0}}}}
.cursor{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
.core{{animation:core 2.4s ease-in-out infinite}}@keyframes core{{50%{{opacity:.3}}}}
.w1{{animation:w1 4s linear infinite}}@keyframes w1{{to{{transform:translateX(-120px)}}}}
.w2{{animation:w2 7s linear infinite}}@keyframes w2{{to{{transform:translateX(-240px)}}}}
.up{{animation:up .9s ease-out both}}.d1{{animation-delay:.15s}}.d2{{animation-delay:.3s}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.r1{{opacity:1}}}}
</style>
<g clip-path="url(#clip)">
<rect width="1200" height="300" fill="url(#bg)"/>
<rect width="1200" height="300" fill="url(#dots)" opacity=".7"/>
{base}{pulses}{vias}
{"".join(pins)}
<rect x="910" y="70" width="140" height="140" rx="14" fill="{c["chip"]}" stroke="{c["acc"]}" stroke-opacity=".7" stroke-width="2"/>
<rect x="935" y="95" width="90" height="90" rx="8" fill="none" stroke="{c["acc"]}" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="4 4"/>
<circle class="core" cx="980" cy="128" r="11" fill="{c["acc"]}" filter="url(#glow)"/>
<text class="m" x="980" y="168" font-size="13" font-weight="700" text-anchor="middle" fill="{c["acc"]}" letter-spacing="1">ESP32-S3</text>
<g mask="url(#wm)">
<path class="w1" d="{sine(0, 1100, 278, 120, 7)}" fill="none" stroke="{c["acc"]}" stroke-width="2" opacity=".75"/>
<path class="w2" d="{sine(0, 1200, 278, 240, 11)}" fill="none" stroke="{c["vio"]}" stroke-width="1.5" opacity=".5"/>
</g>
<text class="m" x="64" y="84" font-size="18" fill="{c["acc"]}">$ whoami</text>
<text class="t" x="60" y="152" font-size="66" font-weight="800" fill="url(#name)" letter-spacing="-1">R. Vignesh</text>
{roles}
<text class="t" x="64" y="242" font-size="17" fill="{c["muted"]}">B.E. Electronics &amp; Communication Engineering  ·  KPR Institute of Engineering and Technology</text>
</g>
</svg>
'''


# ---------------------------------------------------------------- divider
def divider(t):
    c = THEMES[t]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 24" width="1200" height="24" role="img" aria-label="divider">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{c["acc"]}"/><stop offset="1" stop-color="{c["vio"]}"/></linearGradient></defs>
<style>.p{{stroke-dasharray:140 860;stroke-dashoffset:1000;animation:f 4.5s linear infinite}}@keyframes f{{to{{stroke-dashoffset:0}}}}{REDUCED}</style>
<path d="M12 12 H1188" stroke="{c["border"]}" stroke-width="1.5"/>
<path class="p" pathLength="1000" d="M12 12 H1188" stroke="url(#g)" stroke-width="3" stroke-linecap="round"/>
<circle cx="12" cy="12" r="4" fill="{c["acc"]}"/><circle cx="1188" cy="12" r="4" fill="{c["vio"]}"/>
</svg>
'''


# ---------------------------------------------------------------- project cards
def tags(c, items, y):
    out, x = [], 28
    for s in items:
        w = len(s) * 9.4 + 24
        out.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{c["tagbg"]}"/>'
                   f'<text class="m" x="{x + w / 2:.0f}" y="{y + 20}" font-size="15" text-anchor="middle" fill="{c["tagtx"]}">{s}</text>')
        x += w + 10
    return "".join(out)


def card(t, label, label_col, title, subtitle, bullets, tag_list, viz):
    c = THEMES[t]
    bl = "".join(f'<text class="t" x="28" y="{176 + i * 32}" font-size="18.5" fill="{c["text"]}">'
                 f'<tspan fill="{c["acc"]}">▸ </tspan>{b}</text>' for i, b in enumerate(bullets))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="600" height="340" role="img" aria-label="{title}: {subtitle}">
<style>.t{{{FONT}}}.m{{{MONO}}}
.bar{{transform-box:fill-box;transform-origin:50% 100%;animation:eq 1.6s ease-in-out infinite alternate}}
@keyframes eq{{from{{transform:scaleY(.25)}}to{{transform:scaleY(1)}}}}
.arc{{opacity:0;animation:arc 2.4s ease-out infinite}}.a2{{animation-delay:.4s}}.a3{{animation-delay:.8s}}
@keyframes arc{{0%{{opacity:0}}25%{{opacity:1}}100%{{opacity:0}}}}
.dot{{animation:dot 2.4s ease-in-out infinite}}@keyframes dot{{0%{{transform:translateX(0);opacity:0}}15%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateX(96px);opacity:0}}}}
.led{{animation:led 1.2s steps(1) infinite}}@keyframes led{{50%{{opacity:.2}}}}
{REDUCED}</style>
<clipPath id="cc"><rect x="1" y="1" width="598" height="338" rx="16"/></clipPath>
<rect x="1" y="1" width="598" height="338" rx="16" fill="{c["card"]}"/>
<rect x="1" y="1" width="598" height="5" fill="{c["acc"]}" opacity=".9" clip-path="url(#cc)"/>
<rect x="1" y="1" width="598" height="338" rx="16" fill="none" stroke="{c["border"]}" stroke-width="2"/>
<text class="m" x="28" y="44" font-size="14" font-weight="700" letter-spacing="1.5" fill="{label_col(c)}">{label}</text>
<text class="t" x="28" y="88" font-size="34" font-weight="800" fill="{c["text"]}">{title}</text>
<text class="t" x="28" y="120" font-size="18" fill="{c["muted"]}">{subtitle}</text>
{viz(c)}
{bl}
{tags(c, tag_list, 284)}
</svg>
'''


def fft_viz(c):
    hs = [38, 62, 80, 54, 70, 92, 66, 44, 74, 52, 34, 58]
    out = []
    for i, h in enumerate(hs):
        x = 418 + i * 13
        col = c["acc"] if i % 3 else c["vio"]
        out.append(f'<rect class="bar" x="{x}" y="{122 - h}" width="9" height="{h}" rx="2" fill="{col}" '
                   f'style="animation-duration:{1.1 + (i * 7 % 5) * 0.25:.2f}s;animation-delay:{-(i * 0.37):.2f}s"/>')
    out.append(f'<path d="M412 124 H574" stroke="{c["border"]}" stroke-width="2"/>')
    out.append(f'<text class="m" x="574" y="44" font-size="12" text-anchor="end" fill="{c["muted"]}">FFT · on-device</text>')
    return "".join(out)


def lora_viz(c):
    def node(x, label):
        return (f'<rect x="{x - 22}" y="70" width="44" height="44" rx="8" fill="{c["chip"]}" stroke="{c["grn"]}" stroke-width="2"/>'
                f'<path d="M{x} 70 V52" stroke="{c["grn"]}" stroke-width="2"/><circle cx="{x}" cy="50" r="3" fill="{c["grn"]}"/>'
                f'<circle class="led" cx="{x}" cy="92" r="5" fill="{c["grn"]}"/>'
                f'<text class="m" x="{x}" y="134" font-size="11" text-anchor="middle" fill="{c["muted"]}">{label}</text>')
    arcs = "".join(f'<path class="arc a{i}" d="M{458 + 10 * i} {72 - 4 * i} Q{470 + 14 * i} 92 {458 + 10 * i} {112 + 4 * i}" '
                   f'fill="none" stroke="{c["grn"]}" stroke-width="2.5" stroke-linecap="round"/>' for i in (1, 2, 3))
    return (node(432, "FIELD") + node(556, "GATEWAY") + arcs +
            f'<circle class="dot" cx="458" cy="92" r="4" fill="{c["amb"]}"/>'
            f'<text class="m" x="494" y="44" font-size="12" text-anchor="middle" fill="{c["muted"]}">LoRa 433 MHz</text>')


CARDS = {
    "card-aeroshaft": dict(label="FEATURED · OPEN SOURCE", label_col=lambda c: c["grn"], title="AeroShaft",
                           subtitle="Elevator predictive-maintenance monitor",
                           bullets=["Fuses vibration, sound, current &amp; temperature",
                                    "Two tiny neural networks running on the MCU",
                                    "92.8 % precision on mechanical-sound detection"],
                           tag_list=["ESP32-S3", "C++", "FFT", "TinyML"], viz=fft_viz),
    "card-cropshield": dict(label="FEATURED · SMART AGRICULTURE", label_col=lambda c: c["grn"], title="CropShield AI",
                            subtitle="Offline crop intelligence for farmers",
                            bullets=["TinyML crop-condition model with pump safety",
                                     "LoRa telemetry from low-power field nodes",
                                     "v2: RISC-V soil-nutrient monitoring (NPK)"],
                            tag_list=["ESP32-S3", "Edge Impulse", "LoRa", "RISC-V"], viz=lora_viz),
}


# ---------------------------------------------------------------- footer
def footer(t):
    c = THEMES[t]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 130" width="1200" height="130" role="img" aria-label="Build. Experiment. Innovate. Learn.">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg1"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>
<linearGradient id="wf" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="wm"><rect width="1200" height="130" fill="url(#wf)"/></mask>
<clipPath id="clip"><rect width="1200" height="130" rx="16"/></clipPath>
</defs>
<style>.t{{{FONT}}}.w1{{animation:w1 4s linear infinite}}@keyframes w1{{to{{transform:translateX(-120px)}}}}
.w2{{animation:w2 7s linear infinite}}@keyframes w2{{to{{transform:translateX(-240px)}}}}
.s{{animation:s 8s ease-in-out infinite}}.s2{{animation-delay:2s}}.s3{{animation-delay:4s}}.s4{{animation-delay:6s}}
@keyframes s{{0%,100%{{fill:{c["text"]}}}12%{{fill:{c["acc"]}}}25%{{fill:{c["text"]}}}}}
{REDUCED}</style>
<g clip-path="url(#clip)">
<rect width="1200" height="130" fill="url(#bg)"/>
<g mask="url(#wm)">
<path class="w1" d="{sine(0, 1400, 96, 120, 8)}" fill="none" stroke="{c["acc"]}" stroke-width="2" opacity=".6"/>
<path class="w2" d="{sine(0, 1500, 96, 240, 13)}" fill="none" stroke="{c["vio"]}" stroke-width="1.5" opacity=".4"/>
</g>
<text class="t" x="600" y="58" font-size="30" font-weight="800" text-anchor="middle" fill="{c["text"]}" letter-spacing="1"><tspan class="s">Build.</tspan>  <tspan class="s s2">Experiment.</tspan>  <tspan class="s s3">Innovate.</tspan>  <tspan class="s s4">Learn.</tspan></text>
</g>
</svg>
'''


for t in THEMES:
    (OUT / f"header-{t}.svg").write_text(header(t), encoding="utf-8")
    (OUT / f"divider-{t}.svg").write_text(divider(t), encoding="utf-8")
    (OUT / f"footer-{t}.svg").write_text(footer(t), encoding="utf-8")
    for name, spec in CARDS.items():
        (OUT / f"{name}-{t}.svg").write_text(card(t, **spec), encoding="utf-8")
print("\n".join(sorted(p.name for p in OUT.glob("*.svg"))))
