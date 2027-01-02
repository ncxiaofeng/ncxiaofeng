"""Generate dual-theme (dark/light) Liquid Glass + Swiss-Technical SVG assets for ncxiaofeng's GitHub Profile."""

from pathlib import Path
from xml.sax.saxutils import escape

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "bg0": "#121826",
        "bg1": "#0D121D",
        "bg2": "#101624",
        "panel": "#192234",
        "panel_op": "0.62",
        "pill_bg": "#1B2436",
        "pill_op": "0.78",
        "pill_stroke": "#94A3B8",
        "pill_stroke_op": "0.22",
        "pill_text": "#CBD5E1",
        "text_primary": "#F8FAFC",
        "text_secondary": "#94A3B8",
        "text_muted": "#64748B",
        "accent": "#FB923C",
        "accent_glow": "#F97316",
        "emerald": "#34D399",
        "blue": "#60A5FA",
        "rose": "#FB7185",
        "violet": "#A78BFA",
        "rim_top": "#FFFFFF",
        "rim_top_op": "0.26",
        "rim_mid": "#94A3B8",
        "rim_mid_op": "0.18",
        "rim_bot": "#FFFFFF",
        "rim_bot_op": "0.08",
        "grid_stroke": "#94A3B8",
        "grid_op": "0.06",
        "divider": "#94A3B8",
        "divider_op": "0.14",
        "bracket": "#94A3B8",
        "bracket_op": "0.35",
        "specular_op": "0.36",
        "badge_text": "#34D399",
        "badge_bg": "#064E3B",
        "badge_bg_op": "0.42",
        "badge_stroke": "#34D399",
        "badge_stroke_op": "0.32",
    },
    "light": {
        "bg0": "#FFFFFF",
        "bg1": "#F8FAFC",
        "bg2": "#F3F6FB",
        "panel": "#FFFFFF",
        "panel_op": "0.88",
        "pill_bg": "#FFFFFF",
        "pill_op": "0.94",
        "pill_stroke": "#CBD5E1",
        "pill_stroke_op": "0.85",
        "pill_text": "#334155",
        "text_primary": "#0F172A",
        "text_secondary": "#475569",
        "text_muted": "#64748B",
        "accent": "#EA580C",
        "accent_glow": "#F97316",
        "emerald": "#059669",
        "blue": "#2563EB",
        "rose": "#E11D48",
        "violet": "#7C3AED",
        "rim_top": "#CBD5E1",
        "rim_top_op": "0.95",
        "rim_mid": "#CBD5E1",
        "rim_mid_op": "0.75",
        "rim_bot": "#E2E8F0",
        "rim_bot_op": "0.95",
        "grid_stroke": "#0F172A",
        "grid_op": "0.04",
        "divider": "#0F172A",
        "divider_op": "0.09",
        "bracket": "#64748B",
        "bracket_op": "0.38",
        "specular_op": "0.85",
        "badge_text": "#047857",
        "badge_bg": "#ECFDF5",
        "badge_bg_op": "0.95",
        "badge_stroke": "#A7F3D0",
        "badge_stroke_op": "0.9",
    },
}


def pill_width(label: str) -> int:
    width = 22
    for ch in label:
        width += 11.5 if ord(ch) > 127 else 6.8
    return int(round(width))


def render_pills(pills: list[str], x_start: int, y: int, t: dict, height: int = 24, font_size: float = 11.0, gap: int = 8) -> str:
    out = []
    x = x_start
    for label in pills:
        w = pill_width(label)
        r = height / 2
        out.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="{r:.1f}" '
            f'fill="{t["pill_bg"]}" fill-opacity="{t["pill_op"]}" '
            f'stroke="{t["pill_stroke"]}" stroke-opacity="{t["pill_stroke_op"]}" stroke-width="1" />'
        )
        out.append(
            f'<text x="{x + w / 2:.1f}" y="{y + height * 0.67:.1f}" fill="{t["pill_text"]}" '
            f'font-family="{FONT_SANS}" font-size="{font_size}" font-weight="500" text-anchor="middle">{escape(label)}</text>'
        )
        x += w + gap
    return "\n      ".join(out)


