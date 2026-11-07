"""
Bounded Hackathon Concepts, Editorial Comparison, 30-Hour Demo Plans &
3-Mode Localization (`nl` | `en` | `en-nl`) for `pages/hackathon_winning_ideas.html`
and `data/powerup_winning_ideas.json`.

Ten proposed software demonstrations for a public-data web team.
Track ownership, existing-work eligibility and submission details were not confirmed in the public sources checked on 30 October 2026.
Comparison weights are editorial preferences, not official criteria or winning probabilities.
"""

from __future__ import annotations

import sys
from typing import Any

sys.dont_write_bytecode = True

IDEAS_CSS = r"""
/* ============================================================================
   HACKATHON CONCEPT COMPARISON — SCOPED STUDIO STYLES
   ============================================================================ */
.ideas-shell {
  max-width: 1440px;
  margin: 0 auto;
  padding: 1.25rem 1.5rem 4rem;
}

.ideas-hero {
  position: relative;
  border-radius: 18px;
  padding: 1.75rem 2rem;
  background:
    radial-gradient(120% 140% at 96% 0%, rgba(16, 185, 129, 0.14), transparent 55%),
    radial-gradient(90% 120% at 4% 100%, rgba(37, 99, 235, 0.12), transparent 55%),
    var(--bg-card, #ffffff);
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.28));
  box-shadow: 0 12px 32px -14px rgba(15, 23, 42, 0.12);
  margin-bottom: 1.35rem;
}

.ideas-hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(300px, 1fr);
  gap: 1.5rem;
  align-items: stretch;
}

@media (max-width: 980px) {
  .ideas-hero-grid {
    grid-template-columns: 1fr;
  }
}

.ideas-kicker-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  align-items: center;
  margin-bottom: 0.65rem;
}

.ideas-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  padding: 0.24rem 0.62rem;
  border-radius: 999px;
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.35));
  background: var(--bg-surface, rgba(248, 250, 252, 0.85));
  color: var(--text-primary, #0f172a);
}

.ideas-pill.emerald {
  background: rgba(16, 185, 129, 0.14);
  color: #059669;
  border-color: rgba(16, 185, 129, 0.36);
}
[data-studio-mode="dark"] .ideas-pill.emerald {
  color: #34d399;
}

.ideas-pill.blue {
  background: rgba(37, 99, 235, 0.13);
  color: #1d4ed8;
  border-color: rgba(37, 99, 235, 0.35);
}
[data-studio-mode="dark"] .ideas-pill.blue {
  color: #60a5fa;
}

.ideas-pill.amber {
  background: rgba(245, 158, 11, 0.15);
  color: #b45309;
  border-color: rgba(245, 158, 11, 0.38);
}
[data-studio-mode="dark"] .ideas-pill.amber {
  color: #fbbf24;
}

.ideas-pill.violet {
  background: rgba(124, 58, 237, 0.13);
  color: #6d28d9;
  border-color: rgba(124, 58, 237, 0.35);
}
[data-studio-mode="dark"] .ideas-pill.violet {
  color: #c4b5fd;
}

.ideas-hero h1 {
  font-size: clamp(1.55rem, 2.4vw, 2.2rem);
  line-height: 1.16;
  font-weight: 800;
  margin: 0 0 0.6rem;
  letter-spacing: -0.02em;
}

.ideas-hero-sub {
  font-size: 0.94rem;
  line-height: 1.56;
  color: var(--text-secondary, #475569);
  margin: 0 0 1rem;
}

.ideas-cta-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 0.55rem;
  align-items: center;
}

.ideas-kpi-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.65rem;
}

.ideas-kpi-card {
  border-radius: 12px;
  padding: 0.8rem 0.9rem;
  background: var(--bg-surface, rgba(248, 250, 252, 0.8));
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.25));
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.ideas-kpi-val {
  font-size: 1.32rem;
  font-weight: 800;
  font-variant-numeric: tabular-nums;
  letter-spacing: -0.02em;
  color: var(--text-primary, #0f172a);
}

.ideas-kpi-lbl {
  font-size: 0.74rem;
  color: var(--text-secondary, #64748b);
  margin-top: 0.18rem;
  line-height: 1.3;
}

.ideas-section {
  border-radius: 16px;
  padding: 1.35rem 1.5rem;
  background: var(--bg-card, #ffffff);
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.26));
  margin-bottom: 1.35rem;
}

.ideas-sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 0.75rem;
  margin-bottom: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.2));
}

.ideas-sec-head h2 {
  font-size: 1.18rem;
  font-weight: 800;
  margin: 0;
  letter-spacing: -0.01em;
}

.ideas-sec-head p {
  font-size: 0.84rem;
  color: var(--text-secondary, #64748b);
  margin: 0.2rem 0 0;
}

.ideas-controls-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr);
  gap: 1.1rem;
  margin-bottom: 1.15rem;
}

@media (max-width: 980px) {
  .ideas-controls-grid {
    grid-template-columns: 1fr;
  }
}

.ideas-subbox {
  border-radius: 12px;
  padding: 0.95rem 1.05rem;
  background: var(--bg-surface, rgba(248, 250, 252, 0.7));
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.24));
}

.ideas-subbox-title {
  font-size: 0.76rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-secondary, #64748b);
  margin-bottom: 0.6rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.ideas-chip-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.42rem;
}

.ideas-chip {
  appearance: none;
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.35));
  background: var(--bg-card, #ffffff);
  color: var(--text-primary, #0f172a);
  font-size: 0.77rem;
  font-weight: 600;
  padding: 0.36rem 0.68rem;
  border-radius: 999px;
  cursor: pointer;
  transition: transform 0.14s ease, border-color 0.14s ease, background 0.14s ease;
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
}

.ideas-chip:hover {
  transform: translateY(-1px);
  border-color: var(--accent-primary, #2563eb);
}

.ideas-chip.active {
  background: var(--accent-primary, #2563eb);
  border-color: var(--accent-primary, #2563eb);
  color: #ffffff;
}

.ideas-chip.skill-active {
  background: rgba(16, 185, 129, 0.16);
  border-color: #10b981;
  color: #047857;
}
[data-studio-mode="dark"] .ideas-chip.skill-active {
  color: #34d399;
}

.ideas-sliders-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 0.65rem 1rem;
}

.ideas-slider-item label {
  display: flex;
  justify-content: space-between;
  font-size: 0.76rem;
  font-weight: 600;
  margin-bottom: 0.2rem;
  color: var(--text-primary, #0f172a);
}

.ideas-slider-item input[type="range"] {
  width: 100%;
  accent-color: var(--accent-primary, #2563eb);
  cursor: pointer;
}

.ideas-arena-grid {
  display: grid;
  grid-template-columns: minmax(340px, 1fr) minmax(0, 1.25fr);
  gap: 1.2rem;
  align-items: start;
}

@media (max-width: 1060px) {
  .ideas-arena-grid {
    grid-template-columns: 1fr;
  }
}

.ideas-svg-frame {
  border-radius: 14px;
  padding: 0.85rem;
  background: var(--bg-surface, rgba(248, 250, 252, 0.82));
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.28));
}

.ideas-svg-frame svg {
  width: 100%;
  height: auto;
  display: block;
}

.ideas-rank-list {
  display: flex;
  flex-direction: column;
  gap: 0.62rem;
  max-height: 600px;
  overflow-y: auto;
  padding-right: 0.25rem;
}

.idea-rank-card {
  border-radius: 12px;
  padding: 0.82rem 0.95rem;
  background: var(--bg-surface, rgba(248, 250, 252, 0.72));
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.28));
  cursor: pointer;
  transition: transform 0.14s ease, border-color 0.14s ease, box-shadow 0.14s ease;
  text-align: left;
}

.idea-rank-card:hover {
  transform: translateY(-1px);
  border-color: var(--accent-primary, #2563eb);
}

.idea-rank-card.selected {
  border-width: 2px;
  border-color: var(--accent-primary, #2563eb);
  background: var(--bg-card, #ffffff);
  box-shadow: 0 8px 24px -10px rgba(37, 99, 235, 0.26);
}

.idea-rank-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.6rem;
  margin-bottom: 0.32rem;
}

.idea-score-badge {
  font-size: 0.84rem;
  font-weight: 800;
  font-variant-numeric: tabular-nums;
  padding: 0.2rem 0.55rem;
  border-radius: 8px;
  background: rgba(37, 99, 235, 0.12);
  color: var(--accent-primary, #2563eb);
  white-space: nowrap;
}

.idea-rank-title {
  font-size: 0.93rem;
  font-weight: 700;
  margin: 0 0 0.22rem;
  color: var(--text-primary, #0f172a);
}

.idea-rank-tagline {
  font-size: 0.79rem;
  line-height: 1.42;
  color: var(--text-secondary, #475569);
  margin: 0 0 0.48rem;
}

.idea-metrics-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--text-secondary, #64748b);
}

.idea-metrics-strip span {
  padding: 0.14rem 0.45rem;
  border-radius: 6px;
  background: var(--bg-card, #ffffff);
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.24));
}

/* Blueprint Deep-Dive Inspector */
.blueprint-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 1rem;
  padding-bottom: 1rem;
  margin-bottom: 1rem;
  border-bottom: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.24));
}

.blueprint-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  margin-bottom: 1.1rem;
}

.blueprint-grid-2 {
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(280px, 0.85fr);
  gap: 1.15rem;
  align-items: start;
}

@media (max-width: 960px) {
  .blueprint-grid-2 {
    grid-template-columns: 1fr;
  }
}

.blueprint-pillar-card {
  border-radius: 12px;
  padding: 0.9rem 1rem;
  background: var(--bg-surface, rgba(248, 250, 252, 0.75));
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.24));
  margin-bottom: 0.75rem;
}

.blueprint-pillar-card h4 {
  font-size: 0.82rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  margin: 0 0 0.38rem;
  color: var(--accent-primary, #2563eb);
}

.blueprint-pillar-card p {
  font-size: 0.86rem;
  line-height: 1.56;
  margin: 0;
  color: var(--text-primary, #0f172a);
}

.sprint-grid,
.storyboard-grid,
.qa-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 0.85rem;
}

.step-card {
  border-radius: 12px;
  padding: 0.9rem 1rem;
  background: var(--bg-surface, rgba(248, 250, 252, 0.76));
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.26));
}

.step-card-kicker {
  font-size: 0.72rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--accent-primary, #2563eb);
  margin-bottom: 0.22rem;
}

.step-card h4 {
  font-size: 0.88rem;
  font-weight: 700;
  margin: 0 0 0.35rem;
}

.step-card p {
  font-size: 0.82rem;
  line-height: 1.5;
  color: var(--text-secondary, #475569);
  margin: 0;
}

/* Interactive Checklist */
.checklist-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
  gap: 0.7rem;
}

.chk-card {
  display: flex;
  align-items: flex-start;
  gap: 0.65rem;
  padding: 0.8rem 0.9rem;
  border-radius: 12px;
  background: var(--bg-surface, rgba(248, 250, 252, 0.72));
  border: 1px solid var(--border-subtle, rgba(148, 163, 184, 0.26));
  cursor: pointer;
  text-align: left;
  transition: border-color 0.14s ease, background 0.14s ease;
}

.chk-card.checked {
  border-color: #10b981;
  background: rgba(16, 185, 129, 0.08);
}

.chk-box {
  width: 20px;
  height: 20px;
  border-radius: 6px;
  border: 2px solid var(--border-subtle, #94a3b8);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
  font-weight: 800;
  flex-shrink: 0;
  margin-top: 0.1rem;
}

.chk-card.checked .chk-box {
  background: #10b981;
  border-color: #10b981;
  color: #ffffff;
}
"""

