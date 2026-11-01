"""
Deterministic KaTeX Math Formatter for Markdown Exporters (`markdown_katex_utils.py`).

Converts plain-text / Unicode / ASCII mathematical formulas, subscripts, superscripts,
Greek symbols, and inequalities from shared UI/JSON dictionaries into strict,
GFM-safe KaTeX (`$...$`) expressions without mutating HTML/JSON data sources,
URLs, or code identifiers.
"""

from __future__ import annotations

import re
from typing import Dict, List

# Exact backtick-wrapped math expressions that should become inline KaTeX `$...$`
BACKTICK_TO_KATEX: Dict[str, str] = {
    "I²R": r"$I^2R$",
    "EF / NIR / ψ_proc": r"$\text{EF} / \text{NIR} / \psi_{\text{proc}}$",
    "≤3×80 A": r"$\le 3\times 80\text{ A}$",
    "≤ 3×80 A": r"$\le 3\times 80\text{ A}$",
    "<=3x80 A": r"$\le 3\times 80\text{ A}$",
    "<= 3x80 A": r"$\le 3\times 80\text{ A}$",
    ">3×80 A": r"$> 3\times 80\text{ A}$",
    "> 3×80 A": r"$> 3\times 80\text{ A}$",
    ">3x80 A": r"$> 3\times 80\text{ A}$",
    "> 3x80 A": r"$> 3\times 80\text{ A}$",
    "≤ 3×80 A at 230/400 V": r"$\le 3\times 80\text{ A at }230/400\text{ V}$",
    "3×25 A": r"$3\times 25\text{ A}$",
    "3×35 A": r"$3\times 35\text{ A}$",
    "kW_contracted": r"$\text{kW}_{\text{contracted}}$",
    "kW_max/month": r"$\text{kW}_{\max}/\text{month}$",
    "N-1": r"$N-1$",
    "H_eq = 1,884 h/yr": r"$H_{\text{eq}} = 1{,}884\text{ h/yr}$",
    "H_eq < 50 h/yr": r"$H_{\text{eq}} < 50\text{ h/yr}$",
    "50 ≤ H_eq ≤ 400 h/yr": r"$50 \le H_{\text{eq}} \le 400\text{ h/yr}$",
    "H_eq > 400 h/yr": r"$H_{\text{eq}} > 400\text{ h/yr}$",
    "≤52%": r"$\le 52\%$",
    "≥85%": r"$\ge 85\%$",
    "<30%": r"$< 30\%$",
    "<10": r"$< 10$",
    ">20%": r"$> 20\%$",
    ">50%": r"$> 50\%$",
    ">87%": r"$> 87\%$",
    "≥100 kVA": r"$\ge 100\text{ kVA}$",
    "≥1 MW": r"$\ge 1\text{ MW}$",
    "≥7,446 h/yr": r"$\ge 7{,}446\text{ h/yr}$",
    "≤1.2 p.u.": r"$\le 1.2\text{ p.u.}$",
    "cos φ ≈ 0.95": r"$\cos\varphi \approx 0.95$",
    "η_LHV ≈ 65%": r"$\eta_{\text{LHV}} \approx 65\%$",
    "T_amb ≤ -2 °C": r"$T_{\text{amb}} \le -2\,^\circ\text{C}$",
    "T < -2 °C": r"$T < -2\,^\circ\text{C}$",
    "-10 °C": r"$-10\,^\circ\text{C}$",
    "+5 °C": r"$+5\,^\circ\text{C}$",
    "140 °C": r"$140\,^\circ\text{C}$",
    "0.00 hours > 140 °C": r"$0.00\text{ hours} > 140\,^\circ\text{C}$",
    ">253 V": r"$> 253\text{ V}$",
    ">253.0 V": r"$> 253.0\text{ V}$",
    "<207 V": r"$< 207\text{ V}$",
    "49.8 MW_e": r"$49.8\text{ MW}_{\text{e}}$",
    "64.9 MW_e": r"$64.9\text{ MW}_{\text{e}}$",
    "114.7 MW_e": r"$114.7\text{ MW}_{\text{e}}$",
    "139 Mm³/yr": r"$139\text{ Mm}^3/\text{yr}$",
    "H₂": r"$\text{H}_2$",
    "220 kt CO₂": r"$220\text{ kt CO}_2$",
    "coincidence ≈ 0.85–1.00": r"$\gamma_{\text{coinc}} \approx 0.85\text{--}1.00$",
    "150–630 mm²": r"$150\text{--}630\text{ mm}^2$",
    "240 mm² Al XLPE": r"$240\text{ mm}^2\text{ Al XLPE}$",
    "230 V ±10%": r"$230\text{ V} \pm 10\%$",
    "±8–10%": r"$\pm 8\text{--}10\%$",
    "±350 V / 700 V": r"$\pm 350\text{ V} / 700\text{ V}$",
    "10.0 Ω → 40.0 Ω": r"$10.0\,\Omega \to 40.0\,\Omega$",
    "10 → 20 kV": r"$10 \to 20\text{ kV}$",
    "I_max = 410 A": r"$I_{\max} = 410\text{ A}$",
    "Z_base": r"$Z_{\text{base}}$",
    "P(U)": r"$P(U)$",
    "Q(U)": r"$Q(U)$",
    "Gini = 0.711": r"$\text{Gini} = 0.711$",
    "Gini = 0.880": r"$\text{Gini} = 0.880$",
    "Gini ≈ 0.70": r"$\text{Gini} \approx 0.70$",
    "AERIUS = 0.00 mol N/ha/yr": r"$\text{AERIUS} = 0.00\text{ mol N/ha/yr}$",
    "3.25×": r"$3.25\times$",
    "3.86×": r"$3.86\times$",
    "2.50×": r"$2.50\times$",
    "4×": r"$4\times$",
}

