# Inline SVG Chart Patterns for Consulting Slides

Use these patterns to build presentation-ready charts, diagrams, and flowcharts as inline SVG within a single HTML file. No external libraries, no Mermaid runtime, no JavaScript required. All patterns are responsive via `viewBox` and `style="width:100%;max-height:NNpx;"`.

## Design tokens (match Strategy Consulting preset)

```
background:    #ffffff   --bg
card bg:       #f7f8fa   --bg-card
zone bg:       #eef2f7   --bg-accent
border/axis:   #c8d1dc   --divider
text:          #1a2b4a   --text
muted text:    #6b7a90   --text-muted
navy accent:   #1b3a6b   --accent
blue light:    #3366a8   --accent-light
green:         #2e7d5b   --positive
red:           #c0392b   --negative
highlight:     #f0c850   --highlight (gates, callouts)
font:          Inter, system-ui, sans-serif
```

Partner brand colors:
- Munich Re:  `#003781` (primary navy)
- Prudential: `#ED1C2E` (red)
- TTB:        `#081B38` (navy) / `#E8A42A` (orange accent)

---

## 1. Process flow (horizontal, 4–5 steps)

```html
<svg viewBox="0 0 590 155" style="width:100%;max-height:155px;" role="img" aria-label="[describe the process]">
  <!-- Box 1 -->
  <rect x="8" y="45" width="110" height="55" rx="4" fill="#1b3a6b"/>
  <text x="63" y="70" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11" font-weight="700" fill="white">Step 1</text>
  <text x="63" y="85" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" fill="#c8d1dc">Owner · context</text>
  <!-- Volume label above box -->
  <text x="63" y="35" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="13" font-weight="700" fill="#1b3a6b">750</text>
  <text x="63" y="45" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#6b7a90">unit / period</text>

  <!-- Arrow between boxes -->
  <line x1="118" y1="72" x2="140" y2="72" stroke="#c8d1dc" stroke-width="1.5"/>
  <polygon points="140,67 150,72 140,77" fill="#c8d1dc"/>

  <!-- Gap/issue callout (optional, red dashed box floating between steps) -->
  <rect x="122" y="88" width="26" height="26" rx="3" fill="#c0392b" fill-opacity="0.08"
        stroke="#c0392b" stroke-width="1" stroke-dasharray="3,2"/>
  <text x="135" y="100" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" font-weight="700" fill="#c0392b">300</text>
  <text x="135" y="110" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#c0392b">gap</text>

  <!-- Box 2 (repeat for each step, x += 148 each time) -->
  <!-- ... -->

  <!-- Bottom caption -->
  <text x="295" y="150" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" fill="#c0392b">
    Explanatory note about gap or issue
  </text>
</svg>
```

**Spacing guide for 4 steps in 590px:**
- Box 1: x=8, Box 2: x=158, Box 3: x=308, Box 4: x=458
- Box width=110, arrow gap=38 (line x1=118→140, then box at 150)

---

## 2. Architecture zone diagram (3 parties)

```html
<svg viewBox="0 0 620 210" style="width:100%;max-height:210px;" role="img" aria-label="[describe architecture]">
  <!-- Define arrowhead markers -->
  <defs>
    <marker id="arr-blue" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#3366a8"/>
    </marker>
    <marker id="arr-red" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#c0392b"/>
    </marker>
    <marker id="arr-green" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#2e7d5b"/>
    </marker>
  </defs>

  <!-- Zone A (widest — primary execution environment) -->
  <rect x="4" y="28" width="230" height="174" rx="5" fill="#eef2f7" stroke="#1b3a6b" stroke-width="1.5"/>
  <!-- Zone A header band -->
  <rect x="4" y="28" width="230" height="22" rx="5" fill="#1b3a6b"/>
  <rect x="4" y="41" width="230" height="9" fill="#1b3a6b"/>
  <text x="119" y="43" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="white" letter-spacing="0.05em">PARTY A</text>
  <!-- Zone A items (item row pattern: rect + text) -->
  <rect x="14" y="58" width="206" height="20" rx="3" fill="#1b3a6b"/>
  <text x="117" y="72" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" fill="white">Item description</text>
  <!-- (repeat for more items at y+=24) -->

  <!-- Zone B (centre) -->
  <rect x="248" y="28" width="168" height="174" rx="5" fill="#fff5f5" stroke="#c0392b" stroke-width="1.5"/>
  <rect x="248" y="28" width="168" height="22" rx="5" fill="#c0392b"/>
  <rect x="248" y="41" width="168" height="9" fill="#c0392b"/>
  <text x="332" y="43" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="white" letter-spacing="0.05em">PARTY B</text>

  <!-- Zone C (right) -->
  <rect x="430" y="28" width="186" height="174" rx="5" fill="#f5f9f5" stroke="#2e7d5b" stroke-width="1.5"/>
  <rect x="430" y="28" width="186" height="22" rx="5" fill="#2e7d5b"/>
  <rect x="430" y="41" width="186" height="9" fill="#2e7d5b"/>
  <text x="523" y="43" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="white" letter-spacing="0.05em">PARTY C</text>

  <!-- Data flow arrows (elbow routes for clean orthogonal lines) -->
  <!-- C → A: arc over top -->
  <path d="M 430 55 L 400 10 L 120 10 L 120 28" fill="none"
        stroke="#2e7d5b" stroke-width="1.5" stroke-dasharray="5,3" marker-end="url(#arr-green)"/>
  <rect x="225" y="2" width="140" height="14" rx="2" fill="#f5f9f5"/>
  <text x="295" y="12" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" fill="#2e7d5b" font-weight="600">Label for this flow</text>
  <!-- A → B: horizontal right -->
  <path d="M 234 95 L 248 95" fill="none" stroke="#3366a8" stroke-width="1.2"
        stroke-dasharray="4,3" marker-end="url(#arr-blue)"/>
  <!-- B → A: return below -->
  <path d="M 248 112 L 234 112" fill="none" stroke="#c0392b" stroke-width="1.2"
        stroke-dasharray="4,3" marker-end="url(#arr-red)"/>
  <!-- B ↔ C: horizontal -->
  <path d="M 416 88 L 430 88" fill="none" stroke="#c0392b" stroke-width="1.2"
        stroke-dasharray="4,3" marker-end="url(#arr-red)"/>
</svg>
```