def _localized(field: str, pair: tuple[str, str]) -> dict[str, str]:
    """Mixed mode deliberately shares the evidence-qualified English copy."""
    return {f"{field}_nl": pair[0], f"{field}_en": pair[1], f"{field}_ennl": pair[1]}


_UI_COPY = {
    "hero_kicker": ("Conceptenlab • PowerUp Drenthe (12–13 nov 2026)", "Concept Lab • PowerUp Drenthe (12–13 Nov 2026)"),
    "hero_title": ("10 afgebakende hackathon-demo's voor 30 uur", "10 Bounded Hackathon Demonstrations for 30 Hours"),
    "hero_sub": ("Voorstellen voor een expertteam van 3–4 personen met energie/net- en web/datavaardigheden met openbare gegevens. Niet bevestigd in de openbare bronnen die op 30 oktober 2026 zijn gecontroleerd: deelnamevoorwaarden en hergebruik van bestaand werk.", "Proposals for a 3–4 person expert energy/grid and web/data team using public data. Not confirmed in the public sources checked on 30 October 2026: participation rules and eligibility of existing work."),
    "sec_sim_title": ("1. Conceptvergelijking en teamvaardigheden", "1. Concept Comparison and Team Skills"),
    "sec_sim_sub": ("Verken hoe eigen voorkeuren de volgorde veranderen. Redactionele gewichten zijn geen officiële criteria of winkansen.", "Explore how your preferences change the ordering. Editorial weights are not official criteria or winning probabilities."),
    "sec_blueprint_title": ("2. Afbakening, bouwplan en demonstratie", "2. Scope, Build Plan and Demonstration"),
    "sec_blueprint_sub": ("Bekijk invoer, aannamen, uitvoer en grenzen van elk voorstel.", "Inspect each proposal's inputs, assumptions, outputs and limits."),
    "sec_check_title": ("3. Checklist voorbereid voor het evenement", "3. Checklist prepared for the event"),
    "sec_check_sub": ("Een eigen hulpmiddel, voorbereid voor het evenement. Het geeft niet de officiële inzendvoorwaarden weer.", "An editorial aid prepared for the event. It does not state the official submission requirements."),
    "tab_arch": ("Probleem en aanpak", "Problem and Approach"),
    "tab_sprint": ("Voorstel voor 30 uur", "Proposed 30-Hour Plan"),
    "tab_video": ("Demonstratieverhaal", "Demo Storyboard"),
    "tab_qa": ("Vragen en beperkingen", "Questions and Limitations"),
    "lbl_presets": ("Redactionele vergelijkingslens", "Editorial Comparison Lens"),
    "lbl_skills": ("Teamvaardigheden", "Team Skills"),
    "lbl_tracks": ("Voorgestelde trackkoppeling", "Proposed Track Mapping"),
    "lbl_weights": ("Eigen vergelijkingsgewichten", "Your Comparison Weights"),
}
IDEAS_UI_STRINGS = {
    mode: {key: pair[0 if mode == "nl" else 1] for key, pair in _UI_COPY.items()}
    for mode in ("nl", "en", "en-nl")
}