def render_banner(mode: str) -> str:
    t = THEMES[mode]
    glow1_op = "0.22" if mode == "dark" else "0.13"
    glow2_op = "0.16" if mode == "dark" else "0.10"
    wave_op = "0.32" if mode == "dark" else "0.26"
    wave2_op = "0.18" if mode == "dark" else "0.14"

    pills_svg = render_pills(
        ["Kotlin / Compose", "Flutter iOS", "微信小程序", "Cloudflare Edge"],
        x_start=36,
        y=168,
        t=t,
        height=27,
        font_size=11.5,
        gap=8,
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="232" viewBox="0 0 840 232" role="img" aria-label="ncxiaofeng GitHub Profile Banner ({mode})">
  <defs>
    <style>
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 0.22; }}
        50% {{ opacity: 0.55; }}
      }}
      .live-halo {{ animation: pulseDot 3.2s ease-in-out infinite; }}
    </style>
    <clipPath id="clip-banner-{mode}">
      <rect x="0.5" y="0.5" width="839" height="231" rx="20" ry="20" />
    </clipPath>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg0"]}" />
      <stop offset="55%" stop-color="{t["bg1"]}" />
      <stop offset="100%" stop-color="{t["bg2"]}" />
    </linearGradient>
    <radialGradient id="glow-a-{mode}" cx="12%" cy="10%" r="54%">
      <stop offset="0%" stop-color="{t["accent_glow"]}" stop-opacity="{glow1_op}" />
      <stop offset="55%" stop-color="{t["accent_glow"]}" stop-opacity="0.04" />
      <stop offset="100%" stop-color="{t["accent_glow"]}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="glow-b-{mode}" cx="86%" cy="88%" r="48%">
      <stop offset="0%" stop-color="{t["emerald"]}" stop-opacity="{glow2_op}" />
      <stop offset="60%" stop-color="{t["emerald"]}" stop-opacity="0.03" />
      <stop offset="100%" stop-color="{t["emerald"]}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="rim-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["rim_top"]}" stop-opacity="{t["rim_top_op"]}" />
      <stop offset="40%" stop-color="{t["rim_mid"]}" stop-opacity="{t["rim_mid_op"]}" />
      <stop offset="100%" stop-color="{t["rim_bot"]}" stop-opacity="{t["rim_bot_op"]}" />
    </linearGradient>
    <linearGradient id="spec-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="22%" stop-color="#FFFFFF" stop-opacity="{t["specular_op"]}" />
      <stop offset="78%" stop-color="#FFFFFF" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="brand-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F97316" />
      <stop offset="100%" stop-color="#FB7185" />
    </linearGradient>
    <linearGradient id="curve-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0" />
      <stop offset="30%" stop-color="{t["accent"]}" stop-opacity="{wave_op}" />
      <stop offset="75%" stop-color="{t["emerald"]}" stop-opacity="{wave_op}" />
      <stop offset="100%" stop-color="{t["emerald"]}" stop-opacity="0" />
    </linearGradient>
  </defs>

  <g clip-path="url(#clip-banner-{mode})">
    <rect x="0" y="0" width="840" height="232" fill="url(#bg-{mode})" />
    <rect x="0" y="0" width="840" height="232" fill="url(#glow-a-{mode})" />
    <rect x="0" y="0" width="840" height="232" fill="url(#glow-b-{mode})" />

    <!-- Swiss-technical fine grid on right half -->
    <g stroke="{t["grid_stroke"]}" stroke-opacity="{t["grid_op"]}" stroke-width="1">
      <line x1="540" y1="0" x2="540" y2="232" />
      <line x1="600" y1="0" x2="600" y2="232" />
      <line x1="660" y1="0" x2="660" y2="232" />
      <line x1="720" y1="0" x2="720" y2="232" />
      <line x1="780" y1="0" x2="780" y2="232" />
      <line x1="520" y1="58" x2="840" y2="58" />
      <line x1="520" y1="116" x2="840" y2="116" />
      <line x1="520" y1="174" x2="840" y2="174" />
    </g>

    <!-- Damped spring-physics curve echoing Motion aesthetic -->
    <path d="M 480 186 C 520 186, 535 66, 568 66 C 598 66, 610 156, 642 156 C 670 156, 686 98, 718 98 C 746 98, 766 132, 800 124 C 818 120, 830 116, 840 116"
          fill="none" stroke="url(#curve-{mode})" stroke-width="1.6" stroke-linecap="round" />
    <path d="M 480 186 C 535 186, 558 116, 612 116 L 840 116"
          fill="none" stroke="{t["grid_stroke"]}" stroke-opacity="{wave2_op}" stroke-width="1" stroke-dasharray="3 4" />

    <!-- Top 1px specular rim highlight -->
    <line x1="28" y1="1.2" x2="812" y2="1.2" stroke="url(#spec-{mode})" stroke-width="1" />

    <!-- Swiss corner registration ticks -->
    <g stroke="{t["bracket"]}" stroke-opacity="{t["bracket_op"]}" stroke-width="1" fill="none">
      <path d="M 18 26 L 18 18 L 26 18" />
      <path d="M 814 18 L 822 18 L 822 26" />
      <path d="M 18 206 L 18 214 L 26 214" />
      <path d="M 814 214 L 822 214 L 822 206" />
    </g>

    <!-- Top row: Status pill + Swiss monospace coordinate -->
    <rect x="36" y="28" width="236" height="26" rx="13" fill="{t["pill_bg"]}" fill-opacity="{t["pill_op"]}" stroke="{t["pill_stroke"]}" stroke-opacity="{t["pill_stroke_op"]}" stroke-width="1" />
    <circle class="live-halo" cx="51" cy="41" r="7" fill="{t["emerald"]}" />
    <circle cx="51" cy="41" r="3.6" fill="{t["emerald"]}" />
    <text x="64" y="45" fill="{t["pill_text"]}" font-family="{FONT_SANS}" font-size="11.5" font-weight="500">在线 · 持续构建轻量好用的独立工具</text>

    <text x="288" y="45" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="0.6">[ INDIE · MOBILE · EDGE ]</text>

    <!-- Heading -->
    <text x="36" y="106" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="31" font-weight="700" letter-spacing="-0.5">你好，我是 <tspan fill="{t["accent"]}">ncxiaofeng</tspan></text>

    <!-- Subtitle -->
    <text x="36" y="139" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5" font-weight="400">独立开发者与折腾记录 · 把日常生活与学习里的小痛点做成顺手的软件</text>

    <!-- Focus pills -->
    <g>
      {pills_svg}
    </g>

    <!-- Floating Liquid Glass identity tile -->
    <g transform="translate(646, 40)">
      <rect x="0" y="0" width="158" height="152" rx="18" fill="{t["panel"]}" fill-opacity="{t["panel_op"]}" stroke="{t["rim_top"]}" stroke-opacity="{t["rim_top_op"]}" stroke-width="1" />
      <line x1="20" y1="0.8" x2="138" y2="0.8" stroke="url(#spec-{mode})" stroke-width="1" />

      <rect x="57" y="20" width="44" height="44" rx="12" fill="url(#brand-{mode})" />
      <text x="79" y="49" fill="#FFFFFF" font-family="{FONT_SANS}" font-size="22" font-weight="800" text-anchor="middle">N</text>

      <text x="79" y="86" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="13.5" font-weight="700" text-anchor="middle">ncxiaofeng.top</text>
      <text x="79" y="105" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" text-anchor="middle">CliffKo · Indie Dev</text>

      <line x1="20" y1="120" x2="138" y2="120" stroke="{t["divider"]}" stroke-opacity="{t["divider_op"]}" stroke-width="1" />
      <text x="79" y="138" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10" font-weight="600" text-anchor="middle">LATEST · v0.8.0</text>
    </g>
  </g>

  <rect x="0.5" y="0.5" width="839" height="231" rx="20" ry="20" fill="none" stroke="url(#rim-{mode})" stroke-width="1" />