**Key rules:**
- Each zone is a colored rectangle with a header band (rect + rect for rounded-top flat-bottom)
- Items inside zones: `<rect>` for background, `<text>` centered inside
- Never route an arrow diagonally — use L-shaped paths
- Label arcs in a small `<rect>` + `<text>` opaque mask at the arc midpoint

---

## 3. Gantt timeline (phases with gate diamonds)

```html
<svg viewBox="0 0 620 188" style="width:100%;max-height:188px;" role="img" aria-label="[describe timeline]">
  <!-- Column headers (months/periods) -->
  <text x="162" y="14" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" fill="#6b7a90">Period 1</text>
  <!-- (repeat for each period) -->

  <!-- Vertical grid lines -->
  <line x1="213" y1="18" x2="213" y2="175" stroke="#eef2f7" stroke-width="1"/>
  <!-- (repeat for each period boundary) -->

  <!-- Phase row: label (left) + bar (right) + gate diamond (at bar end) -->
  <!-- Row 1 -->
  <text x="4" y="39" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="#1a2b4a">Phase name</text>
  <text x="4" y="51" font-family="Inter,system-ui,sans-serif" font-size="8.5" fill="#6b7a90">Owner</text>
  <rect x="114" y="22" width="97" height="34" rx="3" fill="#1b3a6b"/>
  <text x="162" y="38" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" fill="white">Key deliverable 1</text>
  <text x="162" y="50" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8.5" fill="#c8d1dc">Key deliverable 2</text>
  <!-- Gate diamond (at bar right edge) -->
  <polygon points="211,38 219,30 227,38 219,46" fill="#f0c850" stroke="#c8a000" stroke-width="0.75"/>
  <text x="219" y="62" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#c8a000">Gate 1</text>

  <!-- Legend -->
  <polygon points="560,170 566,164 572,170 566,176" fill="#f0c850" stroke="#c8a000" stroke-width="0.75"/>
  <text x="575" y="173" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#6b7a90">= Steering gate</text>
</svg>
```

**Row positions (4 rows in 188px viewBox):**
- Row 1 bar: y=22, center y=39
- Row 2 bar: y=72, center y=89
- Row 3 bar: y=120, center y=137
- Row 4: label only (outcome text)

---

## 4. Waterfall / value bridge chart

```html
<svg viewBox="0 0 620 170" style="width:100%;max-height:170px;" role="img" aria-label="[describe value bridge]">
  <!-- Y-axis label and grid lines -->
  <text x="4" y="12" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#6b7a90">Unit (e.g. THB M)</text>
  <line x1="60" y1="20" x2="610" y2="20" stroke="#eef2f7" stroke-width="1"/>
  <text x="55" y="23" text-anchor="end" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#6b7a90">150</text>
  <!-- (add more grid lines for other values) -->
  <line x1="60" y1="134" x2="610" y2="134" stroke="#c8d1dc" stroke-width="1.5"/>
  <text x="55" y="137" text-anchor="end" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#6b7a90">0</text>

  <!-- Bars: each bar is a rect + value label above + axis label below -->
  <!-- Baseline bar -->
  <rect x="70" y="109" width="60" height="25" rx="2" fill="#c8d1dc"/>
  <text x="100" y="104" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" font-weight="700" fill="#6b7a90">VALUE</text>
  <text x="100" y="148" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#6b7a90">Label</text>

  <!-- Connector line between bars -->
  <line x1="130" y1="121" x2="150" y2="121" stroke="#c8d1dc" stroke-width="1" stroke-dasharray="3,2"/>

  <!-- Uplift bar (rests on top of baseline bar) -->
  <rect x="150" y="84" width="70" height="25" rx="2" fill="#3366a8" fill-opacity="0.6"/>
  <text x="185" y="79" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" font-weight="700" fill="#3366a8">+VALUE</text>
  <text x="185" y="148" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#3366a8">Driver</text>

  <!-- Operator symbols between bars -->
  <text x="300" y="105" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="14" fill="#6b7a90">×</text>
  <text x="300" y="118" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#6b7a90">multiplier</text>

  <!-- Total bar (highlighted) -->
  <rect x="430" y="20" width="80" height="114" rx="2" fill="#f0c850" fill-opacity="0.6" stroke="#c8a000" stroke-width="1"/>
  <text x="470" y="15" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="#8a6600">TOTAL</text>
  <text x="470" y="148" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#8a6600">Result label</text>
</svg>
```