# Historical keys are retained for compatibility, not as official criteria.
SCORING_DIMENSIONS = [
    {"key": key, "code": code, "default_weight": weight, **_localized("label", (nl, en))}
    for key, code, weight, nl, en in [
        ("knelpunt", "FIT", 25, "Probleemafbakening", "Problem Fit"),
        ("architecture", "EVIDENCE", 25, "Bewijs en aannamen", "Evidence and Assumptions"),
        ("impact", "UTILITY", 25, "Nut van de demonstratie", "Demonstration Usefulness"),
        ("mvp_30h", "BUILD", 15, "Bouwbaarheid in 30 uur", "30-Hour Buildability"),
        ("blue_ocean", "DISTINCT", 10, "Onderscheidend vermogen", "Distinctiveness"),
    ]
]
STRATEGY_PRESETS = [
    {"id": ident, "prize_eur": "Editorial lens", **_localized("label", (nl, en)),
     "weights": dict(zip(("knelpunt", "architecture", "impact", "mvp_30h", "blue_ocean"), weights))}
    for ident, nl, en, weights in [
        ("overall_winner", "Evenwichtige vergelijking", "Balanced Comparison", (26, 26, 26, 14, 8)),
        ("blue_ocean", "Onderscheidend concept", "Distinctive Concept", (20, 18, 22, 15, 25)),
        ("student_prize", "Leren en bouwen", "Learning and Building", (22, 26, 16, 28, 8)),
        ("design_prize", "Ontwerp en begrijpelijkheid", "Design and Clarity", (18, 18, 20, 26, 18)),
        ("impact_prize", "Nut voor de gebruiker", "User Usefulness", (20, 16, 38, 12, 14)),
        ("partner_pilot", "Bewijs en vervolgvragen", "Evidence and Follow-up Questions", (28, 28, 24, 14, 6)),
    ]
]
TEAM_SKILLS = [
    {"id": ident, **_localized("label", (nl, en))}
    for ident, nl, en in [
        ("SKILL_DATA_GIS", "GIS, Python en openbare data", "GIS, Python and Public Data"),
        ("SKILL_POWER_MATH", "Energiemodellen en eenheden", "Energy Models and Units"),
        ("SKILL_UI_3D", "Frontend en visueel ontwerp", "Frontend and Visual Design"),
        ("SKILL_POLICY_PITCH", "Bronnen, beleid en uitleg", "Evidence, Policy and Communication"),
    ]
]
SUBMISSION_CHECKLIST = [
    {"id": f"CHK-{index:02d}", "category": "OPTIONAL", "evidence_status": "editorial_preparation_not_event_requirement",
     **_localized("label", (lnl, len_)), **_localized("detail", (dnl, den))}
    for index, (lnl, len_, dnl, den) in enumerate([
        ("Bevestig deelnemerspakket en toelating", "Confirm participant pack and eligibility", "Vraag naar inzendvorm, deadline, trackindeling en regels voor bestaand werk.", "Ask for submission format, deadline, track mapping and rules for existing work."),
        ("Kies een kleine gebruikersvraag", "Choose a small user question", "Leg de beslissing vast die de demo helpt onderzoeken en begrens de scope.", "State which decision the demo helps investigate and bound the scope."),
        ("Leg bron en aannamen vast", "Record sources and assumptions", "Bewaar bron, datum, eenheden en het onderscheid tussen openbare en synthetische invoer.", "Record source, date, units and the distinction between public and synthetic inputs."),
        ("Maak een minimale demo", "Build a minimal demonstration", "Bouw één controleerbaar voorbeeld voordat extra functies worden toegevoegd.", "Build one inspectable example before adding further features."),
        ("Toon een grensgeval", "Show a boundary case", "Maak ontbrekende gegevens, onhaalbare invoer en gevoeligheid zichtbaar.", "Expose missing data, infeasible inputs and sensitivity."),
        ("Controleer rechten en toegankelijkheid", "Check rights and accessibility", "Controleer hergebruik van data en media, leesbaarheid, toetsenbordbediening en persoonsgegevens.", "Check data/media reuse rights, readability, keyboard operation and personal data."),
        ("Bereid een kort verhaal voor", "Prepare a concise explanation", "Toon probleem, demo, beperkingen en vervolgvraag. Volg de bevestigde inzendvorm.", "Show the problem, demo, limits and follow-up question. Follow the confirmed submission format."),
        ("Controleer de inzending", "Check the submission", "Verifieer bestanden en links tegen de bevestigde voorwaarden en bewaar een reservekopie.", "Verify files and links against confirmed requirements and keep a backup."),
    ], 1)
]