# Bare snake_case / schema identifiers that should be code-wrapped in prose so GFM never italicizes `_`
BARE_CODE_IDENTIFIERS = (
    "gebiedsindelingen:provincie_gegeneraliseerd",
    "provincie_gegeneraliseerd",
    "nl_provinces_pdok_cbs_2024.json",
    "nl_provinces_pdok_cbs_2024",
    "congestie_pc6.csv",
    "tennetcongestie.csv",
    "voedingsgebieden.csv",
    "stations_matrix",
    "est_existing_load_mw_range",
    "existing_load_mw_est",
    "TenneT_EHV_HS_Direct",
    "Private_GDS_TenneT_Coupled",
    "Mixed_TenneT_HS_and_Enexis_MS",
    "Enexis_MS_Primary",
    "HS_MS_station",
    "MS_LS_station",
    "MS_verbinding",
    "LS_verbinding",
    "MS_station",
    "LS_station",
    "<STATION_CODE>-a",
    "<STATION_CODE>-o",
    "NB-<CODE>-i1",
    "<CODE>-i1",
    "NB-MSK-i1",
    "E_TIE_4_5",
    "E_RING_2_3",
    "len(provinces) == 12",
    "ZLH-a",
    "MDK-a",
    "BUGG-a",
    "ZLH-o",
    "VENR-o",
    "OMD-a",
)