**Y-axis mapping (170px viewBox, 0-150 range):**
- y_pixel = 134 - (value / 150 × 114)
- e.g. value=50 → y=134-(38)=96; bar height = 134-96=38

---

## 5. KPI scorecard cards (CSS grid)

```html
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.6rem;">
  <div style="border:1.5px solid #1b3a6b;border-radius:5px;padding:0.6rem 0.75rem;background:#eef2f7;">
    <div style="font-size:0.72rem;font-weight:700;color:#1b3a6b;letter-spacing:0.04em;text-transform:uppercase;margin-bottom:0.3rem;">KPI Label</div>
    <div style="font-size:0.9rem;font-weight:700;color:#1a2b4a;margin-bottom:0.3rem;">KPI Name</div>
    <!-- Progress bar: fill width = baseline%, total = 100% = target -->
    <div style="flex:1;background:#c8d1dc;border-radius:3px;height:10px;margin-bottom:0.4rem;">
      <div style="width:50%;background:#1b3a6b;height:10px;border-radius:3px;"></div>
    </div>
    <div style="display:flex;justify-content:space-between;font-size:0.72rem;">
      <span style="color:#6b7a90;">Baseline: <strong>VALUE</strong></span>
      <span style="color:#1b3a6b;font-weight:700;">Target: VALUE</span>
    </div>
    <div style="font-size:0.68rem;color:#6b7a90;margin-top:0.3rem;">Measurement method and sample size</div>
  </div>
  <!-- Repeat for each KPI -->
</div>
```

---

## 6. Three-arm RCT visual

```html
<svg viewBox="0 0 620 164" style="width:100%;max-height:164px;" role="img" aria-label="Three-arm randomised trial design">
  <!-- Input box (left) -->
  <rect x="10" y="52" width="110" height="60" rx="4" fill="#1b3a6b"/>
  <text x="65" y="75" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="white">N = X,XXX</text>
  <text x="65" y="89" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" fill="#c8d1dc">Eligible prospects</text>
  <text x="65" y="102" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" fill="#93aad0">Randomised blocks</text>

  <!-- Branching lines to 3 arms -->
  <line x1="120" y1="82" x2="150" y2="30" stroke="#c8d1dc" stroke-width="1.2"/>
  <line x1="120" y1="82" x2="150" y2="82" stroke="#c8d1dc" stroke-width="1.2"/>
  <line x1="120" y1="82" x2="150" y2="134" stroke="#c8d1dc" stroke-width="1.2"/>

  <!-- Arm A (top): Control -->
  <rect x="150" y="10" width="140" height="40" rx="3" fill="#c8d1dc"/>
  <text x="220" y="27" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="#1a2b4a">Arm A — Control</text>
  <text x="220" y="41" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" fill="#6b7a90">Current process (baseline)</text>

  <!-- Arm B (middle): Intervention 1 -->
  <rect x="150" y="62" width="140" height="40" rx="3" fill="#3366a8"/>
  <text x="220" y="79" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="white">Arm B — Intervention 1</text>

  <!-- Arm C (bottom): Intervention 2 -->
  <rect x="150" y="114" width="140" height="40" rx="3" fill="#1b3a6b"/>
  <text x="220" y="131" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="700" fill="white">Arm C — Intervention 2</text>

  <!-- Target labels (right of arm boxes) -->
  <!-- Comparison outcome boxes and arrows (see bancassurance example) -->

  <!-- Common instrument band (bottom) -->
  <rect x="10" y="156" width="600" height="8" rx="2" fill="#f0c850" fill-opacity="0.4" stroke="#c8a000" stroke-width="0.75"/>
  <text x="310" y="163" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="8" fill="#8a6600">Common measurement instrument across all arms</text>
</svg>
```

---

## Checklist before shipping a visual exhibit

- [ ] `viewBox` is set; SVG has `style="width:100%;max-height:NNpx;"`
- [ ] All `<text>` has `font-family="Inter,system-ui,sans-serif"`
- [ ] All data values are labelled directly on the diagram (no floating legends that require lookup)
- [ ] Dashed arrows = one-way data share or one-time event; solid arrows = ongoing operational flow
- [ ] Gate diamonds filled with `#f0c850` (highlight gold) — not any other colour
- [ ] Zone backgrounds use the palette above — do not introduce new colors
- [ ] `role="img"` and `aria-label` on every SVG
- [ ] Marker IDs are unique per slide (prefix with slide number if needed: `id="s14-arr-blue"`)
- [ ] Progress bars: bar width is percentage of container (50% = halfway to target)
- [ ] Source line (`<p class="sc-source">`) below every SVG citing evidence IDs