# Stable concept metadata; comparison scores come only from preserved reviewer ballots.
_CONCEPT_METADATA = {'WIN-01': {'track_id': 'TRK-05',
            'track_num': 5,
            'ideal_skills': ['SKILL_DATA_GIS', 'SKILL_POWER_MATH', 'SKILL_UI_3D', 'SKILL_POLICY_PITCH']},
 'WIN-02': {'track_id': 'TRK-04',
            'track_num': 4,
            'ideal_skills': ['SKILL_DATA_GIS', 'SKILL_UI_3D', 'SKILL_POLICY_PITCH']},
 'WIN-03': {'track_id': 'TRK-03',
            'track_num': 3,
            'ideal_skills': ['SKILL_POWER_MATH', 'SKILL_DATA_GIS', 'SKILL_UI_3D', 'SKILL_POLICY_PITCH']},
 'WIN-04': {'track_id': 'TRK-02',
            'track_num': 2,
            'ideal_skills': ['SKILL_DATA_GIS', 'SKILL_POWER_MATH', 'SKILL_UI_3D']},
 'WIN-05': {'track_id': 'TRK-01',
            'track_num': 1,
            'ideal_skills': ['SKILL_POWER_MATH', 'SKILL_UI_3D', 'SKILL_DATA_GIS']},
 'WIN-06': {'track_id': 'TRK-05',
            'track_num': 5,
            'ideal_skills': ['SKILL_POWER_MATH', 'SKILL_DATA_GIS', 'SKILL_POLICY_PITCH']},
 'WIN-07': {'track_id': 'TRK-03',
            'track_num': 3,
            'ideal_skills': ['SKILL_POWER_MATH', 'SKILL_DATA_GIS', 'SKILL_POLICY_PITCH']},
 'WIN-08': {'track_id': 'TRK-02',
            'track_num': 2,
            'ideal_skills': ['SKILL_DATA_GIS', 'SKILL_UI_3D', 'SKILL_POLICY_PITCH']},
 'WIN-09': {'track_id': 'TRK-04',
            'track_num': 4,
            'ideal_skills': ['SKILL_UI_3D', 'SKILL_DATA_GIS', 'SKILL_POLICY_PITCH']},
 'WIN-10': {'track_id': 'TRK-01',
            'track_num': 1,
            'ideal_skills': ['SKILL_POWER_MATH', 'SKILL_DATA_GIS', 'SKILL_POLICY_PITCH']}}


def _concept(ident, title, summary, problem, model, output, limit, context, steps, question, answer):
    """Create a bounded bilingual proposal; never prefix unsupported old assertions."""
    item = {
        "id": ident, **_CONCEPT_METADATA[ident],
        "owner": "Track owner not publicly confirmed", "is_blue_ocean": False, "prize_targets": [],
        "metrics": {
            "mw_or_hosting_gain": "Not established; demonstration outputs only",
            "lead_time_saved": "Not measured; proposed workflow only", "bc_ratio": None,
            "anchor_stations": context,
            "pilot_horizon": "30-hour software demonstration; no deployment commitment",
        },
        "evidence_status": "bounded_software_proposal_not_operational_validation",
        "evidence_notes": "Public data or explicitly synthetic inputs; 3–4 person expert energy/grid and web/data team. No private telemetry, hardware deployment, regulatory approval, funding award or measured field benefit assumed. Editorial scores are not probabilities.",
        "repo_accelerators": [
            {"label": "Per-idea claim audit and primary sources", "href": "../docs/fact-check/hackathon/claims.md"},
            {"label": "Bounded MVP review brief", "href": "../docs/fact-check/hackathon/REVIEW_BRIEF.md"},
            {"label": "Planning-data limitations", "href": "../docs/fact-check/engineering.md"},
        ],
    }
    for field, pair in (("title", title), ("tagline", summary), ("knelpunt", problem),
                        ("architecture", model), ("impact", output), ("why_it_wins", limit)):
        item.update(_localized(field, pair))
    sprint = [
        ("Leg invoer, bron, eenheden en scope vast; markeer synthetische gegevens.", "Define inputs, sources, units and scope; mark synthetic data."),
        *steps,
        ("Controleer een grensgeval, documenteer beperkingen en presenteer de werkende demo.", "Check a boundary case, document limitations and present the working demo."),
    ]
    item["sprint_30h"] = [
        {"window": window, "milestone": f"Proposed demo step {n}", **_localized("deliverable", pair)}
        for n, (window, pair) in enumerate(zip(("Hours 0–4", "Hours 4–16", "Hours 16–24", "Hours 24–30"), sprint), 1)
    ]
    # Legacy field name retained; no fixed event video duration is asserted.
    item["video_storyboard_120s"] = [
        {"timecode": f"Part {n}", "scene": f"Demo evidence step {n}", **_localized("script", pair)}
        for n, pair in enumerate((problem, model, output, limit), 1)
    ]
    item["jury_qa_defense"] = [
        {**_localized("question", question), **_localized("answer", answer)},
        {**_localized("question", ("Wat is nodig voor gebruik buiten de demo?", "What is needed for use beyond the demo?")), **_localized("answer", limit)},
    ]
    return item