</svg>
'''


def render_featured_card(mode: str) -> str:
    t = THEMES[mode]
    glow_op = "0.18" if mode == "dark" else "0.10"
    pills_svg = render_pills(
        ["Kotlin / Compose", "Flutter iOS", "AGSL 液态玻璃", "纯本地加密"],
        x_start=28,
        y=114,
        t=t,
        height=24,
        font_size=11,
        gap=8,
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="156" viewBox="0 0 840 156" role="img" aria-label="冻小梨 CampusPocket ({mode})">
  <defs>
    <clipPath id="clip-feat-{mode}">
      <rect x="0.5" y="0.5" width="839" height="155" rx="18" ry="18" />
    </clipPath>
    <linearGradient id="feat-bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg0"]}" />
      <stop offset="100%" stop-color="{t["bg1"]}" />
    </linearGradient>
    <radialGradient id="feat-glow-{mode}" cx="8%" cy="14%" r="55%">
      <stop offset="0%" stop-color="{t["blue"]}" stop-opacity="{glow_op}" />
      <stop offset="65%" stop-color="{t["blue"]}" stop-opacity="0.03" />
      <stop offset="100%" stop-color="{t["blue"]}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="feat-rim-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["rim_top"]}" stop-opacity="{t["rim_top_op"]}" />
      <stop offset="45%" stop-color="{t["rim_mid"]}" stop-opacity="{t["rim_mid_op"]}" />
      <stop offset="100%" stop-color="{t["rim_bot"]}" stop-opacity="{t["rim_bot_op"]}" />
    </linearGradient>
    <linearGradient id="feat-spec-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="25%" stop-color="#FFFFFF" stop-opacity="{t["specular_op"]}" />
      <stop offset="75%" stop-color="#FFFFFF" stop-opacity="0.14" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
  </defs>

  <g clip-path="url(#clip-feat-{mode})">
    <rect x="0" y="0" width="840" height="156" fill="url(#feat-bg-{mode})" />
    <rect x="0" y="0" width="840" height="156" fill="url(#feat-glow-{mode})" />
    <line x1="24" y1="1.2" x2="816" y2="1.2" stroke="url(#feat-spec-{mode})" stroke-width="1" />

    <!-- Top meta row -->
    <text x="28" y="34" fill="{t["blue"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="0.6">[ 01 · FLAGSHIP ]</text>

    <rect x="150" y="19" width="106" height="22" rx="11" fill="{t["badge_bg"]}" fill-opacity="{t["badge_bg_op"]}" stroke="{t["badge_stroke"]}" stroke-opacity="{t["badge_stroke_op"]}" stroke-width="1" />
    <circle cx="163" cy="30" r="3.2" fill="{t["emerald"]}" />
    <text x="172" y="34" fill="{t["badge_text"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">LIVE · v0.8.0</text>

    <!-- Right action hint -->
    <text x="812" y="34" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="11" text-anchor="end">github.com/ncxiaofeng/CampusPocket ↗</text>

    <!-- Title & description -->
    <text x="28" y="68" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700">冻小梨 · CampusPocket</text>
    <text x="28" y="95" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">东华理工大学纯本地双端校园助手（Android 原生 + iOS 自签）· AGSL 液态玻璃折射底栏、动态实景天气、课表/成绩/电费/校园卡一站聚合</text>

    <!-- Pills -->
    <g>
      {pills_svg}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="839" height="155" rx="18" ry="18" fill="none" stroke="url(#feat-rim-{mode})" stroke-width="1" />
</svg>
'''