def katexify_md(text: str, *, escape_pipes_for_table: bool = False) -> str:
    """Upgrades plain-text/Unicode math in Markdown text to strict KaTeX `$...$`."""
    if not text:
        return text

    stash: List[str] = []

    def put(frag: str) -> str:
        idx = len(stash)
        stash.append(frag)
        return f"\x00KTX{idx}\x00"

    s = text

    # 0. Stash fenced code blocks (e.g., ```mermaid ... ```) and display math blocks $$...$$ untouched
    s = re.sub(r"```[\s\S]*?```", lambda m: put(m.group(0)), s)
    s = re.sub(r"\$\$[\s\S]*?\$\$", lambda m: put(m.group(0)), s)

    # 1. Convert known math-only backtick spans directly into stashed KaTeX, stash all other `code` spans
    def _handle_code(m: re.Match[str]) -> str:
        inner = m.group(1)
        if inner in BACKTICK_TO_KATEX:
            return put(BACKTICK_TO_KATEX[inner])
        return put(m.group(0))

    s = re.sub(r"`([^`\n]+)`", _handle_code, s)

    # 2. Stash existing inline math `$...$` (fixing any raw table pipe or en-dash inside if present)
    def _handle_existing_math(m: re.Match[str]) -> str:
        expr = m.group(1).replace("–", r"\text{--}")
        if escape_pipes_for_table and re.search(r"(?<!\\)\|", expr):
            # Replace paired |x| with \lvert x \rvert
            expr = re.sub(r"(?<!\\)\|([^|]+?)(?<!\\)\|", r"\\lvert \1 \\rvert", expr)
        return put(f"${expr}$")

    s = re.sub(r"(?<!\\)\$(?!\$)([^$\n]+?)(?<!\\)\$", _handle_existing_math, s)

    # 3. Protect URL targets inside Markdown links `[label](url)` while allowing `label` to be katexified!
    s = re.sub(r"\]\(([^)\n]+)\)", lambda m: "](" + put(m.group(1)) + ")", s)
    # Also stash bare https://... URLs
    s = re.sub(r"https?://[^\s)\]>]+", lambda m: put(m.group(0)), s)

    # 4. Wrap bare snake_case schema/GIS identifiers in `backticks` so `_` never triggers GFM emphasis
    for ident in BARE_CODE_IDENTIFIERS:
        if ident in s:
            s = re.sub(
                rf"(?<![A-Za-z0-9_`./:-]){re.escape(ident)}(?![A-Za-z0-9_`.])",
                lambda m: put(f"`{m.group(0)}`"),
                s,
            )

    # 5. Convert multi-symbol equations & physics expressions into strict KaTeX `$...$`
    exact_math_phrases = [
        ("P_verlies = |I|²·R", r"$P_{\text{verlies}} = \lvert I \rvert^2 R$"),
        (r"P_verlies = \|I\|²·R", r"$P_{\text{verlies}} = \lvert I \rvert^2 R$"),
        ("P_loss = |I|²·R", r"$P_{\text{loss}} = \lvert I \rvert^2 R$"),
        (r"P_loss = \|I\|²·R", r"$P_{\text{loss}} = \lvert I \rvert^2 R$"),
        ("P = |I|²·R", r"$P = \lvert I \rvert^2 R$"),
        (r"P = \|I\|²·R", r"$P = \lvert I \rvert^2 R$"),
        ("|I| = sqrt(P^2+Q^2)/V", r"$\lvert I \rvert = \sqrt{P^2 + Q^2}/V$"),
        (r"\|I\| = sqrt(P^2+Q^2)/V", r"$\lvert I \rvert = \sqrt{P^2 + Q^2}/V$"),
        ("|I| = √(P²+Q²)/V", r"$\lvert I \rvert = \sqrt{P^2 + Q^2}/V$"),
        (r"\|I\| = √(P²+Q²)/V", r"$\lvert I \rvert = \sqrt{P^2 + Q^2}/V$"),
        ("S = √(P² + Q²)", r"$S = \sqrt{P^2 + Q^2}$"),
        ("S = √(P²+Q²)", r"$S = \sqrt{P^2 + Q^2}$"),
        ("(P_ij, Q_ij, |V_i|², |I_ij|²)", r"$(P_{ij}, Q_{ij}, \lvert V_i \rvert^2, \lvert I_{ij} \rvert^2)$"),
        (r"(P_ij, Q_ij, \|V_i\|², \|I_ij\|²)", r"$(P_{ij}, Q_{ij}, \lvert V_i \rvert^2, \lvert I_{ij} \rvert^2)$"),
        ("v_i = |V_i|²", r"$v_i = \lvert V_i \rvert^2$"),
        (r"v_i = \|V_i\|²", r"$v_i = \lvert V_i \rvert^2$"),
        ("ℓ_ij = |I_ij|²", r"$\ell_{ij} = \lvert I_{ij} \rvert^2$"),
        (r"ℓ_ij = \|I_ij\|²", r"$\ell_{ij} = \lvert I_{ij} \rvert^2$"),
        ("P_ij, Q_ij", r"$P_{ij}, Q_{ij}$"),
        ("|V|/V_nom", r"$\lvert V \rvert / V_{\text{nom}}$"),
        (r"\|V\|/V_nom", r"$\lvert V \rvert / V_{\text{nom}}$"),
        ("dV_N = Z_N(I_a+I_b+I_c)", r"$\Delta V_N = Z_N(I_a + I_b + I_c)$"),
        ("I_N^2*R_N", r"$I_N^2 R_N$"),
        ("d_A != d_B", r"$\delta_A \ne \delta_B$"),
        ("Δδ ≠ 0", r"$\Delta\delta \ne 0$"),
        ("tau_oil ~ 150-210 min", r"$\tau_{\text{oil}} \approx 150\text{--}210\text{ min}$"),
        ("τ_oil ≈ 150–210 min", r"$\tau_{\text{oil}} \approx 150\text{--}210\text{ min}$"),
        ("V_aging(t) <= 1.0", r"$V_{\text{aging}}(t) \le 1.0$"),
        ("sgn(P_0)*PTDF_e,v", r"$\operatorname{sgn}(P_0)\,\text{PTDF}_{e,v}$"),
        ("0.0 <= psi < 0.95", r"$0.0 \le \psi_{\text{proc}} < 0.95$"),
        ("t/24 = 6/24 = 25%", r"$t/24 = 6/24 = 25\%$"),
        ("cos(52,145°) = 0,6137", r"$\cos(52{,}145^\circ) = 0{,}6137$"),
        ("cos(52.145°N) = 0.6137", r"$\cos(52.145^\circ\text{N}) = 0.6137$"),
        ("cos 52.145 deg", r"$\cos(52.145^\circ)$"),
        ("φ₀ = 52.145°N", r"$\varphi_0 = 52.145^\circ\text{N}$"),
        ("-5 to +5 C vs. 20 C", r"$-5\text{ to }+5\,^\circ\text{C vs. }20\,^\circ\text{C}$"),
        ("1.250 V DC × 3.000 A = 3,75 MW", r"$1{,}250\text{ V}_{\text{DC}} \times 3{,}000\text{ A} = 3{,}75\text{ MW}$"),
        ("+/-350/700 V", r"$\pm 350/700\text{ V}$"),
        ("+/-350/700V", r"$\pm 350/700\text{ V}$"),
        ("±350/700 V", r"$\pm 350/700\text{ V}$"),
        ("+/-8–10%", r"$\pm 8\text{--}10\%$"),
        ("±8–10%", r"$\pm 8\text{--}10\%$"),
        ("±10%", r"$\pm 10\%$"),
        ("kg CO2 / GJ_LHV", r"$\text{kg CO}_2/\text{GJ}_{\text{LHV}}$"),
        ("156.2°C -> 77.3°C", r"$156.2\,^\circ\text{C} \to 77.3\,^\circ\text{C}$"),
        ("112.8% -> 67.5%", r"$112.8\% \to 67.5\%$"),
        ("204.0 -> 95.0 kW", r"$204.0 \to 95.0\text{ kW}$"),
        ("85->200 MVA", r"$85 \to 200\text{ MVA}$"),
        ("85→200 MVA", r"$85 \to 200\text{ MVA}$"),
        ("10 -> 100–120/yr", r"$10 \to 100\text{--}120/\text{yr}$"),
        ("10->120/yr", r"$10 \to 120/\text{yr}$"),
        ("10→120/yr", r"$10 \to 120/\text{yr}$"),
        ("110/150 kV → 10/20 kV", r"$110/150\text{ kV} \to 10/20\text{ kV}$"),
        ("10 kV -> 20 kV", r"$10\text{ kV} \to 20\text{ kV}$"),
        ("10 kV → 20 kV", r"$10\text{ kV} \to 20\text{ kV}$"),
        ("10->20 kV", r"$10 \to 20\text{ kV}$"),
        ("ZLH <-> ZLF", r"$\text{ZLH} \leftrightarrow \text{ZLF}$"),
        ("ZLH ↔ ZLF", r"$\text{ZLH} \leftrightarrow \text{ZLF}$"),
        ("H_eq <= 100.7 h", r"$H_{\text{eq}} \le 100.7\text{ h}$"),
        ("H_eq > 400 h/yr", r"$H_{\text{eq}} > 400\text{ h/yr}$"),
        ("H_eq > 400 h", r"$H_{\text{eq}} > 400\text{ h}$"),
        ("H_eq < 50 h/yr", r"$H_{\text{eq}} < 50\text{ h/yr}$"),
        ("T < -2°C", r"$T < -2\,^\circ\text{C}$"),
        ("T < -2 °C", r"$T < -2\,^\circ\text{C}$"),
        ("<-2°C", r"$< -2\,^\circ\text{C}$"),
        ("P(U)/Q(U)", r"$P(U)/Q(U)$"),
        ("cos φ ≈ 0.95", r"$\cos\varphi \approx 0.95$"),
        ("cos(phi)", r"$\cos\varphi$"),
        ("cos φ", r"$\cos\varphi$"),
        ("COP ≈ 0,99", r"$\text{COP} \approx 0{,}99$"),
        ("I^2R", r"$I^2R$"),
        ("I²R", r"$I^2R$"),
        ("10⁶ W", r"$10^6\text{ W}$"),
    ]
    for raw_pat, ktx in exact_math_phrases:
        if raw_pat in s:
            s = s.replace(raw_pat, put(ktx))

    # Regex-based mathematical expressions (ordered most-specific to least-specific)
    regex_math_rules = [
        # Schema validation gate formulas in DS-01..DS-03
        (
            r">=\s*0\.0;\s*sum across (\d+) rows == ([\d,]+(?:\.\d+)?)\s*MW",
            lambda m: put(rf"$\ge 0.0$; sum across ${m.group(1)}$ rows $= {m.group(2).replace(',', '{,}')}\text{{ MW}}$"),
        ),
        (
            r">=\s*0;\s*sum == ([\d,]+)\s*MWh",
            lambda m: put(rf"$\ge 0$; sum $= {m.group(1).replace(',', '{,}')}\text{{ MWh}}$"),
        ),
        (r">=\s*0;\s*sum == 9,640\s*MW", lambda _: put(r"$\ge 0$; sum $= 9{,}640\text{ MW}$")),
        (r">=\s*50\.0\s*kg/GJ", lambda _: put(r"$\ge 50.0\text{ kg/GJ}$")),
        (r">\s*0;\s*falls inside", lambda _: put(r"$> 0$; falls inside")),
        # Frost-peak temperature inequality (must run BEFORE generic <=2)
        (r"(?:<=|≤)\s*2\s*°?C(?![A-Za-z0-9])", lambda _: put(r"$\le 2\,^\circ\text{C}$")),
        # Fuse / connection ratings: <= 3x80 A, ≤3×80 A, >3x80 A, 3x25 A, 3×80 A, 3×80 ampère
        (r"(?:<=|≤)\s*3\s*[x×]\s*80\s*A(?![A-Za-z0-9])", lambda _: put(r"$\le 3\times 80\text{ A}$")),
        (r">\s*3\s*[x×]\s*80\s*A(?![A-Za-z0-9])", lambda _: put(r"$> 3\times 80\text{ A}$")),
        (r"(?<![A-Za-z0-9])3\s*[x×]\s*(25|35|80)\s*A(?![A-Za-z0-9])", lambda m: put(rf"$3\times {m.group(1)}\text{{ A}}$")),
        (r"(?<![A-Za-z0-9])3\s*[x×]\s*80(?=\s*ampère)", lambda _: put(r"$3\times 80$")),
        # Conductor cross-sections, areas, irradiance & cubic-meter gas volumes
        (r"(?<![A-Za-z0-9])(\d+)[–-](\d+)\s*mm²(?![A-Za-z0-9])", lambda m: put(rf"${m.group(1)}\text{{--}}{m.group(2)}\text{{ mm}}^2$")),
        (r"(?<![A-Za-z0-9])(\d+)\s*mm²(?![A-Za-z0-9])", lambda m: put(rf"${m.group(1)}\text{{ mm}}^2$")),
        (r"(?<![A-Za-z0-9])9,000\s*m[²2](?![A-Za-z0-9])", lambda _: put(r"$9{,}000\text{ m}^2$")),
        (r"(?<![A-Za-z0-9])W/m[²2](?![A-Za-z0-9])", lambda _: put(r"$\text{W/m}^2$")),
        (r"(?<![A-Za-z0-9])(\d+(?:\.\d+)?)\s*Mm[³3]/(yr|jr)(?![A-Za-z0-9])", lambda m: put(rf"${m.group(1)}\text{{ Mm}}^3/\text{{{m.group(2)}}}$")),
        (r"(?<![A-Za-z0-9])(\d+(?:\.\d+)?)\s*Mm[³3](?![A-Za-z0-9/])", lambda m: put(rf"${m.group(1)}\text{{ Mm}}^3$")),
        (r"(?<![A-Za-z0-9])(\d+(?:\.\d+)?)\s*million\s*m[³3]/yr(?![A-Za-z0-9])", lambda m: put(rf"${m.group(1)}\text{{ million m}}^3/\text{{yr}}$")),
        (r"(?<![A-Za-z0-9])(\d+(?:\.\d+)?)\s*million\s*m[³3](?![A-Za-z0-9/])", lambda m: put(rf"${m.group(1)}\text{{ million m}}^3$")),
        # Voltage / duration / capacity / percentage inequalities in technical claims
        (r"<=248\.8\s*V(?![A-Za-z0-9])", lambda _: put(r"$\le 248.8\text{ V}$")),
        (r">253(?:\.0)?\s*V(?![A-Za-z0-9])", lambda m: put(rf"$> {m.group(0)[1:-1].strip()}\text{{ V}}$")),
        (r"<207(?:\.0)?\s*V(?![A-Za-z0-9])", lambda m: put(rf"$< {m.group(0)[1:-1].strip()}\text{{ V}}$")),
        (r"<=100\.7\s*h(?![A-Za-z0-9])", lambda _: put(r"$\le 100.7\text{ h}$")),
        (r"<=101\s*h(?![A-Za-z0-9])", lambda _: put(r"$\le 101\text{ h}$")),
        (r"(?:<=|≤)\s*1\.5\s*h(?![A-Za-z0-9])", lambda _: put(r"$\le 1.5\text{ h}$")),
        (r"<\s*2\s*ms(?![A-Za-z0-9])", lambda _: put(r"$< 2\text{ ms}$")),
        (r"(?:<=|≤)\s*150\s*m(?![A-Za-z0-9])", lambda _: put(r"$\le 150\text{ m}$")),
        (r"(?:<=|≤)\s*1[,.]750\s*kVA(?![A-Za-z0-9])", lambda _: put(r"$\le 1{,}750\text{ kVA}$")),
        (r"(?:>=|≥)\s*100\s*kVA(?![A-Za-z0-9])", lambda _: put(r"$\ge 100\text{ kVA}$")),
        (r">\s*100\s*kVA(?![A-Za-z0-9])", lambda _: put(r"$> 100\text{ kVA}$")),
        (r"(?:>=|≥)\s*100\s*kW(?![A-Za-z0-9])", lambda _: put(r"$\ge 100\text{ kW}$")),
        (r">\s*100\s*kW(?![A-Za-z0-9])", lambda _: put(r"$> 100\text{ kW}$")),
        (r"(?:>=|≥)\s*1\s*MWp(?![A-Za-z0-9])", lambda _: put(r"$\ge 1\text{ MW}_{\text{p}}$")),
        (r"(?:>=|≥)\s*(1|10)\s*MW(?![A-Za-z0-9p])", lambda m: put(rf"$\ge {m.group(1)}\text{{ MW}}$")),
        (r">\s*1\s*MW(?![A-Za-z0-9p])", lambda _: put(r"$> 1\text{ MW}$")),
        (r">\s*20\s*MWth(?![A-Za-z0-9])", lambda _: put(r"$> 20\text{ MW}_{\text{th}}$")),
        (r">\s*60\s*MW(?![A-Za-z0-9])", lambda _: put(r"$> 60\text{ MW}$")),
        (r"(?:>=|≥)\s*7,446\s*h/yr(?![A-Za-z0-9])", lambda _: put(r"$\ge 7{,}446\text{ h/yr}$")),
        (r"(?:>=|≥)\s*7,446(?![A-Za-z0-9])", lambda _: put(r"$\ge 7{,}446$")),
        (r"(?:>=|≥)\s*4\.5:1(?![A-Za-z0-9])", lambda _: put(r"$\ge 4.5:1$")),
        (r"(?:>=|≥)\s*3(?=-firm)", lambda _: put(r"$\ge 3$")),
        (r"(?:>=|≥)\s*(\d+(?:\.\d+)?)\s*%(?![A-Za-z0-9])", lambda m: put(rf"$\ge {m.group(1)}\%$")),
        (r"(?:<=|≤)\s*(\d+(?:\.\d+)?)\s*%(?![A-Za-z0-9])", lambda m: put(rf"$\le {m.group(1)}\%$")),
        (r"([<>])\s*(\d+(?:\.\d+)?)\s*%(?![A-Za-z0-9])", lambda m: put(rf"${m.group(1)} {m.group(2)}\%$")),
        (r"(?:<=|≤)\s*2030(?![A-Za-z0-9])", lambda _: put(r"$\le 2030$")),
        (r"(?:>=|≥)\s*2030(?![A-Za-z0-9])", lambda _: put(r"$\ge 2030$")),
        (r"<=2(?![A-Za-z0-9.%])", lambda _: put(r"$\le 2$")),
        # Temperatures with degree symbol: -10°C, 156.2°C, 77.3°C
        (r"(?<![A-Za-z0-9])([+-]?\d+(?:\.\d+)?)\s*°C(?![A-Za-z0-9])", lambda m: put(rf"${m.group(1)}\,^\circ\text{{C}}$")),
        # Short-circuit current Ik'' / I_k''
        (r"(?<![A-Za-z0-9])I_?k''(?![A-Za-z0-9])", lambda _: put(r"$I_k''$")),
        # Droop functions P(U), Q(U)
        (r"(?<![A-Za-z0-9])P\(U\)(?![A-Za-z0-9])", lambda _: put(r"$P(U)$")),
        (r"(?<![A-Za-z0-9])Q\(U\)(?![A-Za-z0-9])", lambda _: put(r"$Q(U)$")),
        # Subscripted engineering symbols & units: MW_e, MW_p, MW_th, MW_AC, GW_e, GWh_th, TWh_th, MWh_th, MWe, MWth, psi_proc, EF_fuel, GJ_LHV, H_eq
        (
            r"(?<![A-Za-z0-9])(kW|MW|GW|MWh|GWh|TWh)_(e|p|th|AC)(?![A-Za-z0-9])",
            lambda m: put(rf"$\text{{{m.group(1)}}}_{{\text{{{m.group(2)}}}}}$"),
        ),
        (
            r"(?<![A-Za-z0-9])(kW|MW|GW)(e|th)(?![A-Za-z0-9])",
            lambda m: put(rf"$\text{{{m.group(1)}}}_{{\text{{{m.group(2)}}}}}$"),
        ),
        (r"(?<![A-Za-z0-9])(?:ψ_proc|psi_proc)(?![A-Za-z0-9])", lambda _: put(r"$\psi_{\text{proc}}$")),
        (r"(?<![A-Za-z0-9])EF_fuel(?![A-Za-z0-9])", lambda _: put(r"$\text{EF}_{\text{fuel}}$")),
        (r"(?<![A-Za-z0-9])GJ_LHV(?![A-Za-z0-9])", lambda _: put(r"$\text{GJ}_{\text{LHV}}$")),
        (r"(?<![A-Za-z0-9])H_eq(?![A-Za-z0-9])", lambda _: put(r"$H_{\text{eq}}$")),
        # Chemical / greenhouse formulas: CO₂e, CO₂, CO2, H₂O, H₂, H2, NH₃, CH₄, NOx, SF6
        (r"(?<![A-Za-z0-9])(?:CO₂e|CO2e)(?![A-Za-z0-9])", lambda _: put(r"$\text{CO}_2\text{e}$")),
        (r"(?<![A-Za-z0-9])(?:CO₂|CO2)(?![A-Za-z0-9])", lambda _: put(r"$\text{CO}_2$")),
        (r"(?<![A-Za-z0-9])(?:H₂O|H2O)(?![A-Za-z0-9])", lambda _: put(r"$\text{H}_2\text{O}$")),
        (r"(?<![A-Za-z0-9])(?:H₂|H2)(?![A-Za-z0-9])", lambda _: put(r"$\text{H}_2$")),
        (r"(?<![A-Za-z0-9])(?:NH₃|NH3)(?![A-Za-z0-9])", lambda _: put(r"$\text{NH}_3$")),
        (r"(?<![A-Za-z0-9])(?:CH₄|CH4)(?![A-Za-z0-9])", lambda _: put(r"$\text{CH}_4$")),
        (r"(?<![A-Za-z0-9])(?:NOₓ|NOx)(?![A-Za-z0-9])", lambda _: put(r"$\text{NO}_x$")),
        (r"(?<![A-Za-z0-9])(?:SF₆|SF6)(?![A-Za-z0-9])", lambda _: put(r"$\text{SF}_6$")),
    ]
    for pat, repl_fn in regex_math_rules:
        s = re.sub(pat, repl_fn, s)

    if escape_pipes_for_table:
        s = re.sub(r"(?<!\\)\|", r"\\|", s)

    for idx in range(len(stash) - 1, -1, -1):
        s = s.replace(f"\x00KTX{idx}\x00", stash[idx])

    return s