WINNING_IDEAS: list[dict[str, Any]] = [
    _concept(
        "WIN-01",
        ("DON-Kompas: werkpakketten en afhankelijkheden", "DON-Kompas: Work Packages and Dependencies"),
        ("Vergelijk drie tot vijf illustratieve werkpakketten onder een monteursurenbudget.", "Compare three to five illustrative work packages under a technician-hours budget."),
        ("Openbare stationsplannen geven context, maar geen volledige werkplanning, monteursuren of aansluitrechten.", "Public station plans provide context, but not complete work schedules, technician hours or connection rights."),
        ("Combineer bronverwijzingen met aangenomen uren, baten en afhankelijkheden. Toon hoe budget en eigen gewichten de volgorde veranderen.", "Combine source references with assumed hours, benefits and dependencies. Show how budget and user weights change the ordering."),
        ("Lever een herleidbare rangschikking en uitlegkaart. Rapporteer geen werkelijk vrijgemaakte MW, woningen of tijdwinst.", "Produce an inspectable ordering and explanation card. Report no actual MW, homes unlocked or time saving."),
        ("De demo ondersteunt een gesprek over afwegingen. Vervolggebruik vraagt projectgegevens en beoordeling door betrokken beheerders; wettelijke aansluitprioriteit blijft een aparte toets.", "The demo supports a tradeoff discussion. Further use needs project data and relevant operator review; statutory connection priority remains a separate assessment."),
        "Published DON planning context; no inferred feeder topology",
        [("Bouw een kleine budgetkeuze met expliciete afhankelijkheden.", "Build a small budget-selection model with explicit dependencies."), ("Voeg gewichtsgevoeligheid en een exporteerbare uitleg toe.", "Add weight sensitivity and an exportable explanation.")],
        ("Waar komen de monteursuren vandaan?", "Where do technician hours come from?"),
        ("Uit zichtbare scenarioaannamen totdat projectgebonden uren beschikbaar zijn. Een hogere score bewijst geen productiviteitswinst.", "From visible scenario assumptions until project-specific hours are available. A higher score proves no productivity gain."),
    ),
    _concept(
        "WIN-02",
        ("NatuurSpoor: corridorschetsen en onderzoeksagenda", "NatuurSpoor: Corridor Sketches and Evidence Checklist"),
        ("Vergelijk twee of drie corridorschetsen met openbare natuur- en landschapslagen.", "Compare two or three corridor sketches against public protected-area and landscape layers."),
        ("Een kaartlijn toont nog geen uitvoerbaar tracé. Grondrechten, bodem, ecologie en bouwmethode vragen aanvullende informatie.", "A map line is not yet a feasible route. Land rights, ground conditions, ecology and construction methods need further evidence."),
        ("Toon overlap met geselecteerde lagen, lengte en expliciete afwegingsgewichten; voeg een checklist voor vergunningen, onderzoeken en materieel toe.", "Show overlap with selected layers, length and explicit tradeoff weights; add a checklist for permits, surveys and construction equipment."),
        ("Lever vergelijkbare schetsen en ontbrekende bewijsstukken. Bereken geen AERIUS-depositie en verklaar geen tracé veilig of vergund.", "Deliver comparable sketches and missing-evidence lists. Compute no AERIUS deposition and certify no route as safe or permitted."),
        ("De vergelijking ondersteunt vroege gesprekken. Vergunningen, ecologie, veilige aanleg en eventuele tijdwinst vragen projectspecifiek onderzoek.", "The comparison supports early discussions. Permits, ecology, safe construction and any time saving require project-specific study."),
        "Illustrative Drenthe corridor; public protected-area layers",
        [("Teken twee of drie alternatieven en bereken transparante overlapindicatoren.", "Draw two or three alternatives and calculate transparent overlap indicators."), ("Voeg ontbrekende onderzoeken en aannamen per alternatief toe.", "Add missing surveys and assumptions for each alternative.")],
        ("Geeft elektrisch boren automatisch nul depositie?", "Does electric drilling automatically give zero deposition?"),
        ("Nee. Een projectberekening vraagt onder meer vervoer en ondersteunend materieel; andere natuureffecten blijven afzonderlijk relevant.", "No. A project calculation needs transport and ancillary equipment among other inputs; other ecological effects remain separately relevant."),
    ),
    _concept(
        "WIN-03",
        ("BuurtSynergie: groepsprofielen en kostenverdeling", "BuurtSynergie: Group Profiles and Cost Allocation"),
        ("Vergelijk vier synthetische bedrijfsprofielen onder een aangenomen gezamenlijke grens.", "Compare four synthetic company profiles under an assumed collective limit."),
        ("Gelijktijdigheid bepaalt hoe profielen samen een grens raken. Contractvermogen, energie en fysieke netruimte zijn verschillende grootheden.", "Coincidence determines how profiles jointly meet a limit. Contracted power, energy and physical network capacity are different quantities."),
        ("Bouw een kwartiermodel met vier profielen, beperkte verschuifruimte en een controleerbaar voorbeeld van kostenverdeling.", "Build a quarter-hour model with four profiles, limited shiftable demand and an auditable cost-allocation example."),
        ("Toon piek, energiebalans en overschrijdingen voor en na verschuiving. Uitkomsten gelden voor de fictieve invoer, niet voor een echt GTO.", "Show peak, energy balance and violations before and after shifting. Results apply to synthetic inputs, not a real GTO."),
        ("Een echte hub vraagt metingen, deelnemersafspraken, netbeoordeling en passende contracten. De demo bevat geen hardwareaansturing of wijkwarmtenet.", "A real hub requires measurements, participant agreements, network assessment and suitable contracts. The demo contains no asset control or residential heat network."),
        "Four synthetic company profiles",
        [("Bouw de vergelijking onder een instelbare gezamenlijke grens.", "Build the comparison under an adjustable collective limit."), ("Voeg kostenverdeling toe en toon voordelen, nadelen en aannamen.", "Add cost allocation and show benefits, disadvantages and assumptions.")],
        ("Regelt MLOEA het delen tussen deze bedrijven?", "Does MLOEA arrange sharing between these companies?"),
        ("MLOEA betreft meerdere leveranciers op één aansluiting. Een GTO heeft eigen voorwaarden. Het kwartiermodel bewijst ook geen veilige snelle regeling.", "MLOEA concerns multiple suppliers on one connection. A GTO has separate conditions. The quarter-hour model also proves no safe fast control."),
    ),
    _concept(
        "WIN-04",
        ("MaatregelPaspoort: stationsbewijs en vervolgvragen", "MaatregelPaspoort: Station Evidence and Follow-up Questions"),
        ("Maak brongekoppelde stationskaarten met plancijfers en vervolgvragen voor maatregelen.", "Build source-linked station cards with planning figures and follow-up questions for measures."),
        ("MW-tekorten, jaarlijkse MWh-flexbehoefte, schakelvelden en investeringsdata beschrijven verschillende aspecten van een station.", "MW deficits, annual MWh flexibility needs, switchgear bays and investment dates describe different aspects of a station."),
        ("Koppel een kleine selectie gereconcilieerde records aan definities, jaren en bronnen. Geef onderzoeksvragen per kandidaatmaatregel in plaats van een voorschrift.", "Link a small selection of reconciled records to definitions, years and sources. Give assessment questions per candidate measure rather than a prescription."),
        ("Lever bewijskaarten met onbekenden. Bereken geen echte PTDF, chronologische congestieklasse of automatisch optimale maatregel.", "Deliver evidence cards with unknowns. Compute no real PTDF, chronological congestion class or automatically optimal measure."),
        ("De demo benut beschikbare plandata. Maatregelkeuze vraagt passende tijdreeksen, netgegevens en operatorbeoordeling; de kaart geeft geen recht op aansluiting of subsidie.", "The demo uses available planning data. Measure selection needs compatible time series, network data and operator assessment; the card grants no connection or subsidy entitlement."),
        "Small selection from the reconciled Enexis register",
        [("Bouw vijf tot tien filterbare bewijskaarten met bronnen en ontbrekende gegevens.", "Build five to ten filterable evidence cards with sources and missing data."), ("Voeg een checklist toe voor beoordeling van kandidaatmaatregelen.", "Add a checklist for assessing candidate measures.")],
        ("Kan MWh gedeeld door MW de batterijduur bepalen?", "Can MWh divided by MW determine battery duration?"),
        ("Nee. De verhouding bewaart geen tijdsvolgorde. Daarvoor zijn passende tijdreeksen en laadmogelijkheden nodig.", "No. The ratio preserves no chronology. Compatible time series and recharge opportunities are needed."),
    ),
    _concept(
        "WIN-05",
        ("CellGrid: educatief model van energiecellen", "CellGrid: Educational Energy-Cell Model"),
        ("Vergelijk twee of drie fictieve cellen met expliciete vermogens- en regelgrenzen.", "Compare two or three synthetic cells with explicit power and control limits."),
        ("Lokale regeling en uitwisseling brengen afwegingen tussen belasting, verliezen en communicatie met zich mee.", "Local control and exchange involve tradeoffs between loading, losses and communications."),
        ("Gebruik een vereenvoudigd stationair model met begrensde uitwisseling. Vergelijk gekozen regelregels en een communicatie-uitvalscenario.", "Use a simplified steady-state model with limited exchange. Compare chosen control rules and a communication-loss scenario."),
        ("Toon modelbalans en grensoverschrijdingen. Bewijs geen transiënte stabiliteit, foutbeveiliging of echte capaciteitswinst.", "Show model balance and limit violations. Prove no transient stability, fault protection or real capacity gain."),
        ("Het model legt architectuurvragen uit. Fysieke toepassing vraagt aparte apparatuur-, beveiligings- en bedrijfsvoeringsstudies; AC-kabelconversie naar DC valt buiten de demo.", "The model explains architecture questions. Physical application requires separate equipment, protection and operation studies; AC-cable conversion to DC is outside the demo."),
        "Two or three synthetic cells",
        [("Bouw twee eenvoudige regelstrategieën en controleer vermogensbalans.", "Build two simple control strategies and check power balance."), ("Voeg communicatieverlies en verzadiging van uitwisseling toe.", "Add communication loss and exchange saturation.")],
        ("Bewijst een offline demo dat het net stabiel blijft?", "Does an offline demo prove the grid stays stable?"),
        ("Nee. De browser toont alleen het gekozen model. Transiënte stabiliteit en foutafschakeling zijn niet onderzocht.", "No. The browser only demonstrates the chosen model. Transient stability and fault clearing have not been studied."),
    ),
    _concept(
        "WIN-06",
        ("WijkVersneller: spanning, fasen en stroom", "WijkVersneller: Voltage, Phase and Current Triage"),
        ("Gebruik een synthetisch driefasenvoorbeeld om benodigde wijkmetingen uit te leggen.", "Use a synthetic three-phase example to explain required neighborhood measurements."),
        ("Spanningsproblemen, fase-onbalans en thermische grenzen verschillen. Gemiddelde trafobelasting maakt dat onderscheid niet alleen.", "Voltage issues, phase imbalance and thermal limits differ. Average transformer loading alone cannot distinguish them."),
        ("Toon aangenomen stromen en spanningen per fase met een werkblad: welke gegevens ondersteunen welke hypothese?", "Show assumed per-phase currents and voltages with a worksheet: which data support which hypothesis?"),
        ("Lever een voorbeeld en meetagenda, zonder openbare slimme-meterfeed, apparatuurkeuze of gegarandeerde hostingwinst.", "Deliver an example and measurement checklist, without a public smart-meter feed, equipment selection or guaranteed hosting gain."),
        ("Echte straatbeoordeling vraagt toegestane metingen, topologie en netparameters. Spanningsregeling creëert niet automatisch thermische capaciteit.", "Real-street assessment needs authorized measurements, topology and network parameters. Voltage regulation does not automatically create thermal capacity."),
        "Synthetic LV street; no customer telemetry",
        [("Visualiseer drie contrasterende gevallen met spanning en stroom per fase.", "Visualize three contrasting cases with per-phase voltage and current."), ("Voeg ontbrekende metingen en alternatieve verklaringen toe.", "Add missing measurements and alternative explanations.")],
        ("Zijn gegevens van tien aansluitingen automatisch anoniem?", "Are data from ten connections automatically anonymous?"),
        ("Nee. Aggregatie geeft geen algemeen toegangsrecht of privacygarantie. Deze demo gebruikt fictieve gegevens.", "No. Aggregation grants no general access right or privacy guarantee. This demo uses synthetic data."),
    ),
    _concept(
        "WIN-07",
        ("StoomHub: warmteopslag en reservebrandstof", "StoomHub: Heat Storage and Backup Fuel"),
        ("Vergelijk warmtelevering onder een aangenomen elektrische grens en beschikbaarheidsschema.", "Compare heat supply under an assumed electrical limit and availability schedule."),
        ("Warmtevraag, laadvensters en opslagverliezen bepalen samen of opslag warmte op tijd kan leveren.", "Heat demand, charging windows and storage losses jointly determine whether storage delivers heat when needed."),
        ("Bouw een uurmodel met vraag, laadvermogen, opslaginhoud, verliezen en reservebrandstof. Maak kosten en rendementen instelbaar.", "Build an hourly model with demand, charging power, stored energy, losses and backup fuel. Make costs and efficiencies adjustable."),
        ("Rapporteer energiebalans, onvervulde vraag en kostengevoeligheid. Garandeer geen transportrecht, subsidie of brandstof.", "Report energy balance, unmet demand and cost sensitivity. Guarantee no transport rights, grant or fuel supply."),
        ("Een plantontwerp vraagt proces- en leveranciersgegevens, toepasbare contracten en bevestigde brandstof. Vergelijk dezelfde geleverde warmtedienst, inclusief conversie en installatie.", "Plant design requires process and supplier data, applicable contracts and confirmed fuel. Compare the same delivered heat service, including conversion and installation."),
        "One synthetic industrial heat profile; assumed availability",
        [("Bouw opslagbalans met vermogensgrenzen, verliezen en reservebrandstof.", "Build storage balance with power limits, losses and backup fuel."), ("Vergelijk kosten per geleverde warmte-eenheid en test langdurig laadverbod.", "Compare cost per delivered heat unit and test a long charging restriction.")],
        ("Betekent 85% beschikbare uren ook 85% elektrische warmte?", "Does 85% available time mean 85% electric heat?"),
        ("Nee. Vermogen, vraag en onderbrekingsvolgorde bepalen energiedekking. TDTR is bovendien geen automatisch beschikbaar regionaal contract.", "No. Power, demand and interruption chronology determine energy coverage. TDTR is also not an automatically available regional contract."),
    ),
    _concept(
        "WIN-08",
        ("SpookSlot: aanvraaggereedheid en menselijke beoordeling", "SpookSlot: Request Readiness and Human Review"),
        ("Bouw een werkstroom voor fictieve aanvragen met herkomst en ontbrekend bewijs.", "Build a workflow for synthetic applications with provenance and missing evidence."),
        ("Openbare wachtrijtotalen onthullen geen individuele projectstatus of fysieke netruimte. Vergelijkbare aanvragen kunnen verschillende projecten zijn.", "Public queue totals reveal neither individual project status nor physical headroom. Similar applications may be different projects."),
        ("Maak fictieve dossiers met bron- en toestemmingsvelden. Markeer mogelijke dubbelingen met uitleg en laat een reviewer beslissen.", "Create synthetic dossiers with source and consent fields. Flag possible duplicates with explanations and let a reviewer decide."),
        ("Toon compleetheid, reviewstatus en foutpositieven in de testset. Verwijder geen rechten en bereken geen nationale netto-GW.", "Show completeness, review status and false positives in the fixture. Remove no rights and calculate no national net GW."),
        ("Echt gebruik vraagt toegestane toegang, privacybeoordeling, operatorbeleid en bevestigde dossiers. De demonstratie is een administratieve werkstroom.", "Real use needs authorized access, privacy assessment, operator policy and verified dossiers. The demonstration is an administrative workflow."),
        "Synthetic register; no live customer queue",
        [("Bouw uitlegbare signalen voor ontbrekend bewijs en mogelijke dubbelingen.", "Build explainable flags for missing evidence and possible duplicates."), ("Voeg menselijke review en wijzigingsgeschiedenis toe; test foutpositieven.", "Add human review and change history; test false positives.")],
        ("Bewijst een dubbel dossier dat netruimte vrijkomt?", "Does a duplicate dossier prove network capacity becomes available?"),
        ("Nee. Aanvragen, contracten en gelijktijdige fysieke belasting verschillen. De demo kan geen transportrechten terugnemen.", "No. Requests, contracts and simultaneous physical loading differ. The demo cannot reclaim transport rights."),
    ),
    _concept(
        "WIN-09",
        ("MeeBouw: visuele varianten en participatieverslag", "MeeBouw: Visual Alternatives and Consultation Record"),
        ("Vergelijk twee of drie visuele inpassingsvarianten en leg zorgen en afwegingen vast.", "Compare two or three visual siting alternatives and record concerns and tradeoffs."),
        ("Bewoners hebben verschillende belangen rond uiterlijk, toegankelijkheid en hinder. Een visualisatie kan deze belangen zichtbaar maken.", "Residents have different concerns about appearance, access and disturbance. A visualization can make those concerns visible."),
        ("Bouw een browserweergave met illustratieve afmetingen, een vaste projectgrens en opmerkingen per variant. Exporteer een gesprekssamenvatting.", "Build a browser view with illustrative dimensions, a fixed project boundary and comments per alternative. Export a consultation summary."),
        ("Lever een vergelijking en verslag. Bereken geen geluid, certificeer geen afstanden en voorspel geen minder bezwaren.", "Deliver a comparison and record. Compute no acoustics, certify no clearances and predict no reduction in objections."),
        ("Bouwbaarheid vraagt toetsing van geluid, koeling, toegang en veiligheid. Bevoegd gezag en formele procedures blijven nodig; een export is geen vergunning of bindend akkoord.", "Buildability needs acoustic, cooling, access and safety assessment. Competent authorities and formal procedures remain necessary; an export is not a permit or binding agreement."),
        "One illustrative site; assumed dimensions and clearances",
        [("Bouw twee of drie visuele varianten met duidelijke aanname-labels.", "Build two or three visual alternatives with clear assumption labels."), ("Voeg opmerkingen, afwegingen en een exporteerbare samenvatting toe.", "Add comments, tradeoffs and an exportable summary.")],
        ("Zijn de bermen akoestisch en thermisch veilig?", "Are the berms acoustically and thermally safe?"),
        ("Dat is niet onderzocht. De afmetingen zijn illustratief; de demo bevat geen akoestische of thermische berekening.", "That has not been studied. Dimensions are illustrative; the demo contains no acoustic or thermal calculation."),
    ),
    _concept(
        "WIN-10",
        ("WinterSchild: elektrische en hybride warmte", "WinterSchild: Electric and Hybrid Heat"),
        ("Vergelijk uurprofielen met expliciete COP-, comfort- en brandstofaannamen.", "Compare hourly profiles with explicit COP, comfort and fuel assumptions."),
        ("Warmtevraag en elektrische piek hangen af van gebouw, weer, rendement en reserveverwarming. Eén voorbeeld geeft geen nationaal percentage.", "Heat demand and electric peak depend on building, weather, efficiency and backup heating. One example gives no national percentage."),
        ("Bouw één vereenvoudigd archetype met temperatuurafhankelijke COP, warmtebalans, comfortgrens en begrensde reservebrandstof.", "Build one simplified archetype with temperature-dependent COP, heat balance, comfort limit and limited backup fuel."),
        ("Toon elektrische piek, warmte, onvervulde vraag, brandstof en kostengevoeligheid. Leid geen veilige trafotemperatuur of nationale besparing af.", "Show electric peak, heat, unmet demand, fuel and cost sensitivity. Infer no safe transformer temperature or national saving."),
        ("Uitvoering vraagt gebouwgegevens, toestelgrenzen, toestemming en bevestigde brandstofbeschikbaarheid. Waterstofnettoegang en transformatorveiligheid zijn niet aangetoond.", "Deployment needs building data, equipment limits, permission and confirmed fuel availability. Hydrogen-network access and transformer safety are not established."),
        "One heat-demand archetype; no assumed hydrogen-network access",
        [("Bouw warmtebalans, COP en begrensde elektrische en brandstofcapaciteit.", "Build heat balance, COP and limited electric and fuel capacity."), ("Voeg comfort, onvervulde vraag en gevoeligheidsdiagrammen toe.", "Add comfort, unmet demand and sensitivity charts.")],
        ("Bewijst het model veilige transformatorbedrijfsvoering?", "Does the model prove safe transformer operation?"),
        ("Nee. Het vergelijkt warmtescenario's en bevat geen gevalideerde beveiliging of levensduurberekening.", "No. It compares heating scenarios and contains no validated protection or lifetime calculation."),
    ),
]


def build_winning_ideas_payload() -> dict[str, Any]:
    """Assemble the deterministic, evidence-qualified concept comparison."""
    from hackathon_review import attach_review

    return attach_review({
        "dataset_id": "powerup_winning_ideas", "version": "2.0.0", "reference_date": "2026-10-30",
        "evidence_status": "bounded_proposals_with_editorial_comparison",
        "scoring_dimensions": SCORING_DIMENSIONS, "strategy_presets": STRATEGY_PRESETS,
        "team_skills": TEAM_SKILLS, "winning_ideas": WINNING_IDEAS,
        "submission_checklist": SUBMISSION_CHECKLIST,
    })