def render_bento_card(
    filename_stem: str,
    mode: str,
    index_tag: str,
    accent_key: str,
    title: str,
    line1: str,
    line2: str,
    pills: list[str],
    meta_right: str,
) -> str:
    t = THEMES[mode]
    accent = t[accent_key]
    glow_op = "0.18" if mode == "dark" else "0.10"
    pills_svg = render_pills(pills, x_start=22, y=104, t=t, height=23, font_size=10.5, gap=7)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="412" height="146" viewBox="0 0 412 146" role="img" aria-label="{escape(title)} ({mode})">
  <defs>
    <clipPath id="clip-{filename_stem}-{mode}">
      <rect x="0.5" y="0.5" width="411" height="145" rx="16" ry="16" />
    </clipPath>
    <linearGradient id="bg-{filename_stem}-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg0"]}" />
      <stop offset="100%" stop-color="{t["bg1"]}" />
    </linearGradient>
    <radialGradient id="glow-{filename_stem}-{mode}" cx="10%" cy="12%" r="62%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{glow_op}" />
      <stop offset="65%" stop-color="{accent}" stop-opacity="0.02" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="rim-{filename_stem}-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["rim_top"]}" stop-opacity="{t["rim_top_op"]}" />
      <stop offset="45%" stop-color="{t["rim_mid"]}" stop-opacity="{t["rim_mid_op"]}" />
      <stop offset="100%" stop-color="{t["rim_bot"]}" stop-opacity="{t["rim_bot_op"]}" />
    </linearGradient>
    <linearGradient id="spec-{filename_stem}-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="25%" stop-color="#FFFFFF" stop-opacity="{t["specular_op"]}" />
      <stop offset="75%" stop-color="#FFFFFF" stop-opacity="0.12" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
  </defs>

  <g clip-path="url(#clip-{filename_stem}-{mode})">
    <rect x="0" y="0" width="412" height="146" fill="url(#bg-{filename_stem}-{mode})" />
    <rect x="0" y="0" width="412" height="146" fill="url(#glow-{filename_stem}-{mode})" />
    <line x1="20" y1="1.2" x2="392" y2="1.2" stroke="url(#spec-{filename_stem}-{mode})" stroke-width="1" />

    <text x="22" y="29" fill="{accent}" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.5">{escape(index_tag)}</text>
    <text x="390" y="29" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="10.5" text-anchor="end">{escape(meta_right)} ↗</text>

    <text x="22" y="57" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="16.5" font-weight="700">{escape(title)}</text>
    <text x="22" y="78" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="12">{escape(line1)}</text>
    <text x="22" y="95" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="12">{escape(line2)}</text>

    <g>
      {pills_svg}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="411" height="145" rx="16" ry="16" fill="none" stroke="url(#rim-{filename_stem}-{mode})" stroke-width="1" />
</svg>
'''


def render_stack_matrix(mode: str) -> str:
    t = THEMES[mode]
    cols = [
        ("01 / MOBILE", "原生移动端", "accent", ["Kotlin · Jetpack Compose", "AGSL RuntimeShader", "本地强加密 · 系统级交互"]),
        ("02 / CROSS", "跨端与小程序", "emerald", ["Flutter (iOS 自签构建)", "零依赖原生微信小程序", "SRS 记忆 · 离线压缩引擎"]),
        ("03 / EDGE", "边缘计算与 Web", "blue", ["React 19 · TypeScript", "Cloudflare Workers / D1", "Cloudflare KV · PWA"]),
        ("04 / CRAFT", "工程与工具链", "rose", ["Python · 逆向与汉化", "GitHub Actions 流水线", "Cloudflare R2 · 自动分发"]),
    ]

    col_svgs = []
    col_w = 210
    for idx, (code, heading, accent_key, lines) in enumerate(cols):
        x0 = idx * col_w
        if idx > 0:
            col_svgs.append(
                f'<line x1="{x0}" y1="22" x2="{x0}" y2="128" stroke="{t["divider"]}" stroke-opacity="{t["divider_op"]}" stroke-width="1" />'
            )
        col_svgs.append(
            f'<text x="{x0 + 22}" y="34" fill="{t[accent_key]}" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.5">{code}</text>'
        )
        col_svgs.append(
            f'<text x="{x0 + 22}" y="58" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="14.5" font-weight="700">{heading}</text>'
        )
        for li, text in enumerate(lines):
            col_svgs.append(
                f'<text x="{x0 + 22}" y="{82 + li * 19}" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="11.5">{escape(text)}</text>'
            )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="148" viewBox="0 0 840 148" role="img" aria-label="Tech Stack Matrix ({mode})">
  <defs>
    <clipPath id="clip-stack-{mode}">
      <rect x="0.5" y="0.5" width="839" height="147" rx="18" ry="18" />
    </clipPath>
    <linearGradient id="bg-stack-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg0"]}" />
      <stop offset="100%" stop-color="{t["bg1"]}" />
    </linearGradient>
    <linearGradient id="rim-stack-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["rim_top"]}" stop-opacity="{t["rim_top_op"]}" />
      <stop offset="45%" stop-color="{t["rim_mid"]}" stop-opacity="{t["rim_mid_op"]}" />
      <stop offset="100%" stop-color="{t["rim_bot"]}" stop-opacity="{t["rim_bot_op"]}" />
    </linearGradient>
    <linearGradient id="spec-stack-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="25%" stop-color="#FFFFFF" stop-opacity="{t["specular_op"]}" />
      <stop offset="75%" stop-color="#FFFFFF" stop-opacity="0.14" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
  </defs>

  <g clip-path="url(#clip-stack-{mode})">
    <rect x="0" y="0" width="840" height="148" fill="url(#bg-stack-{mode})" />
    <line x1="24" y1="1.2" x2="816" y2="1.2" stroke="url(#spec-stack-{mode})" stroke-width="1" />
    {"".join(col_svgs)}
  </g>

  <rect x="0.5" y="0.5" width="839" height="147" rx="18" ry="18" fill="none" stroke="url(#rim-stack-{mode})" stroke-width="1" />
</svg>
'''


def render_featured_tools_card(mode: str) -> str:
    t = THEMES[mode]
    glow_op = "0.18" if mode == "dark" else "0.10"
    pills_svg = render_pills(
        ["React 19", "59 款工具", "EXIF 摄影水印", "Cloudflare D1 / Edge"],
        x_start=28,
        y=114,
        t=t,
        height=24,
        font_size=11,
        gap=8,
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="156" viewBox="0 0 840 156" role="img" aria-label="小枫工具箱 FengTools ({mode})">
  <defs>
    <clipPath id="clip-feat-tools-{mode}">
      <rect x="0.5" y="0.5" width="839" height="155" rx="18" ry="18" />
    </clipPath>
    <linearGradient id="feat-tools-bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg0"]}" />
      <stop offset="100%" stop-color="{t["bg1"]}" />
    </linearGradient>
    <radialGradient id="feat-tools-glow-{mode}" cx="8%" cy="14%" r="55%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{glow_op}" />
      <stop offset="65%" stop-color="{t["accent"]}" stop-opacity="0.03" />
      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="feat-tools-rim-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["rim_top"]}" stop-opacity="{t["rim_top_op"]}" />
      <stop offset="45%" stop-color="{t["rim_mid"]}" stop-opacity="{t["rim_mid_op"]}" />
      <stop offset="100%" stop-color="{t["rim_bot"]}" stop-opacity="{t["rim_bot_op"]}" />
    </linearGradient>
    <linearGradient id="feat-tools-spec-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="25%" stop-color="#FFFFFF" stop-opacity="{t["specular_op"]}" />
      <stop offset="75%" stop-color="#FFFFFF" stop-opacity="0.14" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
  </defs>

  <g clip-path="url(#clip-feat-tools-{mode})">
    <rect x="0" y="0" width="840" height="156" fill="url(#feat-tools-bg-{mode})" />
    <rect x="0" y="0" width="840" height="156" fill="url(#feat-tools-glow-{mode})" />
    <line x1="24" y1="1.2" x2="816" y2="1.2" stroke="url(#feat-tools-spec-{mode})" stroke-width="1" />

    <!-- Top meta row -->
    <text x="28" y="34" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="0.6">[ 06 · WEB SUITE ]</text>

    <rect x="164" y="19" width="110" height="22" rx="11" fill="{t["badge_bg"]}" fill-opacity="{t["badge_bg_op"]}" stroke="{t["badge_stroke"]}" stroke-opacity="{t["badge_stroke_op"]}" stroke-width="1" />
    <circle cx="177" cy="30" r="3.2" fill="{t["emerald"]}" />
    <text x="186" y="34" fill="{t["badge_text"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">NEW · 59 TOOLS</text>

    <!-- Right action hint -->
    <text x="812" y="34" fill="{t["text_muted"]}" font-family="{FONT_MONO}" font-size="11" text-anchor="end">tools.ncxiaofeng.top ↗</text>

    <!-- Title & description -->
    <text x="28" y="68" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700">小枫工具箱 · FengTools</text>
    <text x="28" y="95" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">即开即用的全能在线工具箱 · 旗舰 EXIF 摄影相框水印（52 官方品牌标 + MozJPEG 无损）、图片/PDF/开发工具与实时天气汇率热闻</text>

    <!-- Pills -->
    <g>
      {pills_svg}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="839" height="155" rx="18" ry="18" fill="none" stroke="url(#feat-tools-rim-{mode})" stroke-width="1" />
</svg>
'''


def main() -> None:
    bento_specs = [
        (
            "card-queming",
            "[ 02 · ANDROID ]",
            "emerald",
            "雀鸣 · Queming",
            "纯原生 Kotlin 零依赖国风木刻版画风本地联机棋牌，",
            "含斗地主/麻将/掼蛋/肉鸽10大玩法，LAN/蓝牙直连。",
            ["Kotlin", "10 大玩法", "LAN / BT"],
            "v3.3.0",
        ),
        (
            "card-xiaoqiu",
            "[ 03 · LEDGER ]",
            "rose",
            "小秋记账 · XiaoQiuLedger",
            "坚持数据归属个人的极简复式记账工具，支持本地分片",
            "存储 + 坚果云 WebDAV 同步与微信 XLSX 账单解析。",
            ["JavaScript", "WebDAV", "复式引擎"],
            "v2.0.1",
        ),
        (
            "card-autostakkert",
            "[ 04 · TOOLCHAIN ]",
            "accent",
            "AutoStakkert4_cn",
            "天文行星叠加软件 AutoStakkert!4 的自动化汉化补丁",
            "与本地化工具链，轻量无侵入，便于版本跟随更新。",
            ["Python", "自动化汉化", "天文工具"],
            "Python",
        ),
        (
            "card-dl",
            "[ 05 · DISTRIBUTION ]",
            "violet",
            "dl-ncxiaofeng",
            "冻小梨与雀鸣国内高速下载页及 AltStore / SideStore",
            "iOS 自签源站，接入 GitHub Actions 自动同步发布。",
            ["HTML", "AltStore 源", "R2 + EO 同步"],
            "dl.ncxiaofeng.top",
        ),
        (
            "card-arcade",
            "[ 07 · WEB ARCADE ]",
            "blue",
            "小枫游乐场 · Arcade",
            "即开即玩的在线桌游、经典街机与 2D 木筏生存合集，",
            "涵盖 UNO、阿瓦隆、雪岭飞驰/孤筏纪元/荒野冲坡等 36 款游戏。",
            ["React", "36 款游戏", "PWA"],
            "play.ncxiaofeng.top",
        ),
        (
            "card-nanhan",
            "[ 08 · KOREAN PWA ]",
            "rose",
            "南韩小虫 · 韩语学习",
            "面向中文母语者的韩语学习 PWA，集成 KRDict 官方词库、",
            "四十音描红、六大音变活用专项与 Cloudflare D1 云同步。",
            ["React 19", "KRDict", "D1 同步"],
            "kr.ncxiaofeng.top",
        ),
    ]

    for mode in ("dark", "light"):
        (OUT_DIR / f"banner-{mode}.svg").write_text(render_banner(mode), encoding="utf-8")
        (OUT_DIR / f"card-campuspocket-{mode}.svg").write_text(render_featured_card(mode), encoding="utf-8")
        (OUT_DIR / f"card-fengtools-{mode}.svg").write_text(render_featured_tools_card(mode), encoding="utf-8")
        (OUT_DIR / f"stack-{mode}.svg").write_text(render_stack_matrix(mode), encoding="utf-8")
        for stem, tag, accent, title, l1, l2, pills, meta in bento_specs:
            svg = render_bento_card(stem, mode, tag, accent, title, l1, l2, pills, meta)
            (OUT_DIR / f"{stem}-{mode}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated {len(list(OUT_DIR.glob('*.svg')))} SVG assets in {OUT_DIR}")


if __name__ == "__main__":
    main()
