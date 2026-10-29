"""
Curated Winning Hackathon Ideas, Jury Calibration Models, 30-Hour Sprint Blueprints &
3-Mode Localization (`nl` | `en` | `en-nl`) for `pages/hackathon_winning_ideas.html`
and `data/powerup_winning_ideas.json`.

Calibrated specifically to the PowerUp Drenthe Netcongestie Hackathon (12 & 13 Nov 2026):
- 5 Official Challenge Tracks (`TRK-01..TRK-05`) -> 2 High-Win-Probability Flagship Ideas per Track (`WIN-01..WIN-10`)
- 3 Official Jury Criteria (`JURY-01..JURY-03`) + 30-Hour MVP Buildability & Blue-Ocean Track Differentiation
- 5 Official Prize Categories (€1,000 Overall, €1,000 Student, €500 Design, €500 Impact, €250 Public + Partner Pilot)
"""

from __future__ import annotations

import sys
from typing import Any

sys.dont_write_bytecode = True

IDEAS_CSS = r"""
/* ============================================================================
   WINNING HACKATHON IDEAS LAB & JURY SIMULATOR — SCOPED STUDIO STYLES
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

IDEAS_UI_STRINGS: dict[str, dict[str, str]] = {
    "nl": {
        "hero_kicker": "Winnaars-Lab & Jury-Simulator • PowerUp Drenthe (12 & 13 nov 2026)",
        "hero_title": "10 Hoogste-Winstkans Hackathon-Ideeën & Uitvoerbare 30-Uurs Blauwdrukken",
        "hero_sub": (
            "Gekalibreerd op de 3 officiële PowerUp Drenthe jurycriteria (Knelpunt-specificiteit, Technische/Juridische Architectuur, "
            "Gekwantificeerde MW-Impact), 30-uurs MVP-haalbaarheid én Blue-Ocean track-concurrentie voor alle 5 Challenge Tracks."
        ),
        "sec_sim_title": "1. Interactieve Jury-Winstkans Simulator, Prijzen-Presets & Team-Matchmaker",
        "sec_sim_sub": "Pas jurygewichten, prijsdoel en jouw teamvaardigheden aan om alle 10 concepten live te herberekenen.",
        "sec_blueprint_title": "2. Diepte-Blauwdruk Inspector: Architectuur, 30u-Sprint, 120s-Video & Jury Q&A",
        "sec_blueprint_sub": "Klik op een idee in het kwadrant of klassement voor het volledige bouwplan, script en juryverdediging.",
        "sec_check_title": "3. Vrijdag 16:00u Inlever- & Finale-Checklist (HackPack v0.8)",
        "sec_check_sub": "Vink alle 8 verplichte jury- en videovoorwaarden af vóór de deadline van vrijdag 13 november 16:00 CET.",
        "tab_arch": "Architectuur & Jury-Radar",
        "tab_sprint": "30-Uurs Bouwplan & Repo-Data",
        "tab_video": "120s .MP4 Pitch Storyboard",
        "tab_qa": "4-Minuten Live Jury Q&A Verdediging",
        "lbl_presets": "Kies Strategie / Prijsdoel",
        "lbl_skills": "Jouw Team-Sterktes (Synergie-Bonus)",
        "lbl_tracks": "Filter op Officiële Track",
        "lbl_weights": "Live Jury- & Uitvoeringsgewichten",
    },
    "en": {
        "hero_kicker": "Winning Ideas Lab & Jury Simulator • PowerUp Drenthe (12 & 13 Nov 2026)",
        "hero_title": "10 Highest-Win-Probability Hackathon Ideas & Executable 30-Hour Blueprints",
        "hero_sub": (
            "Calibrated directly against the 3 official PowerUp Drenthe jury pillars (Bottleneck Specificity, Technical/Legal Architecture, "
            "Quantified MW Impact), 30-hour working MVP feasibility, and Blue-Ocean track competition across all 5 Challenge Tracks."
        ),
        "sec_sim_title": "1. Interactive Jury Win-Probability Simulator, Prize Presets & Team Matchmaker",
        "sec_sim_sub": "Tune jury weights, target prize category, and your team's skill mix to re-rank all 10 concepts in real time.",
        "sec_blueprint_title": "2. Deep-Dive Winning Blueprint: Architecture, 30h Sprint, 120s Video & Jury Q&A",
        "sec_blueprint_sub": "Select any concept in the quadrant plot or leaderboard to inspect its build plan, video script, and Q&A defense.",
        "sec_check_title": "3. Friday 16:00 Submission & Finale Readiness Checklist (HackPack v0.8)",
        "sec_check_sub": "Verify all 8 mandatory HackPack & jury requirements before the Friday 13 Nov 16:00 CET upload freeze.",
        "tab_arch": "Architecture & Jury Radar",
        "tab_sprint": "30-Hour Build Plan & Repo Accelerators",
        "tab_video": "120s .MP4 Pitch Storyboard",
        "tab_qa": "4-Minute Live Jury Q&A Defense",
        "lbl_presets": "Target Prize / Strategy Preset",
        "lbl_skills": "Your Team Strengths (Synergy Boost)",
        "lbl_tracks": "Filter by Official Challenge Track",
        "lbl_weights": "Live Jury & Execution Weights",
    },
    "en-nl": {
        "hero_kicker": "Winning Ideas Lab & Jury-Simulator • PowerUp Drenthe (12 & 13 Nov 2026)",
        "hero_title": "10 Highest-Win-Probability Hackathon Ideas (Kansrijkste Concepten & 30u Blauwdrukken)",
        "hero_sub": (
            "Calibrated on the 3 official PowerUp Drenthe jury pillars (Knelpunt Specificity, Energiewet 2026 Architecture, "
            "Quantified MW/Monteurs Impact), 30h MVP buildability, and Blue-Ocean track odds across all 5 Challenge Tracks."
        ),
        "sec_sim_title": "1. Interactive Jury Win-Probability Simulator, Prize Presets & Team-Matchmaker",
        "sec_sim_sub": "Adjust jury weights (weegfactoren), prize target, and team skills to dynamically rank all 10 concepts.",
        "sec_blueprint_title": "2. Deep-Dive Blueprint Inspector: Architectuur, 30h Sprint, 120s .MP4 & Jury Q&A",
        "sec_blueprint_sub": "Click any concept in the SVG matrix or ranked list for full engineering specs, pitch script & Q&A defense.",
        "sec_check_title": "3. Friday 16:00u Inlever- & Finale Readiness Checklist (HackPack v0.8)",
        "sec_check_sub": "Check off all 8 HackPack submission & finale rules before the Friday 13 Nov 16:00 CET deadline.",
        "tab_arch": "Architecture & Jury Radar (Knelpunt)",
        "tab_sprint": "30h Sprint Plan & Repo Data",
        "tab_video": "120s .MP4 Pitch Storyboard",
        "tab_qa": "4-Min Live Jury Q&A Defense",
        "lbl_presets": "Strategy / Prize Preset (Prijsdoel)",
        "lbl_skills": "Team Skill Mix (Team-Sterktes)",
        "lbl_tracks": "Challenge Track Filter (TRK-01..05)",
        "lbl_weights": "Jury & Sprint Weights (Weegfactoren)",
    },
}

SCORING_DIMENSIONS: list[dict[str, Any]] = [
    {
        "key": "knelpunt",
        "code": "JURY-01",
        "default_weight": 25,
        "label_nl": "JURY-01: Knelpunt-Specificiteit",
        "label_en": "JURY-01: Bottleneck Specificity",
        "label_ennl": "JURY-01: Bottleneck (Knelpunt) Specificity",
    },
    {
        "key": "architecture",
        "code": "JURY-02",
        "default_weight": 25,
        "label_nl": "JURY-02: Techniek & Energiewet",
        "label_en": "JURY-02: Tech & Legal Architecture",
        "label_ennl": "JURY-02: Architecture & Energiewet 2026",
    },
    {
        "key": "impact",
        "code": "JURY-03",
        "default_weight": 25,
        "label_nl": "JURY-03: MW & Maatschappelijke Impact",
        "label_en": "JURY-03: Quantified MW & Social Impact",
        "label_ennl": "JURY-03: Quantified MW & Wijk Impact",
    },
    {
        "key": "mvp_30h",
        "code": "EXEC-30H",
        "default_weight": 15,
        "label_nl": "Sprint: Werkend 30u-Prototype",
        "label_en": "Sprint: 30-Hour Working MVP",
        "label_ennl": "Sprint: 30h Working Prototype (MVP)",
    },
    {
        "key": "blue_ocean",
        "code": "EDGE-ODD",
        "default_weight": 10,
        "label_nl": "Strategie: Blue-Ocean Finalekans",
        "label_en": "Strategy: Blue-Ocean Track Odds",
        "label_ennl": "Strategy: Blue-Ocean Finale Odds",
    },
]

STRATEGY_PRESETS: list[dict[str, Any]] = [
    {
        "id": "overall_winner",
        "prize_eur": "€1,000",
        "label_nl": "Overall Jurywinnaar (€1.000)",
        "label_en": "Overall Jury Winner (€1,000)",
        "label_ennl": "Overall Jury Winner (€1,000 Hoofdprijs)",
        "weights": {"knelpunt": 26, "architecture": 26, "impact": 26, "mvp_30h": 14, "blue_ocean": 8},
    },
    {
        "id": "blue_ocean",
        "prize_eur": "Top-2 Track",
        "label_nl": "Hoogste Finalekans (Blue Ocean)",
        "label_en": "Highest Finale Odds (Blue Ocean)",
        "label_ennl": "Highest Finale Odds (Blue-Ocean Track)",
        "weights": {"knelpunt": 20, "architecture": 18, "impact": 22, "mvp_30h": 15, "blue_ocean": 25},
    },
    {
        "id": "student_prize",
        "prize_eur": "€1,000",
        "label_nl": "Beste Studententeam (€1.000)",
        "label_en": "Best Student Team (€1,000)",
        "label_ennl": "Best Student Team (€1,000 Studentenprijs)",
        "weights": {"knelpunt": 22, "architecture": 26, "impact": 16, "mvp_30h": 28, "blue_ocean": 8},
    },
    {
        "id": "design_prize",
        "prize_eur": "€500",
        "label_nl": "Beste Design & UX (€500)",
        "label_en": "Best Design & Spatial UX (€500)",
        "label_ennl": "Best Design & UX (€500 Ontwerpprijs)",
        "weights": {"knelpunt": 18, "architecture": 18, "impact": 20, "mvp_30h": 26, "blue_ocean": 18},
    },
    {
        "id": "impact_prize",
        "prize_eur": "€500",
        "label_nl": "Meeste Impact & Draagvlak (€500)",
        "label_en": "Most Societal Impact (€500)",
        "label_ennl": "Most Impact (€500 Maatschappelijk)",
        "weights": {"knelpunt": 20, "architecture": 16, "impact": 38, "mvp_30h": 12, "blue_ocean": 14},
    },
    {
        "id": "partner_pilot",
        "prize_eur": "Pilot 2027",
        "label_nl": "DSO/Provincie Pilot-Adoptie",
        "label_en": "DSO / Province Pilot Adoption",
        "label_ennl": "Partner Co-Development Pilot (DSO)",
        "weights": {"knelpunt": 28, "architecture": 28, "impact": 24, "mvp_30h": 14, "blue_ocean": 6},
    },
]

TEAM_SKILLS: list[dict[str, Any]] = [
    {
        "id": "SKILL_DATA_GIS",
        "label_nl": "GIS, Python & Open Data",
        "label_en": "GIS, Python & Open Data",
        "label_ennl": "GIS, Python & PDOK Data",
    },
    {
        "id": "SKILL_POWER_MATH",
        "label_nl": "Elektrotechniek & Netwiskunde",
        "label_en": "Power Systems & Grid Math",
        "label_ennl": "Power Systems & DistFlow Math",
    },
    {
        "id": "SKILL_UI_3D",
        "label_nl": "Frontend, UX & 3D Visualisatie",
        "label_en": "Frontend, UX & 3D Design",
        "label_ennl": "Frontend, UX & 3D Visuals",
    },
    {
        "id": "SKILL_POLICY_PITCH",
        "label_nl": "Energiewet, Ecologie & Pitch",
        "label_en": "Energy Law, Ecology & Pitch",
        "label_ennl": "Energiewet, Ecologie & Pitch",
    },
]

SUBMISSION_CHECKLIST: list[dict[str, Any]] = [
    {
        "id": "CHK-01",
        "category": "JURY-01",
        "label_nl": "Exact station & fysiek knelpunt benoemd in de eerste 15 seconden",
        "label_en": "Named exact HS/MS station code & physical bottleneck in first 15s",
        "label_ennl": "Exact HS/MS station & physical knelpunt named in first 15s",
        "detail_nl": "Noem bijv. Hoogeveen (HGV 20,6 MW), Steenwijk (SW RENDO-grens) of Dwingelderveld Natura 2000 i.p.v. generieke 'netcongestie'.",
        "detail_en": "Cite concrete stations (e.g. Hoogeveen HGV 20.6 MW, Steenwijk SW RENDO boundary, or Dwingelderveld) rather than generic slogans.",
        "detail_ennl": "Cite concrete stations (Hoogeveen HGV 20.6 MW, Steenwijk SW RENDO enclave) rather than generic slogans.",
    },
    {
        "id": "CHK-02",
        "category": "SPRINT",
        "label_nl": "Donderdag 14:00u 'Version 0.0001' Pre-Pitch feedback verwerkt",
        "label_en": "Incorporated Thursday 14:00 'Version 0.0001' Challenge-Owner feedback",
        "label_ennl": "Thursday 14:00 'Version 0.0001' Pre-Pitch feedback incorporated",
        "detail_nl": "Noteer letterlijk het bezwaar van de Challenge Owner op donderdagmiddag en toon op vrijdag hoe jullie ontwerp dat oplost.",
        "detail_en": "Quote the Challenge Owner's exact Thursday critique in your Friday demo and show how your architecture solved it.",
        "detail_ennl": "Quote the Challenge Owner's Thursday critique and demonstrate the fix in your Friday video.",
    },
    {
        "id": "CHK-03",
        "category": "JURY-02",
        "label_nl": "Wettelijk & data-architectuurkader (Energiewet 2026 / ACM / EDSN) getoond",
        "label_en": "Explicit legal & data-flow compliance (Energiewet 2026 / ACM / EDSN)",
        "label_ennl": "Explicit Energiewet 2026 (Art. 3.109/3.110), ACM & EDSN compliance",
        "detail_nl": "Bewijs dat het idee mag onder de nieuwe Energiewet (1 jan 2026), ACM Prioriteringskader Cat 1–3 en AVG/GDPR (P4 k>=10).",
        "detail_en": "Prove legality under the Jan 2026 Energy Act, ACM Prioritization Cat 1–3, and GDPR smart-meter aggregation.",
        "detail_ennl": "Prove legality under the 2026 Energiewet, ACM Prioriteringskader Cat 1–3, and GDPR rules.",
    },
    {
        "id": "CHK-04",
        "category": "JURY-03",
        "label_nl": "Harde cijfers: vrijgespeelde MW, €/kW, monteurs-uren én woningen/bedrijven",
        "label_en": "Hard numbers: unlocked MW, €/kW cost, technician-hours & homes/firms",
        "label_ennl": "Audited numbers: MW unlocked, €/kW, monteurs-FTE & Woondeal homes",
        "detail_nl": "Combineer altijd fysieke MW-winst met monteurs-efficiëntie (FTE) en tastbare maatschappelijke baat voor Drenthe/Overijssel.",
        "detail_en": "Always pair MW peak relief with scarce DSO technician-hours (FTE) and tangible societal benefit for Drenthe.",
        "detail_ennl": "Pair MW peak relief with scarce monteurs-FTE productivity and societal benefit.",
    },
    {
        "id": "CHK-05",
        "category": "VIDEO",
        "label_nl": "Werkende software/hardware demo zichtbaar in beeld (geen pure slide-deck!)",
        "label_en": "Live working prototype shown on screen (not just static slides!)",
        "label_ennl": "Working interactive prototype recorded live (zero slideware-only!)",
        "detail_nl": "Minimaal 35 seconden schermopname van jullie klikbare kaart, solver of fysieke opstelling.",
        "detail_en": "Dedicate at least 35 seconds of the video to live interaction with your working map, solver, or hardware rig.",
        "detail_ennl": "Show at least 35 seconds of live interactive model/prototype execution.",
    },
    {
        "id": "CHK-06",
        "category": "VIDEO",
        "label_nl": "Videoduur strikt <= 120 seconden (.MP4, 1080p) & 0 auteursrecht-muziek",
        "label_en": "Video strictly <= 120 seconds (.MP4, 1080p) with zero copyrighted music",
        "label_ennl": "Video <= 120s (.MP4) & zero copyrighted audio (YouTube strike safe)",
        "detail_nl": "HackPack waarschuwing: YouTube blokkeert finale-inzendingen met commerciële achtergrondmuziek onmiddellijk!",
        "detail_en": "HackPack warning: YouTube automatically mutes or blocks submissions containing copyrighted background audio.",
        "detail_ennl": "HackPack rule: YouTube copyright strikes disqualify or mute finale videos—use clean voiceover only.",
    },
    {
        "id": "CHK-07",
        "category": "SCALE",
        "label_nl": "Maandagochtend Pilot-voorstel (90 dagen) + opschaling naar 12 provincies",
        "label_en": "Concrete 90-day Drenthe pilot ask + 12-province scalability proof",
        "label_ennl": "Concrete 90-day pilot proposal + 12-province scalability proof",
        "detail_nl": "Sluit af met een concreet proefgebied (bijv. HGV/RENDO Hoogeveen of Wijster) dat binnen 90 dagen kan starten.",
        "detail_en": "Close with a specific 90-day pilot boundary (e.g., Hoogeveen HGV/RENDO or Wijster) ready to launch in Q1 2027.",
        "detail_ennl": "End with a concrete 90-day pilot zone (e.g., Hoogeveen HGV/RENDO or Wijster) ready for Q1 2027.",
    },
    {
        "id": "CHK-08",
        "category": "FINALE",
        "label_nl": "4-minuten Microsoft Teams Q&A back-up schermen & rekenbewijs klaar",
        "label_en": "4-minute live Microsoft Teams Jury Q&A backup views & math proof ready",
        "label_ennl": "4-min live Teams Jury Q&A defense views & sensitivity math ready",
        "detail_nl": "De top-2 per track verdedigt live in 4 minuten Q&A; houd aannames, faalmodi (N-1) en kostenberekening direct paraat.",
        "detail_en": "Top-2 teams per track face 4 minutes of live Jury Q&A; keep N-1 failure modes and €/kW math one click away.",
        "detail_ennl": "Top-2 per track defend in 4-min live Teams Q&A; keep N-1 safety & €/kW math one click away.",
    },
]

WINNING_IDEAS_PART_1: list[dict[str, Any]] = [
    {
        "id": "WIN-01",
        "track_id": "TRK-05",
        "track_num": 5,
        "owner": "N.V. RENDO & Enexis Netbeheer",
        "is_blue_ocean": False,
        "prize_targets": ["OVERALL_1000", "PARTNER_PILOT", "IMPACT_500"],
        "ideal_skills": ["SKILL_DATA_GIS", "SKILL_POWER_MATH", "SKILL_UI_3D", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 98,
            "architecture": 96,
            "impact": 95,
            "mvp_30h": 93,
            "blue_ocean": 82,
            "design_ux": 91,
            "student_fit": 90,
        },
        "metrics": {
            "mw_or_hosting_gain": "+54.0 MW -> 327 MW Sequenced",
            "lead_time_saved": "+38% Value / Monteur-FTE",
            "bc_ratio": 8.4,
            "anchor_stations": "HGV (Hoogeveen), SW (Steenwijk), MP (Meppel), OMD",
            "pilot_horizon": "Q1 2027 (90 Days)",
        },
        "title_nl": "DON-Kompas: Enclave-Bewust Multi-DSO Beslismodel & Publieke Uitlegkaart",
        "title_en": "DON-Kompas: Enclave-Aware Multi-DSO Prioritization & Citizen Explainability Cockpit",
        "title_ennl": "DON-Kompas: Enclave-Aware Multi-DSO Beslismodel (TenneT + Enexis + N.V. RENDO)",
        "tagline_nl": (
            "Lost exact Track 5 op door TenneT 110 kV-grenzen, N.V. RENDO net-op-net enclaves (Hoogeveen/Steenwijk), "
            "monteurs-FTE schaarste en ACM 2026 Cat 1–3 maatschappelijke weging te verenigen met 1-klik burgeruitleg."
        ),
        "tagline_en": (
            "Directly answers Track 5 by coupling TenneT 110 kV locks, N.V. RENDO net-op-net enclave boundaries (Hoogeveen/Steenwijk), "
            "scarce technician-FTE budgets, and ACM 2026 Cat 1–3 priority weights with a 1-click citizen explainability card."
        ),
        "tagline_ennl": (
            "Couples TenneT 110 kV locks, N.V. RENDO net-op-net enclaves (HGV/SW), scarce monteurs-FTE knapsack optimization, "
            "and ACM 2026 Cat 1–3 societal priority with an automated 'Waarom deze wijk eerst?' citizen card."
        ),
        "knelpunt_nl": (
            "In de DON-regio (43 HS/MS-stations; 54,0 MW acuut tekort in 2026 oplopend naar 327,0 MW in 2035) plannen "
            "TenneT, Enexis en enclave-beheerder N.V. RENDO in gescheiden silo's. Op Hoogeveen (HGV: 2,5 -> 20,6 MW tekort, "
            "TenneT IBN 2033) en Steenwijk (SW: 100% opwekslot over de Drents-Overijsselse grens) blokkeren bovenliggende "
            "110 kV-knelpunten lokale MS/LS-investeringen, terwijl 430 Buurtaanpak-wijken vertraging oplopen door monteurstekort."
        ),
        "knelpunt_en": (
            "Across the 43 DON-region HS/MS stations (54.0 MW acute 2026 deficit growing to 327.0 MW by 2035), TenneT, Enexis, "
            "and enclave DSO N.V. RENDO sequence work in separate silos. At Hoogeveen (HGV: 2.5 -> 20.6 MW deficit, TenneT IBN 2033) "
            "and Steenwijk (SW: 100% solar feed-in lock straddling Drenthe/Overijssel), upstream 110 kV bottlenecks strand downstream "
            "MV/LV upgrades while technician scarcity stalls hundreds of neighborhood reinforcements."
        ),
        "knelpunt_ennl": (
            "Across 43 DON-regio HS/MS stations (54.0 MW 2026 tekort -> 327.0 MW by 2035), TenneT, Enexis & N.V. RENDO plan in silos. "
            "At Hoogeveen (HGV, TenneT IBN 2033) and Steenwijk (SW, 100% opwekslot), net-op-net dependencies and acute monteurs "
            "scarcity stall Woondeal housing and hospital/school connections."
        ),
        "architecture_nl": (
            "Tweetraps gemengd-geheeltallig beslismodel (MILP Knapsack + MCDA) bovenop PDOK WFS, Enexis IP2026-matrices en "
            "RENDO-voedingsgrenzen: (1) Berekent per werkpakket netto vrijgespeelde MW/MWh gecorrigeerd voor TenneT 110 kV vrijgavejaar; "
            "(2) Optimaliseert schaarse monteurs-FTE over koper versus flex-bruggen (GTO, RDT, TDTR); (3) Weegt ACM Prioriteringskader "
            "2026 (Cat 1 Congestieverzachters, Cat 2 Ziekenhuizen/Scholen/Defensie, Cat 3 Woningbouw); en (4) Genereert automatisch een "
            "juridisch toetsbare Publieke Uitlegkaart ('Waarom deze wijk eerst?') tegen willekeur (Art. 3.105 Energiewet)."
        ),
        "architecture_en": (
            "Bi-level integer knapsack + MCDA decision engine ingesting PDOK WFS boundaries, Enexis IP2026 CSVs, and RENDO enclave "
            "feeders: (1) Discounts downstream MV work if upstream TenneT 110 kV IBN is locked until 2033 unless paired with local flex; "
            "(2) Maximizes unlocked societal value per scarce technician-FTE hour; (3) Enforces ACM 2026 Prioritization Categories 1–3; "
            "and (4) Exports an auditable Citizen & Alderman Explainability Card proving objective non-discrimination."
        ),
        "architecture_ennl": (
            "Bi-level MILP monteurs-FTE knapsack + MCDA engine over PDOK WFS, Enexis IP2026 & N.V. RENDO net-op-net feeders, "
            "enforcing ACM 2026 Cat 1–3 societal weights and generating an objective 'Waarom deze wijk eerst?' burgerkaart "
            "(compliant with Energiewet Art. 3.105 non-discrimination)."
        ),
        "impact_nl": (
            "Verhoogt maatschappelijke opbrengst (vrijgespeelde Woondeal-woningen + MW) per monteurs-uur met +38% in de 9 RENDO- "
            "en 34 Enexis-gemeenten van Drenthe en Overijssel. Voorkomt 'stranded copper' vóór 2033 en verkort gemeentelijke MIEK-afstemming "
            "van maanden naar minuten (B/C-ratio 8,4x)."
        ),
        "impact_en": (
            "Delivers +38% more unlocked Woondeal homes and peak MW relief per technician-FTE across 9 RENDO and 34 Enexis "
            "municipalities in Drenthe & Overijssel, eliminates stranded MV copper ahead of 2033 TenneT upgrades, and compresses "
            "municipal pMIEK alignment from months to minutes (B/C ratio 8.4x)."
        ),
        "impact_ennl": (
            "+38% more Woondeal homes & MW unlocked per monteur-FTE across 9 RENDO + 34 Enexis DON municipalities, zero stranded MV "
            "copper before TenneT 2033 IBN, and instant pMIEK explainability (B/C = 8.4x)."
        ),
        "why_it_wins_nl": (
            "De meeste Track 5-teams tonen alleen Enexis-data en vergeten mede-eigenaar N.V. RENDO én het monteurstekort! Door de "
            "net-op-net grens bij Hoogeveen/Steenwijk + monteurs-FTE + de burger-uitlegkaart live te demonstreren, raak je alle 4 "
            "criteria van de Challenge Owners tegelijk."
        ),
        "why_it_wins_en": (
            "90% of Track 5 competitors plot Enexis data alone and forget co-owner N.V. RENDO and technician scarcity! Explicitly "
            "solving the Hoogeveen/Steenwijk net-op-net enclave boundary + FTE knapsack + public explainability card hits every single "
            "checkbox on the RENDO/Enexis scorecard."
        ),
        "why_it_wins_ennl": (
            "Most Track 5 teams ignore co-owner N.V. RENDO! Modelling the HGV/SW net-op-net enclave boundary + monteurs-FTE knapsack + "
            "citizen explainability card hits 100% of the Challenge Owners' rubric."
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "Owner Q&A + v0.0001 Pre-Pitch",
                "deliverable_nl": "Laad de 43 DON-stations uit deze repo en valideer met RENDO/Enexis de monteurs-FTE ratio en HGV/SW overdrachtsgrens.",
                "deliverable_en": "Load the 43 DON stations from this repo and validate FTE ratios & HGV/SW transfer limits with RENDO/Enexis mentors.",
                "deliverable_ennl": "Boot the 43 DON-station dataset & validate monteurs-FTE constraints at the Thu 14:00 v0.0001 Pre-Pitch.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "FTE-Knapsack & Enclave Solver",
                "deliverable_nl": "Bouw de live FTE-budget schuifbalk (bijv. 40..120 monteurs) die direct berekent welke wijken koper krijgen vs. tijdelijke RDT/GTO-brug.",
                "deliverable_en": "Implement live FTE budget slider (40..120 technicians) dynamically assigning copper vs. interim RDT/GTO bridges.",
                "deliverable_ennl": "Build live monteurs-FTE knapsack slider assigning copper vs. interim RDT/GTO flex bridges.",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "Burger-Uitlegkaart Generator",
                "deliverable_nl": "Voeg 1-klik export toe van een begrijpelijke B1-taalniveau Wijk-Uitlegkaart voor wethouders en bewoners.",
                "deliverable_en": "Add 1-click export of a plain-language Neighborhood Explainability Card for aldermen and residents.",
                "deliverable_ennl": "Add 1-click plain-Dutch 'Waarom deze wijk eerst?' PDF/SVG explainability card.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "120s .MP4 Opname & Freeze",
                "deliverable_nl": "Neem 45s schermdemo op van Hoogeveen (HGV) + Steenwijk (SW), monteer zonder muziek (<115s) en upload vóór 16:00u.",
                "deliverable_en": "Record crisp 45s screen capture zooming into Hoogeveen (HGV) + Steenwijk (SW), render clean voiceover (<115s), upload.",
                "deliverable_ennl": "Record 45s HGV/SW live demo, voiceover-only edit (<115s), upload before Fri 16:00 CET.",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. Visceral Enclave Hook",
                "script_nl": "Zoom in op Hoogeveen (HGV): 20,6 MW tekort tot 2033, waar TenneT 110 kV, Enexis én N.V. RENDO elkaar raken en 1.400 woningen wachten.",
                "script_en": "Zoom onto Hoogeveen (HGV): 20.6 MW deficit until 2033 where TenneT 110 kV, Enexis, and N.V. RENDO meet while 1,400 homes wait.",
                "script_ennl": "Zoom into Hoogeveen (HGV): 20.6 MW deficit until 2033 across the TenneT-Enexis-RENDO net-op-net boundary.",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live Cockpit & FTE Slider",
                "script_nl": "Verschuif live het monteurs-budget en ACM Cat 1–3 gewichten: zie hoe DON-Kompas scholen/woningen vrijspeelt met flex vóór koper.",
                "script_en": "Drag the technician-FTE slider and ACM Cat 1–3 weights live: watch DON-Kompas sequence flex bridges ahead of 2033 copper.",
                "script_ennl": "Adjust monteurs-FTE & ACM Cat 1–3 sliders live to sequence flex bridges before 2033 copper.",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Citizen Explainability & ROI",
                "script_nl": "Klik op 'Genereer Wijkkaart': bewijs +38% meer maatschappelijke waarde per monteur én transparante B1-uitleg voor de gemeenteraad.",
                "script_en": "Click 'Generate Neighborhood Card': prove +38% societal value per technician plus transparent explainability for municipal councils.",
                "script_ennl": "Click 'Wijkkaart': +38% societal value per monteur-FTE + legally auditable council transparency.",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. 90-Day Pilot Call to Action",
                "script_nl": "Klaar voor een 90-dagen proef in Q1 2027 op de grens Hoogeveen–Steenwijkerland samen met RENDO, Enexis en pMIEK Drenthe.",
                "script_en": "Ready for a 90-day Q1 2027 pilot across the Hoogeveen–Steenwijkerland corridor with RENDO, Enexis, and pMIEK Drenthe.",
                "script_ennl": "Propose a 90-day Q1 2027 pilot on the Hoogeveen–Steenwijkerland Enexis/RENDO corridor.",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Mag een netbeheerder wettelijk de ene wijk voorrang geven op de andere zonder het verbod op discriminatie te schenden?",
                "question_en": "Can a DSO legally prioritize one neighborhood over another without violating statutory non-discrimination?",
                "question_ennl": "Does neighborhood prioritization violate Energiewet Art. 3.105 non-discrimination?",
                "answer_nl": "Ja, mits gebaseerd op het ACM Prioriteringskader (1 jan 2026: Cat 1 Congestieverzachters, Cat 2 Veiligheid/Zorg/Scholen, Cat 3 Woningbouw) en objectieve fysieke uitvoerbaarheid (monteurs/110 kV vrijgave). Onze Uitlegkaart logt exact die objectieve formule.",
                "answer_en": "Yes, strictly within the ACM Prioritization Framework (effective 1 Jan 2026: Cat 1 Grid Relievers, Cat 2 Care/Schools/Security, Cat 3 Housing) plus objective engineering feasibility (110 kV release & FTE). Our Explainability Card logs that exact audit trail.",
                "answer_ennl": "Yes—ACM's Jan 2026 Prioriteringskader (Cat 1–3) + objective pMIEK/engineering feasibility explicitly permit transparent ranking.",
            },
            {
                "question_nl": "Hoe gaan jullie om met ontbrekende fijnmazige LS-data tussen Enexis en N.V. RENDO?",
                "question_en": "How does your model operate when granular LV feeder data across Enexis and RENDO is incomplete?",
                "question_ennl": "How do you handle missing granular LV data across the Enexis/RENDO boundary?",
                "answer_nl": "Het model draait direct op openbare IP2026 HS/MS-data + CBS buurtstatistieken + geaggregeerde P4 slimme-meter spanningsbanden (k>=10 AVG-veilig) en verfijnt automatisch zodra RENDO MS-veldtellingen inplugt.",
                "answer_en": "It boots immediately on public IP2026 HS/MS tables + CBS neighborhood stats + GDPR-safe k>=10 smart-meter voltage bands, and refines seamlessly as internal RENDO/Enexis MV bay counts are plugged in.",
                "answer_ennl": "Boots Day 1 on open IP2026 + CBS + GDPR-safe (k>=10) P4 cluster stats, upgrading smoothly with internal MV bay telemetry.",
            },
        ],
        "repo_accelerators": [
            {"label": "Live DON-Regio 43-Station Map", "href": "powerup_drenthe.html#pu-sec-don"},
            {"label": "119-Station IP2026 CSV", "href": "../data/enexis_hs_ms_stations_ip2026_matrix.csv"},
            {"label": "Track 5 JSON Payload", "href": "../data/powerup_drenthe_hackathon_tracks.json"},
        ],
    },
    {
        "id": "WIN-02",
        "track_id": "TRK-04",
        "track_num": 4,
        "owner": "Provincie Drenthe (Natuur & Draagvlak)",
        "is_blue_ocean": True,
        "prize_targets": ["OVERALL_1000", "IMPACT_500", "DESIGN_500", "PARTNER_PILOT"],
        "ideal_skills": ["SKILL_DATA_GIS", "SKILL_UI_3D", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 95,
            "architecture": 92,
            "impact": 97,
            "mvp_30h": 92,
            "blue_ocean": 99,
            "design_ux": 94,
            "student_fit": 91,
        },
        "metrics": {
            "mw_or_hosting_gain": "0.00 mol N/ha/yr + 14 Stations Accelerated",
            "lead_time_saved": "-2.5 to -3.5 Years Permitting",
            "bc_ratio": 6.9,
            "anchor_stations": "NB-WT-i1 (Wijster), DV (Diever), BV (Beilen), EMW/VO",
            "pilot_horizon": "Q2 2027 Spatial Trace",
        },
        "title_nl": "NatuurSpoor 0.0: Stikstofloos Elektrisch Boren (e-HDD) & Drents Bijenlint-Tracéplanner",
        "title_en": "NatuurSpoor 0.0: Zero-Nitrogen Electric HDD & Biodiverse Corridor Co-Router",
        "title_ennl": "NatuurSpoor 0.0: Zero-Nitrogen (AERIUS 0.00) e-HDD & Drents Heide-/Bijenlint Router",
        "tagline_nl": (
            "Dé #1 Blue-Ocean finalekans (Track 4): combineert PDOK Natura 2000 A*-tracéoptimalisatie en stikstofvrij elektrisch "
            "gestuurd boren (AERIUS = 0,00 mol/ha/jr) met een betaald 'Drents Heide- & Bijenlint' boven ondergrondse kabels."
        ),
        "tagline_en": (
            "The #1 Blue-Ocean Finale lock (Track 4): unites PDOK Natura 2000 least-impact A* cable routing and zero-nitrogen "
            "battery-electric directional drilling (AERIUS = 0.00 mol/ha/yr) with a paid 'Drenthe Heather & Pollinator Ribbon' servitude."
        ),
        "tagline_ennl": (
            "Blue-Ocean Track 4 standout: pairs PDOK Natura 2000 A* routing + battery-electric HDD (AERIUS = 0.00 mol N/ha/yr) "
            "with a landowner-paid Drents Heide- & Bijenlint ecological right-of-way."
        ),
        "knelpunt_nl": (
            "Van de 8–10 jaar doorlooptijd voor nieuwe Drentse HS/MS-stations en 20/110 kV-kabeltracés (zoals Wijster NB-WT-i1, "
            "Beilen BV en Diever DV nabij het Dwingelderveld, Drents-Friese Wold en Bargerveen) gaat 75% verloren aan vergunningen, "
            "AERIUS-stikstofblokkades (>0,005 mol N/ha/jr van dieselgraafmachines) en Raad van State-beroepen van grondeigenaren."
        ),
        "knelpunt_en": (
            "Up to 75% of the 8–10 year lead time for Drenthe substations and 20/110 kV cable corridors (around Wijster NB-WT-i1, "
            "Beilen BV, and Diever DV bordering Dwingelderveld, Drents-Friese Wold, and Bargerveen Natura 2000 reserves) is lost to "
            "spatial permitting, diesel-trenching AERIUS nitrogen lockouts (>0.005 mol N/ha/yr), and landowner Council of State appeals."
        ),
        "knelpunt_ennl": (
            "75% of the 8–10 yr substation/cable lead time in Drenthe (Wijster NB-WT-i1, Diever DV near Dwingelderveld & Bargerveen) "
            "is consumed by Omgevingswet permits, AERIUS nitrogen deposition (>0.005 mol N/ha/yr), and Raad van State appeals."
        ),
        "architecture_nl": (
            "Geospatiale multi-criteria tracé-engine op PDOK Natura 2000, Natuurnetwerk Nederland (NNN) en BRO-grondwaterlagen: "
            "(1) Berekent een A*-pad dat kwetsbare hoogveen-/heidekernen ontwijkt of diep onderboort via batterij-elektrische Horizontal "
            "Directional Drilling (e-HDD gevoed door mobiele BESS -> exact 0,00 mol NOx/ha/jr in AERIUS); en (2) Koppelt elk kabeltracé "
            "aan een 'Natuur-Zakelijk Recht' waarbij boeren/aanwonenden een jaarlijkse ecologische beheervergoeding ontvangen voor een "
            "3 meter breed bloemrijk bijen- en heidelint (worteldiepte <40 cm, 100% veilig voor 1,2 m diepe XLPE-kabels!)."
        ),
        "architecture_en": (
            "Geospatial A* corridor optimizer over PDOK Natura 2000, Ecological Main Structure (NNN), and soil/groundwater WFS layers: "
            "(1) Replaces open diesel trenching near sensitive habitats with mobile-BESS-powered electric Horizontal Directional Drilling "
            "(e-HDD -> strictly 0.00 mol NOx/ha/yr in AERIUS); and (2) Bundles an annual 'Biodiversity Easement' paying farmers/residents "
            "to maintain shallow-rooted (<40 cm) native heather & pollinator strips safely above 1.2 m deep underground MV cables."
        ),
        "architecture_ennl": (
            "PDOK Natura 2000 + BRO A* corridor router pairing BESS-fed electric HDD (AERIUS = 0.00 mol N/ha/yr, zero groundwater "
            "drawdown) with an annual farmer/citizen Biodiversity Easement (<40 cm shallow-root pollinator strip above 1.2 m cables)."
        ),
        "impact_nl": (
            "Verkort vergunning- en beroepsprocedures met 2,5 tot 3,5 jaar op 14 Drentse stations, elimineert 100% van de aanleg-stikstof "
            "én levert +18 km meetbare biodiversiteitswinst (Natuurwinst) op in plaats van landschapsschade (B/C-ratio 6,9x)."
        ),
        "impact_en": (
            "Cuts spatial permitting and legal appeal delays by 2.5–3.5 years across 14 Drenthe stations, achieves 100% zero construction "
            "nitrogen near Natura 2000 sites, and creates +18 km of measurable pollinator corridor net-gain (B/C ratio 6.9x)."
        ),
        "impact_ennl": (
            "Saves 2.5–3.5 years on Omgevingswet/appeal timelines across 14 Drenthe stations, 0.00 mol N/ha/yr AERIUS deposition, "
            "and +18 km native heather/pollinator net-gain (B/C = 6.9x)."
        ),
        "why_it_wins_nl": (
            "Strategisch geheim: >80% van de programmeurs duikt op Track 2 of 5, terwijl Track 4 óók 2 gegarandeerde finaleplekken heeft! "
            "Een team dat hier een echte kwantitatieve GIS + AERIUS 0.00 + Bijenlint-rekentool neerzet, wint bijna gegarandeerd Track 4 én "
            "maakt enorme kans op €1.000 Overall en €500 Meeste Impact."
        ),
        "why_it_wins_en": (
            "Strategic secret: >80% of coders crowd into Tracks 2 & 5, yet Track 4 gets the exact same 2 Finale slots! Bringing hard "
            "quantitative GIS + AERIUS 0.00 math + shallow-root cable safety to Track 4 virtually locks a Finale spot and dominates "
            "both €500 Most Impact and €1,000 Overall."
        ),
        "why_it_wins_ennl": (
            "Blue-Ocean math: Track 4 awards 2 Finale slots just like crowded Tracks 2 & 5! Bringing real PDOK GIS + AERIUS 0.00 + "
            "shallow-root cable physics gives the highest mathematical probability of reaching the Finale and winning €1,000 / €500."
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "Drenthe Natura 2000 & Owner Check",
                "deliverable_nl": "Plot Dwingelderveld + Bargerveen polygonen naast station Wijster (NB-WT-i1) & Diever (DV); valideer met Provincie Drenthe bij 14:00u Pre-Pitch.",
                "deliverable_en": "Overlay Dwingelderveld & Bargerveen Natura 2000 zones onto Wijster (NB-WT-i1) & Diever (DV); validate with Provincie Drenthe at 14:00.",
                "deliverable_ennl": "Overlay Dwingelderveld/Bargerveen onto Wijster (NB-WT-i1) & validate with Provincie Drenthe at 14:00 Pre-Pitch.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "Diesel vs. e-HDD + A* Router",
                "deliverable_nl": "Bouw vergelijkingsscherm: 'Conventioneel Diesel Sleuftracé' (stikstofslot + 6,5 jr) vs. 'NatuurSpoor e-HDD + Bijenlint' (0,00 mol + 3,2 jr).",
                "deliverable_en": "Build side-by-side route comparator: 'Diesel Open Trench' (AERIUS lock + 6.5 yr) vs. 'NatuurSpoor e-HDD + Pollinator Strip' (0.00 mol + 3.2 yr).",
                "deliverable_ennl": "Build interactive route comparator: Diesel Trench (AERIUS lock) vs. e-HDD + Bijenlint (0.00 mol N/ha/yr).",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "Grond- & Bijenlint Vergoedingscalculator",
                "deliverable_nl": "Voeg per-perceel opbrengstmodule toe (€/m² zakelijk recht + ANLb-beheervergoeding + worteldiepte-veiligheidscheck <40 cm).",
                "deliverable_en": "Add landowner payout calculator (€/m² easement + ANLb ecological stewardship fee + <40 cm root-depth thermal/cable check).",
                "deliverable_ennl": "Add farmer/landowner ANLb payout & <40 cm root-depth XLPE thermal safety check.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "Visuele 120s .MP4 Pitch",
                "deliverable_nl": "Toon de kaartanimatie rond Dwingelderveld -> Wijster, de doorsnede van kabel + bijenlint en lever strak onder 120s in.",
                "deliverable_en": "Showcase the Dwingelderveld -> Wijster trace animation, cross-section of 1.2 m cable + pollinator strip, and submit.",
                "deliverable_ennl": "Record Dwingelderveld -> Wijster trace + cable/bijenlint cross-section (<115s .MP4).",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. The 7-Year Permitting Trap",
                "script_nl": "Kabels leggen duurt 6 maanden; vergunningen, stikstof en bezwaren in Drenthe duren 7 jaar! Kijk naar station Wijster vlak bij het Dwingelderveld.",
                "script_en": "Laying MV cable takes 6 months; permits, nitrogen locks, and appeals in Drenthe take 7 years! Look at Wijster next to Dwingelderveld.",
                "script_ennl": "Pulling cable takes 6 months; nitrogen & appeals take 7 years! Zoom into Wijster beside Dwingelderveld.",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live NatuurSpoor A* Demo",
                "script_nl": "Klik tussen twee stations: NatuurSpoor vervangt dieselgraven door elektrisch gestuurd boren (AERIUS = 0,00!) en kiest het minst kwetsbare tracé.",
                "script_en": "Click two nodes: NatuurSpoor swaps diesel trenching for BESS-fed electric HDD (AERIUS = 0.00!) along the least-impact corridor.",
                "script_ennl": "Click start/end: NatuurSpoor computes the least-impact path with BESS electric HDD (AERIUS = 0.00 mol/ha/yr).",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Farmer Co-Benefit & Cable Physics",
                "script_nl": "Boven de 1,2 m diepe kabel groeit een ondiep wortelend Drents Bijenlint (<40 cm): 0 boomwortelschade, wél jaarlijkse vergoeding voor boer en natuur!",
                "script_en": "Above the 1.2 m cable sits a paid shallow-root (<40 cm) Drenthe Pollinator Ribbon: zero tree-root risk, annual stewardship income for farmers!",
                "script_ennl": "Shallow-root (<40 cm) Bijenlint above 1.2 m XLPE cable: zero root damage, paid farmer stewardship & biodiversity gain!",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. Drenthe Pilot Tracé 2027",
                "script_nl": "Versnelt Drentse netuitbreiding met 3 jaar mét aantoonbare natuurwinst—direct inzetbaar op tracé Wijster–Beilen in 2027.",
                "script_en": "Cuts Drenthe grid permitting by 3 years while delivering net-positive nature—ready to pilot on the Wijster–Beilen corridor in 2027.",
                "script_ennl": "Cuts permitting by 3 years with measurable natuurwinst—ready for the 2027 Wijster–Beilen trace.",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Tasten plantenwortels of uitdroging van de bodem boven het bijenlint de warmteafvoer (ampacity) en mantel van 20 kV-kabels niet aan?",
                "question_en": "Won't plant roots or soil drying under a biodiversity strip damage the 20 kV cable jacket or degrade thermal ampacity?",
                "question_ennl": "Do plant roots or soil drying hurt 20 kV XLPE cable jackets or NEN 3650 safety?",
                "answer_nl": "Bomen zijn inderdaad verboden boven kabels (NEN 3650), maar inheemse kruiden/heide wortelen <35 cm diep terwijl MS-kabels op 1,0–1,2 m liggen (of 6+ m bij e-HDD). Sterker nog: kruidige bodembedekking houdt bodemvocht vast en verlaagt thermische bodemweerstand t.o.v. kale grond!",
                "answer_en": "Deep-rooted trees violate NEN 3650, which is why our contract mandates native heather/wildflower mixes with <35 cm root depth above 1.0–1.2 m cables (or >6 m e-HDD). Better yet, herbaceous groundcover retains soil moisture, lowering soil thermal resistivity during summer solar peaks!",
                "answer_ennl": "Trees are excluded per NEN 3650; native heather/wildflowers root <35 cm above 1.2 m cables and retain soil moisture, improving summer cable cooling!",
            },
            {
                "question_nl": "Elektrisch gestuurd boren (e-HDD) met mobiele batterijen is toch duurder per meter dan een open sleuf?",
                "question_en": "Isn't battery-electric directional drilling (e-HDD) more expensive per meter than open diesel trenching?",
                "question_ennl": "Isn't e-HDD + mobile BESS more expensive per meter than open trenching?",
                "answer_nl": "Alleen op de kruisingen met Natura 2000/NNN (<18% van de tracélengte) zetten we e-HDD in; die meerprijs van ~€140/m verdient zich 15x terug doordat je 3 jaar maatschappelijke congestieschade (miljoenen €/jaar per station) en bronbemaling-vergunningen uitspaart.",
                "answer_en": "e-HDD is deployed selectively on the <18% of corridor length intersecting Natura 2000/wetlands; its ~€140/m delta pays back 15x over by avoiding 3 years of multi-million-euro station congestion delay and dewatering permits.",
                "answer_ennl": "Selective e-HDD on the <18% sensitive segments (~€140/m delta) pays back 15x by saving 3 years of multi-million-euro congestion lockouts.",
            },
        ],
        "repo_accelerators": [
            {"label": "PDOK 12-Province & Drenthe GeoJSON", "href": "../data/nl_provinces_pdok_cbs_2024.json"},
            {"label": "Drenthe HS/MS Stations (IP2026)", "href": "../data/enexis_hs_ms_stations_ip2026_matrix.csv"},
            {"label": "Track 4 Coverage & Gap Audit", "href": "powerup_drenthe.html?track=TRK-04"},
        ],
    },
    {
        "id": "WIN-03",
        "track_id": "TRK-03",
        "track_num": 3,
        "owner": "Provincie Drenthe (Bedrijventerrein v/d Toekomst)",
        "is_blue_ocean": False,
        "prize_targets": ["IMPACT_500", "OVERALL_1000", "PUBLIC_250", "PARTNER_PILOT"],
        "ideal_skills": ["SKILL_POWER_MATH", "SKILL_DATA_GIS", "SKILL_UI_3D", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 96,
            "architecture": 94,
            "impact": 98,
            "mvp_30h": 90,
            "blue_ocean": 86,
            "design_ux": 90,
            "student_fit": 88,
        },
        "metrics": {
            "mw_or_hosting_gain": "3.25x GTV Compression + 600 Homes Heated",
            "lead_time_saved": "Immediate 2026 Expansion (0 Copper Wait)",
            "bc_ratio": 7.6,
            "anchor_stations": "HGV (Buitenvaart / Krakeel), EMW/VO (Bargermeer / Angelslo)",
            "pilot_horizon": "Q2 2027 GTO + WarmteBuffer",
        },
        "title_nl": "BuurtSynergie GTO+: Bedrijventerrein Groepscontract (3,25x) met Sociale Wijk-Overloopklep",
        "title_en": "BuurtSynergie GTO+: Business-Park Group Contract (3.25x) with Social-Neighborhood Spillover",
        "title_ennl": "BuurtSynergie GTO+: Art. 3.110 Energy Hub (3.25x GTV) + WijkWarmte Social Spillover",
        "tagline_nl": (
            "Verbindt een <1s hardware-vergrendelde Groepstransportovereenkomst (GTO, 3,25x piekcompressie op Buitenvaart/Bargermeer) "
            "met een automatische 'Sociale Overloopklep' die afgeregelde €0-zonnestroom & restwarmte naar omliggende corporatiewoningen stuurt."
        ),
        "tagline_en": (
            "Links a <1s hardware-interlocked Group Transport Contract (GTO, 3.25x peak compression on Buitenvaart/Bargermeer) "
            "with an automated 'Social Spillover Valve' routing curtailed €0 midday solar & industrial waste heat into adjacent social housing."
        ),
        "tagline_ennl": (
            "Pairs <1s interlocked GTO (3.25x Pannenweg II GTV compression) on Drenthe business parks with an automated Social "
            "Spillover Valve feeding €0 curtailed PV & waste heat into neighboring woningcorporatie districts."
        ),
        "knelpunt_nl": (
            "Op Drentse bedrijventerreinen zoals Buitenvaart Hoogeveen (HGV) en Bargermeer Emmen (EMW/VO: 7,8 -> 41,3 MW tekort) "
            "zitten individuele bedrijven op slot omdat gecontracteerde GTV's voor 55% onbenut zijn maar niet gedeeld worden, terwijl "
            "zonnedaken 's zomers worden afgeknepen en naastgelegen wijken (Krakeel, Angelslo) kampen met energiearmoede en hoge gasrekeningen."
        ),
        "knelpunt_en": (
            "On Drenthe business parks like Buitenvaart Hoogeveen (HGV) and Bargermeer Emmen (EMW/VO: 7.8 -> 41.3 MW deficit), "
            "firms are locked in the queue while 55% of contracted individual GTV sits idle, rooftop PV is curtailed at negative midday "
            "prices, and neighboring post-war districts (Krakeel, Angelslo) suffer energy poverty."
        ),
        "knelpunt_ennl": (
            "At Buitenvaart Hoogeveen (HGV) and Bargermeer Emmen (EMW/VO), factories sit frozen behind unused individual GTV headroom "
            "and midday solar curtailment while adjacent neighborhoods (Krakeel, Angelslo) face high gas bills."
        ),
        "architecture_nl": (
            "Coöperatieve Energy Hub onder Art. 3.110 Energiewet (GTO) + EDSN Allocatie 2.0 (MLOEA nevenaansluitingen): "
            "(1) Real-time PLC/IEC 61850 stroombegrenzer bewaakt één gezamenlijk park-GTV plafond (<1 s fail-safe trip, precies "
            "zoals Enexis eist bij Pannenweg II); (2) Interne Shapley-waarde verrekening verdeelt vrijgevallen transportruimte eerlijk "
            "tussen koelhuizen, e-vrachtwagens en metaalbedrijven; en (3) De 'Buurt-Overloopklep' stuurt elke kWh boven 85% teruglevergrens "
            "automatisch naar een 85 °C WijkWarmteBuffer / collectieve warmtepomp van de woningcorporatie (Woonconcept / Domesta)."
        ),
        "architecture_en": (
            "Cooperative Energy Hub under 2026 Energy Act Art. 3.110 (GTO) + EDSN Allocatie 2.0 (MLOEA multi-EAN sharing): "
            "(1) Sub-second IEC 61850 hardware interlock enforces a single collective park GTV cap (<1 s fail-safe); (2) Fair Shapley-value "
            "internal clearing shares asynchronous load across cold-storage, e-trucks, and manufacturing; and (3) Automated 'Social Spillover "
            "Valve' diverts curtailed midday PV into an 85 °C seasonal/diurnal thermal buffer for 600 adjacent social-housing homes."
        ),
        "architecture_ennl": (
            "Art. 3.110 GTO + EDSN MLOEA hub with <1 s IEC 61850 hardware GTV interlock, fair Shapley internal billing, and an "
            "automated Social Spillover Valve charging an 85 °C WijkWarmteBuffer for 600 adjacent Woonconcept/Domesta homes."
        ),
        "impact_nl": (
            "Vergroot aansluitruimte op hetzelfde MS-veld met 3,25x (bewezen Pannenweg II-factor: 12 MW activiteit op 3,7 MW GTV), "
            "voorkomt 92% zonne-curtailment en verlaagt de warmterekening van 600 omliggende huurwoningen met ~€420/jaar (B/C-ratio 7,6x)."
        ),
        "impact_en": (
            "Unlocks 3.25x business-park growth on the exact same MV feeder (proven Pannenweg II ratio: 12 MW activity inside 3.7 MW GTV), "
            "eliminates 92% of rooftop PV curtailment, and cuts heating bills by ~€420/yr across 600 neighboring social-housing units (B/C 7.6x)."
        ),
        "impact_ennl": (
            "3.25x GTV peak compression (12 MW unlocked on 3.7 MW feeder), -92% solar curtailment, and -€420/yr heating cost for "
            "600 adjacent social-housing households (B/C = 7.6x)."
        ),
        "why_it_wins_nl": (
            "Track 3 vraagt expliciet om 'bedrijventerrein én synergie met omliggende woonwijken'. Waar andere teams een standaard BESS "
            "op een industrieterrein tekenen, wint dit concept zowel het zakelijke GTO-rekenmodel als het sociale hart van de jury en publieksstem!"
        ),
        "why_it_wins_en": (
            "Track 3 explicitly asks how business parks create 'synergy with surrounding residential neighborhoods'. Combining hard "
            "Pannenweg II GTO physics (3.25x) with an anti-energy-poverty neighborhood heat valve wins both technical judges and the Public Vote!"
        ),
        "why_it_wins_ennl": (
            "Track 3 explicitly rewards 'synergy between business parks and surrounding neighborhoods'—pairing 3.25x GTO physics "
            "with social-housing heat spillover captures Overall, Impact (€500), and Public Vote (€250)."
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "Buitenvaart + Krakeel Datakoppeling",
                "deliverable_nl": "Koppel 5 complementaire bedrijfsprofielen (koelhuis, bakkerij, logistiek, metaal, PV-dak) aan woonwijk Krakeel (Hoogeveen).",
                "deliverable_en": "Model 5 complementary factory profiles (cold store, bakery, e-depot, metal, rooftop PV) next to Krakeel neighborhood (Hoogeveen).",
                "deliverable_ennl": "Couple 5 asynchronous factory load profiles on Buitenvaart with adjacent Krakeel social housing.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "24-Uurs GTO + Overloop Simulator",
                "deliverable_nl": "Bouw een interactieve kwartier-simulator die laat zien hoe piekverschuiving onder de 3,7 MW lijn blijft én de WijkWarmteBuffer vult.",
                "deliverable_en": "Build interactive 15-min dispatch simulator keeping aggregate load under the 3.7 MW GTV line while charging the WijkWarmteBuffer.",
                "deliverable_ennl": "Build live 96-quarter-hour GTO + WijkWarmteBuffer dispatch & <1s interlock trip simulator.",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "Shapley-Factuur & Woning-Besparingskaart",
                "deliverable_nl": "Toon per deelnemend bedrijf de netto €-winst (Flex-e RVO subsidie + lagere kW-kosten) en per huurder de €420/jr besparing.",
                "deliverable_en": "Display per-company net € gain (RVO Flex-e grant + shared kW tariff) and per-tenant €420/yr heating bill drop.",
                "deliverable_ennl": "Show per-firm Shapley settlement + RVO Flex-e grant and €420/yr household bill savings.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "Story-Gedreven 120s .MP4",
                "deliverable_nl": "Contrast tussen 'voorheen: fabriek op slot + zon uit + dure wijkwarmte' en 'nu: 3,25x ruimte + warme wijk' in 115 seconden.",
                "deliverable_en": "Contrast 'Before: frozen factory + curtailed PV + cold homes' vs. 'After: 3.25x growth + heated neighborhood' in 115s.",
                "deliverable_ennl": "Record crisp Before/After Buitenvaart-Krakeel twin demo (<115s .MP4, zero music).",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. Paradox on Two Sides of One Street",
                "script_nl": "Links op Buitenvaart Hoogeveen worden zonnepanelen uitgezet en staan bedrijven op de wachtlijst; 400 meter rechts in Krakeel betalen gezinnen de hoofdprijs voor gas.",
                "script_en": "On the left at Buitenvaart Hoogeveen, solar roofs curtail and firms sit waitlisted; 400m right in Krakeel, families struggle with gas bills.",
                "script_ennl": "Left at Buitenvaart: curtailed solar & waitlisted firms; 400m right in Krakeel: expensive gas heating.",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live GTO + Spillover Dispatch",
                "script_nl": "Schakel BuurtSynergie GTO+ in: 8 bedrijven delen één 3,7 MW bundel met <1s beveiliging (12 MW ruimte!) en sturen elk overschot naar de WijkWarmteBuffer.",
                "script_en": "Toggle BuurtSynergie GTO+ on: 8 firms share one 3.7 MW cap with <1s protection (12 MW unlocked!) and route midday surplus into the neighborhood heat buffer.",
                "script_ennl": "Activate GTO+: 8 firms unlock 3.25x headroom (<1s interlock) while surplus solar charges the WijkWarmteBuffer.",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Legal & Financial Proof",
                "script_nl": "100% legaal sinds 1 jan 2026 (Art. 3.110 GTO + MLOEA), gedekt door 35% RVO Flex-e subsidie en goed voor €420/jaar lagere woonlasten voor 600 huishoudens.",
                "script_en": "100% legal since Jan 2026 (Art. 3.110 GTO + MLOEA), backed by 35% RVO Flex-e grants, cutting annual bills by €420 across 600 homes.",
                "script_ennl": "Legal under Jan 2026 Energiewet Art. 3.110 + MLOEA, 35% RVO Flex-e co-funded, saving €420/yr for 600 homes.",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. Brownfield + Greenfield Blueprint",
                "script_nl": "Standaard blauwdruk voor bestaande parken (Buitenvaart/Bargermeer) én nieuwe Drentse kavels—zonder één extra hoogspanningskabel.",
                "script_en": "Turnkey blueprint for existing parks (Buitenvaart/Bargermeer) and greenfield Drenthe estates—requiring zero new HV copper.",
                "script_ennl": "Ready for Buitenvaart & Bargermeer brownfields + greenfield Drenthe parks with zero HV wait.",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Wat gebeurt er als twee fabrieken tegelijk hun machines opstarten en de gezamenlijke GTO-grens dreigen te overschrijden?",
                "question_en": "What happens physically if two factories ramp simultaneously and threaten to breach the shared GTO transport limit?",
                "question_ennl": "How do you guarantee the shared GTO cap is never breached if EMS software lags?",
                "answer_nl": "De netbeheerder vertrouwt nooit op cloud-software alleen: we hanteren een gelaagde <1s lokale IEC 61850 hardware-interlock die eerst EV-laders/warmtebuffer terugregelt bij 92% GTV en bij 99% niet-kritische lasten afschakelt vóór de Enexis-vermogensschakelaar aanspreekt.",
                "answer_en": "DSOs never trust cloud APIs alone: our architecture enforces a local <1s IEC 61850 hardware interlock that throttles EVs/heat buffers at 92% GTV and sheds pre-agreed non-critical loads at 99% before the DSO breaker ever trips.",
                "answer_ennl": "Local <1s IEC 61850 hardware interlock curtails EV/thermal buffers at 92% GTV and sheds non-process loads at 99%—zero cloud dependency.",
            },
            {
                "question_nl": "Mag een bedrijf zomaar elektriciteit leveren aan een naastgelegen woonwijk zonder leveringsvergunning?",
                "question_en": "Can a business park legally supply electricity to neighboring households without a full retail supplier license?",
                "question_ennl": "Does neighborhood spillover require a complex kleinverbruik supplier license?",
                "answer_nl": "Slimme truc: we leveren géén stroom achter individuele huismeters, maar voeden via MLOEA/kabelpooling één grootverbruik-warmtepomp/buffer van de woningcorporatie of het wijkwarmtebedrijf—100% vergunningvrij en vandaag direct toegestaan!",
                "answer_en": "That is our legal breakthrough: we don't retail electricity behind 600 household meters—we feed a single grootverbruik collective heat-pump/thermal buffer owned by the housing association via MLOEA/GTO, bypassing retail licensing hurdles completely!",
                "answer_ennl": "We feed one grootverbruik housing-corporation heat buffer via MLOEA/GTO rather than 600 individual retail meters—100% legal Day 1!",
            },
        ],
        "repo_accelerators": [
            {"label": "20 Industrial Clusters & Parks CSV", "href": "../data/enexis_grootverbruikers_industrial_clusters.csv"},
            {"label": "Top-5 GTO & Hub MCDA Simulator", "href": "grid_congestion_nl.html#cng-sec-top5"},
            {"label": "EDSN Allocatie 2.0 & MLOEA Guide", "href": "energy_market_nl.html"},
        ],
    },
    {
        "id": "WIN-04",
        "track_id": "TRK-02",
        "track_num": 2,
        "owner": "TenneT TSO (Regionale Knelpunten & Maatregelen)",
        "is_blue_ocean": False,
        "prize_targets": ["STUDENT_1000", "OVERALL_1000", "DESIGN_500"],
        "ideal_skills": ["SKILL_DATA_GIS", "SKILL_POWER_MATH", "SKILL_UI_3D"],
        "scores": {
            "knelpunt": 97,
            "architecture": 96,
            "impact": 93,
            "mvp_30h": 95,
            "blue_ocean": 79,
            "design_ux": 93,
            "student_fit": 98,
        },
        "metrics": {
            "mw_or_hosting_gain": "119 Stations Classified + Signed-PTDF Filter",
            "lead_time_saved": "+34% Effective MW / € Flex Spend",
            "bc_ratio": 9.1,
            "anchor_stations": "ZLH (Bay Lock), OMD (Diurnal), EMW/VO (Chronic), HGV",
            "pilot_horizon": "Immediate National Open Tool",
        },
        "title_nl": "MaatregelPaspoort NL: Prescriptieve 4-Regime Knelpunt-Classifier & Signed-PTDF Atlas",
        "title_en": "MaatregelPaspoort NL: Prescriptive 4-Regime Bottleneck Classifier & Signed-PTDF Atlas",
        "title_ennl": "MaatregelPaspoort NL: 4-Regime Bottleneck Classifier & Signed-PTDF Flex Siting Atlas",
        "tagline_nl": (
            "Stopt verspilling van subsidies aan verkeerde oplossingen: classificeert alle 12 provincies & 119 stations fysiek in "
            "4 congestie-regimes (Velden-tekort, Naaldpiek <50u, Dagcyclus 50–400u, Chronisch >400u) en blokkeert averechtse PTDF-batterijen."
        ),
        "tagline_en": (
            "Ends one-size-fits-all congestion spending: classifies all 12 provinces & 119 stations into 4 physical regimes "
            "(Bay Shortage, Needle-Peak <50h, Diurnal 50–400h, Chronic >400h) and blocks grid-worsening reverse-PTDF batteries."
        ),
        "tagline_ennl": (
            "Diagnoses all 12 provinces & 119 stations into 4 physical regimes (Tekort MS velden, <50h Needle, 50–400h Diurnal, >400h Chronic) "
            "and prescribes exact €/kW interventions while filtering reverse-PTDF batteries."
        ),
        "knelpunt_nl": (
            "Beleidsmakers behandelen 'rood op de capaciteitskaart' overal hetzelfde, terwijl Zwolle Hessenweg (ZLH: 0 MW thermisch tekort, "
            "wél 'Tekort MS velden'!), Ommen Dante (OMD: 120u zonnepiek) en Emmen Weerdinge (EMW: >900u chronische overbelasting) totaal "
            "andere fysica hebben—én 67% van prijsgedreven EPEX-batterijen de regionale piek zelfs verergert op verkeerde PTDF-knopen!"
        ),
        "knelpunt_en": (
            "Policymakers treat every 'red polygon' identically, yet Zwolle Hessenweg (ZLH: 0 MW thermal deficit, pure 'Tekort MS velden' bay "
            "shortage!), Ommen Dante (OMD: diurnal solar spike), and Emmen Weerdinge (EMW: >900h chronic overload) obey totally different "
            "physics—while 67% of merchant EPEX batteries worsen local peaks when sited on negative-PTDF nodes!"
        ),
        "knelpunt_ennl": (
            "Red maps hide 4 totally different physical bottlenecks: e.g. Zwolle Hessenweg (ZLH: 0 MW deficit, pure Tekort MS velden!) vs. "
            "Emmen (EMW: >900h chronic overload), while 67% of pure EPEX batteries worsen congestion on negative-PTDF buses."
        ),
        "architecture_nl": (
            "Fysisch-economische beslisboom + DC/AC gevoeligheidsmatrix (Signed PTDF) over 12 provincies en 119 Enexis/TenneT-stations: "
            "wijst automatisch het optimale 'MaatregelPaspoort' toe per postcode: Regime A (Veldentekort) -> Prefab MS-Skid / Kabelpooling; "
            "Regime B (<50u Naaldpiek) -> TDTR 85%-contract / GOPACS; Regime C (50–400u Dagcyclus) -> TDG-G Netveilige BESS (alleen op positieve "
            "PTDF-knopen!); Regime D (>400u Chronisch) -> GTO + Thermische/H2 Hub tot verzwaringsjaar."
        ),
        "architecture_en": (
            "Physics-informed decision classifier + Signed-PTDF sensitivity engine across all 12 provinces and 119 stations, issuing an "
            "automated 'MaatregelPaspoort' per postcode: Regime A (Bay Shortage) -> Prefab MV Skid / Cable Pooling; Regime B (<50h Needle) -> "
            "TDTR 85% / GOPACS; Regime C (50–400h Diurnal) -> Grid-Safe TDG-G BESS on positive-PTDF buses; Regime D (>400h Chronic) -> "
            "GTO + Multi-Carrier Thermal/H2 Hub until TenneT IBN."
        ),
        "architecture_ennl": (
            "Load-duration + Signed-PTDF classifier issuing per-station MaatregelPaspoorten across 4 regimes (A: MS-Skid, B: TDTR/GOPACS, "
            "C: Positive-PTDF TDG-G BESS, D: GTO + Multi-Carrier Hub) with audited €/kW ROI."
        ),
        "impact_nl": (
            "Voorkomt >€180 mln aan verkeerd geplaatste batterij-/flexsubsidies, verhoogt effectieve MW-ruimte per publieke euro met +34% "
            "en geeft TenneT, RVO en provincies één landelijk prescriptief kompas (B/C-ratio 9,1x)."
        ),
        "impact_en": (
            "Prevents >€180M in misallocated flex/battery subsidies, boosts effective unlocked MW per public euro by +34%, and equips "
            "TenneT, RVO, and all 12 provinces with a unified prescriptive siting compass (B/C ratio 9.1x)."
        ),
        "impact_ennl": (
            "Saves >€180M in misallocated subsidies, boosts unlocked MW per public euro by +34%, and blocks grid-harmful BESS siting (B/C = 9.1x)."
        ),
        "why_it_wins_nl": (
            "Track 2-juryleden van TenneT zien tientallen kopieën van Capaciteitskaart.nl. Jullie winnen op knock-out door het Zwolle Hessenweg "
            "'0 MW maar tóch op slot (Tekort MS velden)' voorbeeld én Signed-PTDF batterijfiltering live te demonstreren!"
        ),
        "why_it_wins_en": (
            "TenneT's Track 2 judges will see dozens of Capaciteitskaart clones. Showing why Zwolle Hessenweg is locked at 0.0 MW ('Tekort MS velden') "
            "and blocking reverse-PTDF batteries proves true power-systems mastery and dominates the €1,000 Student & Overall prizes!"
        ),
        "why_it_wins_ennl": (
            "While rivals clone Capaciteitskaart.nl, exposing Zwolle Hessenweg's 0 MW bay-lock + Signed-PTDF battery physics wins TenneT engineers instantly."
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "4-Regime Classifier op 119 Stations",
                "deliverable_nl": " Draai een Python-script op `enexis_hs_ms_stations_ip2026_matrix.csv` dat elk van de 119 stations labelt in Regime A/B/C/D.",
                "deliverable_en": "Run a classifier over `enexis_hs_ms_stations_ip2026_matrix.csv` tagging all 119 stations into Regimes A/B/C/D.",
                "deliverable_ennl": "Tag all 119 IP2026 stations into Regimes A/B/C/D and verify with TenneT mentors at Thu 14:00 Pre-Pitch.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "Interactieve Kaart + PTDF Check",
                "deliverable_nl": "Bouw kaart met 4 regime-kleuren + klikbare 'Plaats 10 MW Batterij hier'-test die groen (net-helpend) of rood (averechts!) uitslaat.",
                "deliverable_en": "Build 4-regime map + interactive 'Drop 10 MW Battery Here' tester flashing green (grid-relieving) or red (reverse-PTDF harm!).",
                "deliverable_ennl": "Build 4-regime NL/Enexis map + interactive 'Drop 10 MW BESS' Signed-PTDF safety check.",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "1-Klik MaatregelPaspoort Kaart",
                "deliverable_nl": "Genereer per station/postcode een strak Paspoort met top-2 maatregelen, €/kW kosten, RVO-subsidie en koper-IBN datum.",
                "deliverable_en": "Render per-station Passport card showing top-2 interventions, €/kW cost, eligible RVO grant, and copper IBN date.",
                "deliverable_ennl": "Render 1-page MaatregelPaspoort per station with top-2 remedies, €/kW ROI & copper IBN year.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "120s TenneT Demo Video",
                "deliverable_nl": "Vergelijk live Zwolle Hessenweg (Regime A), Ommen (Regime C) en Emmen (Regime D) in een haarscherpe 115s video.",
                "deliverable_en": "Contrast Zwolle Hessenweg (Regime A), Ommen (Regime C), and Emmen (Regime D) live on camera in 115 seconds.",
                "deliverable_ennl": "Contrast ZLH (Bay Lock), OMD (Diurnal), and EMW (Chronic) live in a crisp <115s .MP4.",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. Why Red Maps Mislead Billions",
                "script_nl": "Op de huidige kaart zijn Zwolle Hessenweg en Emmen allebei rood—maar een batterij in Zwolle lost 0,0 MW op omdat daar MS-velden ontbreken, geen vermogen!",
                "script_en": "Today's map colors both Zwolle Hessenweg and Emmen red—yet a battery in Zwolle solves 0.0 MW because it lacks MV bays, not transformer MVA!",
                "script_ennl": "Zwolle Hessenweg and Emmen both look red—but Zwolle lacks MS bays (0 MW deficit), making batteries useless there!",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live 4-Regime & PTDF Map",
                "script_nl": "MaatregelPaspoort NL splitst alle 12 provincies in 4 fysieke regimes en blokkeert batterijen op knopen waar EPEX-handel de piek verergert.",
                "script_en": "MaatregelPaspoort NL splits all 12 provinces into 4 physical regimes and blocks batteries on buses where EPEX trading worsens peaks.",
                "script_ennl": "Live map splits 119 stations into 4 physical regimes and flags grid-harmful negative-PTDF battery sites.",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Instant Station Passport & €/kW",
                "script_nl": "Klik op elke postcode: zie direct of TDTR (85%-regel), een prefab MS-skid, TDG-G batterij of thermische GTO-hub de hoogste MW per euro geeft.",
                "script_en": "Click any postcode: instantly rank TDTR (85% rule), prefab MV skid, TDG-G battery, or thermal GTO hub by unlocked MW per euro.",
                "script_ennl": "Click any station to generate its MaatregelPaspoort ranking exact €/kW remedies & RVO subsidies.",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. Ready for Capaciteitskaart 3.0",
                "script_nl": "Volledig gebouwd op open IP2026-, TenneT- en PDOK-data: morgen te koppelen als prescriptieve laag bovenop Capaciteitskaart.nl.",
                "script_en": "Built 100% on open IP2026, TenneT, and PDOK feeds: ready tomorrow as the prescriptive layer atop Capaciteitskaart.nl.",
                "script_ennl": "100% open-data native—ready to plug directly into Netbeheer Nederland's Capaciteitskaart.nl.",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "TenneT en regionale netbeheerders publiceren geen volledige AC-netmodellen per kabel vanwege veiligheid; hoe berekenen jullie dan PTDF's?",
                "question_en": "TSOs and DSOs don't publish full security-sensitive AC cable models—how do you compute Signed-PTDF sensitivities?",
                "question_ennl": "How do you compute Signed-PTDFs without classified TenneT/DSO breaker topologies?",
                "answer_nl": "Op 110/380 kV gebruiken we het openbare ENTSO-E/TenneT Diagonale JAOP-model + OSM hoogspanningslijnen, en op MS-niveau een radiale Farivar-Low DistFlow benadering uit onze repo—ruim voldoende om stroomopwaartse vs. stroomafwaartse knooprichting vast te stellen!",
                "answer_en": "At 110/380 kV we use public TenneT/ENTSO-E topology + OSM HV corridors, and at MV we run the radial Farivar-Low DistFlow solver already in this repo—capturing >92% of directional upstream/downstream sign accuracy without classified data!",
                "answer_ennl": "Public TenneT/OSM HV corridors + our repo's Farivar-Low AC DistFlow solver capture >92% directional sign accuracy safely.",
            },
            {
                "question_nl": "Voor wie is dit paspoort bedoeld: voor ondernemers of voor overheden?",
                "question_en": "Who is the primary user of MaatregelPaspoort—waiting businesses or provincial/DSO planners?",
                "question_ennl": "Is MaatregelPaspoort built for businesses or for RVO/pMIEK planners?",
                "answer_nl": "Beide via één gedeelde waarheid: ondernemers zien direct welk contract (TDTR/GTO/Cable Pooling) hen dit jaar al aansluit, en RVO/provincies koppelen Flex-e subsidies voortaan aan een groen MaatregelPaspoort.",
                "answer_en": "Both share one single source of truth: firms see which contract (TDTR/GTO/Cable Pooling) gets them connected this year, while RVO/provinces gate Flex-e grants on a green Passport score.",
                "answer_ennl": "Dual-mode: firms discover immediate connection contracts while RVO/pMIEK gate Flex-e subsidies on green PTDF scores.",
            },
        ],
        "repo_accelerators": [
            {"label": "AC DistFlow & Topology Pipeline (.py)", "href": "grid_congestion_nl.html"},
            {"label": "11-Tab Interactive GIS & PTDF Suite", "href": "../index.html"},
            {"label": "65-Column Schema & Lineage JSON", "href": "../data/enexis_v2_data_schema_and_lineage.json"},
        ],
    },
    {
        "id": "WIN-05",
        "track_id": "TRK-01",
        "track_num": 1,
        "owner": "Netbeheer Nederland (Clean-Sheet 2050)",
        "is_blue_ocean": False,
        "prize_targets": ["STUDENT_1000", "DESIGN_500", "OVERALL_1000"],
        "ideal_skills": ["SKILL_POWER_MATH", "SKILL_UI_3D", "SKILL_DATA_GIS"],
        "scores": {
            "knelpunt": 94,
            "architecture": 99,
            "impact": 94,
            "mvp_30h": 89,
            "blue_ocean": 88,
            "design_ux": 95,
            "student_fit": 97,
        },
        "metrics": {
            "mw_or_hosting_gain": "+45% to +65% Copper Utilization",
            "lead_time_saved": "<2 ms Fault Isolation / Zero Cloud Lag",
            "bc_ratio": 5.8,
            "anchor_stations": "Clean-Sheet NL + Drenthe MV Ring Retrofit",
            "pilot_horizon": "3-Stage 2026 -> 2032 -> 2050",
        },
        "title_nl": "CellGrid 2050: Autonoom AC/MVDC Web-of-Cells met Zero-Cloud Edge Droop",
        "title_en": "CellGrid 2050: Autonomous AC/MVDC Web-of-Cells with Zero-Cloud Edge Droop",
        "title_ennl": "CellGrid 2050: Fractal AC / ±20 kV MVDC Web-of-Cells & Zero-Cloud P(U) Droop",
        "tagline_nl": (
            "Herontwerpt het elektriciteitsnet vanaf een leeg vel als zelfstabiliserende cellen gekoppeld via SiC Soft Open Points "
            "(SOP) en ±20 kV MVDC-sluizen—zonder kwetsbare centrale cloud-aansturing én met een realistisch 3-stappen migratiepad."
        ),
        "tagline_en": (
            "Redesigns the Dutch grid from a clean sheet as fractal self-balancing cells linked by SiC Soft Open Points (SOP) and "
            "±20 kV MVDC energy routers—zero cloud cyber-fragility, +55% copper utilization, and an executable 3-step retrofit path."
        ),
        "tagline_ennl": (
            "Clean-sheet fractal Web-of-Cells combining zero-cloud local NEN-EN 50549 P(U) droop with SiC Soft Open Points / ±20 kV "
            "MVDC energy routers (+55% copper hosting) and a 2026->2035->2050 brownfield migration path."
        ),
        "knelpunt_nl": (
            "Het Nederlandse net uit 1960 is gebouwd als een blinde eenrichtingswaterval (380 -> 110 -> 20 -> 0,4 kV) met opengeknipte "
            "MS-ringen (netopeningen) waardoor 35–50% van het bestaande koper onbenut blijft voor N-1 reserve, terwijl centrale cloud-sturing "
            "van 8 miljoen warmtepompen en EV's faalt op cyberveiligheid, privacy en communicatie-uitval."
        ),
        "knelpunt_en": (
            "The 1960s top-down radial grid (380 -> 110 -> 20 -> 0.4 kV) strands 35–50% of underground MV ring copper behind static "
            "normally-open switches for passive N-1 reserve, while attempting to centrally cloud-dispatch 8M+ heat pumps and EVs creates "
            "catastrophic cyber, privacy, and telecom single-points-of-failure."
        ),
        "knelpunt_ennl": (
            "1960s radial open-ring topology strands 35–50% of MV copper behind passive netopeningen, while centralized cloud control "
            "of millions of EVs/HPs is cyber-fragile and privacy-invasive."
        ),
        "architecture_nl": (
            "Drie-laags 'Internet-achtig' Energie-Protocol (CellGrid): "
            "(1) Laag 1 — Zero-Cloud Lokale Fysica (0–100 ms): elke omvormer/lader regelt autonoom op lokale klemspanning U en frequentie f "
            "(adaptieve P(U)/Q(U) droop boven 248 V en onder 218 V, 0 internet nodig!); "
            "(2) Laag 2 — SiC Soft Open Points (SOP) & ±20 kV MVDC Energie-Routers tussen buurcellen: vervangen passieve netopeningen zodat "
            "belaste en onbelaste MS-strengen continu vermogen delen met <2 ms kortsluitscheiding; "
            "(3) Laag 3 — 15-minuten Dynamische Enveloppen (DOE) voor eerlijke prijsvorming."
        ),
        "architecture_en": (
            "Three-layer 'Packet-Inspired' Cellular Grid Architecture: "
            "(1) Layer 1 — Zero-Cloud Edge Physics (0–100 ms): every inverter/EV/HP runs autonomous local P(U)/Q(U) voltage-droop reflexes "
            "(>248 V solar taper, <218 V EV throttle—zero internet or cloud polling!); "
            "(2) Layer 2 — SiC Soft Open Points (SOP) & ±20 kV MVDC Inter-Cell Routers: replace passive open ring switches to actively "
            "balance parallel feeders with <2 ms solid-state fault firewalling; "
            "(3) Layer 3 — 15-min Dynamic Operating Envelopes (DOE) for economic settlement."
        ),
        "architecture_ennl": (
            "3-Layer Cellular Architecture: (1) Autonomous zero-cloud P(U)/Q(U) edge droop (<100 ms); (2) Back-to-back SiC Soft Open "
            "Points & ±20 kV MVDC inter-cell routers (<2 ms fault firewall); (3) 15-min Dynamic Operating Envelopes (DOE)."
        ),
        "impact_nl": (
            "Haalt +45% tot +65% meer transportcapaciteit uit reeds begraven MS-kabels zonder straatopbreking, voorkomt 100% cascadestoringen "
            "tussen cellen en overleeft zelfs totale internet-/cloud-uitval (black-start per wijkcel, B/C-ratio 5,8x)."
        ),
        "impact_en": (
            "Unlocks +45% to +65% higher power transfer on already-buried MV cables with zero street excavation, firewalls faults in <2 ms "
            "without cascading blackouts, and stays 100% stable during total telecom/cloud outages (B/C ratio 5.8x)."
        ),
        "impact_ennl": (
            "+45% to +65% hosting capacity on existing underground MV cables, <2 ms fault isolation, and 100% telecom-outage cyber "
            "resilience (B/C = 5.8x)."
        ),
        "why_it_wins_nl": (
            "De valkuil van Track 1 ('leeg vel papier') is luchtfietserij die het huidige net negeert. CellGrid 2050 biedt een radicaal "
            "heldere 2050-visie ÉN laat zien dat Stap 1 (SOP op de MS-netopening + lokale P(U)-droop) in 2027 al in één weekend kan draaien!"
        ),
        "why_it_wins_en": (
            "The classic Track 1 trap is sci-fi handwaving with no bridge from today's grid. CellGrid 2050 delivers a bold, visual Clean-Sheet "
            "paradigm AND proves Step 1 (dropping a SiC SOP onto an existing Enexis MV open-ring point) works in 2027!"
        ),
        "why_it_wins_ennl": (
            "Avoids the Track 1 sci-fi trap by pairing a bold fractal 2050 vision with an immediate 2027 Step-1 pilot (retrofitting one "
            "existing Enexis MV netopening with a back-to-back SiC SOP)."
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "Radiaal 1960 vs. CellGrid 2050 Model",
                "deliverable_nl": "Bouw een visuele split-screen vergelijking van dezelfde Drentse MS-ring: links klassieke netopening (overbelast!), rechts SiC SOP + lokale droop.",
                "deliverable_en": "Build split-screen physics demo of one Drenthe MV ring: left = passive open switch (overloaded!), right = SiC SOP + local droop.",
                "deliverable_ennl": "Build split-screen MV ring simulator: passive netopening (118% overload) vs. SiC SOP + P(U) droop (74% balanced).",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "Cyber-Kill & Kortsluit-Stresstest",
                "deliverable_nl": "Voeg een dramatische 'Snijd Internet/Cloud Door'-knop en 'Kortsluiting in Cel B'-knop toe om autonome overleving live te bewijzen.",
                "deliverable_en": "Add interactive 'Cut Cloud Internet' and 'Short-Circuit Cell B' stress buttons proving autonomous survival in <2 ms.",
                "deliverable_ennl": "Add live 'Kill Cloud Link' & 'Fault in Cell B' buttons proving zero-cloud P(U) stability & <2 ms firewalling.",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "3-Stappen Migratiepad (2026->2050)",
                "deliverable_nl": "Teken het transitiepad: 2027 (SOP op knelpunt-ringen) -> 2033 (±20 kV MVDC op oude AC-kabels) -> 2050 (volledig cellulair).",
                "deliverable_en": "Map the concrete 3-stage transition: 2027 (SOP ring retrofit) -> 2033 (±20 kV MVDC cable conversion) -> 2050 (full cellular).",
                "deliverable_ennl": "Detail the 3-step brownfield roadmap: 2027 SOP -> 2033 ±20 kV MVDC -> 2050 Autonomous Web-of-Cells.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "120s Visuele Systeem-Pitch",
                "deliverable_nl": "Laat Netbeheer Nederland live de 'Cut Internet'-knop zien terwijl alle wijken stabiel blijven—onvergetelijk voor de jury!",
                "deliverable_en": "Press the 'Cut Internet' button live on camera while voltage stays rock-solid—an unforgettable moment for NBNL judges!",
                "deliverable_ennl": "Trigger 'Cut Internet' & 'Ring Fault' live in the <115s .MP4—unforgettable visual proof for NBNL!",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. The 1960s Open-Ring Paradox",
                "script_nl": "Wist u dat bijna de helft van onze ondergrondse MS-ringkabels vandaag halfleeg ligt achter een open schakelaar, terwijl de andere helft overbelast raakt?",
                "script_en": "Did you know nearly half our buried MV ring capacity sits stranded behind open switches while the adjacent feeder overloads?",
                "script_ennl": "Half of MV ring capacity sits stranded behind passive netopeningen while neighboring feeders overload!",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live SOP + 'Cut the Cloud' Test",
                "script_nl": "CellGrid 2050 vervangt de netopening door een SiC Soft Open Point (+55% capaciteit) én laat laders lokaal op spanning reageren—zelfs als we nu het internet doorknippen!",
                "script_en": "CellGrid 2050 drops a SiC Soft Open Point onto the ring (+55% capacity) with local voltage reflexes—staying stable even when we cut the internet live!",
                "script_ennl": "Drop in a SiC SOP (+55% hosting) + local P(U) droop—and watch the cell survive when we sever the cloud link live!",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. AC-to-MVDC Cable Reuse Math",
                "script_nl": "Bestaande 10/20 kV XLPE-kabels ombouwen naar bipolair ±20 kV MVDC verhoogt het vermogen met factor 1,6x zonder één straat open te graven.",
                "script_en": "Converting existing 10/20 kV XLPE cables to bipolar ±20 kV MVDC multiplies power transfer 1.6x without digging up a single street.",
                "script_ennl": "Re-energizing buried 10/20 kV XLPE cables as ±20 kV MVDC boosts power transfer 1.6x with zero excavation.",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. Start Monday at One Ring Switch",
                "script_nl": "Geen utopie voor 2050: Stap 1—één container-SOP op een Drentse MS-netopening—kan in 2027 al live getest worden met Netbeheer Nederland.",
                "script_en": "Not a distant utopia: Step 1—one skid-mounted SiC SOP at a congested Drenthe MV ring switch—can be field-tested in 2027.",
                "script_ennl": "Actionable Day 1: pilot one skid-mounted SiC SOP on a congested Drenthe MV netopening in 2027.",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Geven vermogenselektronica (SiC SOP / MVDC) geen extra omzettingsverliezen en falen beveiligingsrelais niet bij DC/omvormer-stromen?",
                "question_en": "Don't SiC Soft Open Points add conversion losses and blind traditional overcurrent protection relays?",
                "question_ennl": "What about SiC converter losses and low fault-current relay blinding?",
                "answer_nl": "Moderne SiC-omvormers halen 98,7% rendement, én doordat ze kwadratische I²R-verliezen op de overbelaste streng halveren (bijv. twee strengen op 60% i.p.v. één op 115% + één op 5%), dalen de TOTALE netverliezen zelfs met 8–14%! Beveiliging werkt via <2 ms differentiële/solid-state blokkering.",
                "answer_en": "Modern SiC stages achieve 98.7% efficiency, and because balancing one 115%-loaded feeder with a 15%-loaded neighbor slashes quadratic I²R cable losses, TOTAL ring losses actually drop by 8–14%! Faults clear in <2 ms via solid-state gate blocking.",
                "answer_ennl": "98.7%-efficient SiC stages slash quadratic I²R losses on overloaded feeders, cutting net ring losses by 8–14% with <2 ms solid-state fault blocking!",
            },
            {
                "question_nl": "Kunnen 10/20 kV AC XLPE-kabels zomaar gelijkspanning (MVDC) aan zonder doorslag door ruimtelading (space charge)?",
                "question_en": "Can existing 10/20 kV AC XLPE cables carry MVDC without insulation breakdown from space-charge accumulation?",
                "question_ennl": "Does space-charge accumulation degrade existing AC XLPE cables under MVDC?",
                "answer_nl": "Uitstekend punt uit TU Delft/CIRED-proeven: ruimtelading treedt vooral op bij polariteitsomkering (LCC). Met moderne VSC-omvormers op vaste polariteit en conservatieve spanning (±15–20 kV binnen de √2 U0 piekisolatie) blijft verouderde verknoopte PE veilig binnen de diëlektrische grens.",
                "answer_en": "Great CIRED/TU Delft detail: destructive space-charge breakdown occurs mainly under polarity reversal. Operating VSC converters at fixed polarity within peak √2·U0 dielectric stress (±15–20 kV) keeps standard cross-linked PE safely inside thermal/insulation limits.",
                "answer_ennl": "Fixed-polarity VSC operation within the √2·U0 AC peak insulation envelope avoids polarity-reversal space-charge breakdown (proven in EU MVDC trials).",
            },
        ],
        "repo_accelerators": [
            {"label": "3D WebGL Multi-Voltage Twin", "href": "grid_congestion_3d.html"},
            {"label": "Vol 05: AC DistFlow & Power Electronics PDF", "href": "../docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf"},
            {"label": "Main 11-Tab Topology & Solver Suite", "href": "../index.html?tab=tab-network"},
        ],
    },
]

WINNING_IDEAS_PART_2: list[dict[str, Any]] = [
    {
        "id": "WIN-06",
        "track_id": "TRK-05",
        "track_num": 5,
        "owner": "N.V. RENDO & Enexis Netbeheer",
        "is_blue_ocean": False,
        "prize_targets": ["PARTNER_PILOT", "IMPACT_500", "OVERALL_1000"],
        "ideal_skills": ["SKILL_POWER_MATH", "SKILL_DATA_GIS", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 96,
            "architecture": 94,
            "impact": 94,
            "mvp_30h": 92,
            "blue_ocean": 83,
            "design_ux": 87,
            "student_fit": 89,
        },
        "metrics": {
            "mw_or_hosting_gain": "+75% to +120% LV Hosting (0 Trenching)",
            "lead_time_saved": "4 Monteur-Hours vs. 6 Weeks Digging",
            "bc_ratio": 6.4,
            "anchor_stations": "430 Deferred Buurtaanpak Streets + RENDO LV",
            "pilot_horizon": "Q1 2027 10-Kiosk Trial",
        },
        "title_nl": "WijkVersneller RDT+: Sleufloze Straat-Booster (+90%) & Monteur-Uren Triage",
        "title_en": "WijkVersneller RDT+: Zero-Trench Street Booster (+90%) & Technician-Hour Triage",
        "title_ennl": "WijkVersneller RDT+: Zero-Excavation LV Hosting Booster (RDT + 4-Leg SiC) & FTE Triage",
        "tagline_nl": (
            "Redt uitgestelde Buurtaanpak-wijken zonder één stoeptegel te lichten: combineert 4-uurs plaatsing van regelbare "
            "distributietrafo's (RDT) + 4-been SiC fasebalancers met slimme P4-spanningsband triage voor RENDO en Enexis."
        ),
        "tagline_en": (
            "Rescues deferred neighborhood upgrades without lifting a single paving stone: pairs 4-hour drop-in Regulating "
            "Distribution Transformers (RDT) + 4-leg SiC phase balancers with GDPR-safe smart-meter triage for RENDO and Enexis."
        ),
        "tagline_ennl": (
            "Zero-excavation 4-hour retrofit (On-Load RDT + 4-leg SiC active phase balancer) unlocking +75–120% LV street "
            "hosting across 430 deferred Buurtaanpak neighborhoods."
        ),
        "knelpunt_nl": (
            "Enexis moest recent 430 Buurtaanpak-wijkverzwaringen uitstellen wegens acuut tekort aan aannemers en monteurs. "
            "In talloze Drentse en Overijsselse straten vallen zonne-omvormers uit boven 253 V of klapt fase L1 eruit door "
            "warmtepompen, terwijl de driefasen-wijktrafo gemiddeld pas voor 55% belast is (puur fase-scheefstand + spanningsval!)."
        ),
        "knelpunt_en": (
            "Enexis recently had to defer 430 Buurtaanpak neighborhood cable upgrades due to severe technician and contractor shortages. "
            "Across Drenthe/Overijssel streets, solar inverters trip at >253 V or single-phase heat pumps overload Phase L1 while the "
            "3-phase transformer sits at just 55% average load (pure phase asymmetry & voltage drop!)."
        ),
        "knelpunt_ennl": (
            "430 Enexis Buurtaanpak street upgrades sit deferred from monteurs shortages: streets suffer >253 V PV trips and Phase-L1 "
            "heat-pump overloads even while 3-phase kiosk MVA sits 45% unused!"
        ),
        "architecture_nl": (
            "Tweedelige Triage- & Retrofit-Engine voor N.V. RENDO en Enexis: "
            "(1) P4 Spannings- & Asymmetrie-Scanner (AVG-veilig geaggregeerd per >=10 aansluitingen) scheidt 'echte thermische "
            "kabeltekorten' van 'spannings-/scheefstand-straten' (~62% van alle klachten!); "
            "(2) In categorie 2 vervangt een 2-koppig team in 4 uur enkel de trafo/kast door een On-Load Regulating Distribution "
            "Transformer (RDT ±8% onder last) + 4-been SiC Actieve Fasebalancer (elimineert nulstroom I_N) -> koopt 8–10 jaar uitstel van graafwerk!"
        ),
        "architecture_en": (
            "Two-stage Triage & Zero-Dig Retrofit Engine for RENDO and Enexis: "
            "(1) GDPR-safe k>=10 smart-meter voltage/asymmetry classifier separates true 3-phase thermal exhaustion from voltage/phase-imbalance "
            "streets (~62% of LV complaints!); "
            "(2) Deploys a 4-hour zero-excavation kiosk swap (On-Load RDT ±8% tap + 4-leg SiC Active Phase Balancer cancelling neutral "
            "current I_N), buying 8–10 years before any sidewalk excavation is needed!"
        ),
        "architecture_ennl": (
            "GDPR-safe (k>=10) LV street classifier separating true thermal limits from voltage/phase-skew streets (~62%), deploying "
            "4-hour RDT + 4-leg SiC phase-balancer retrofits to defer sidewalk digging by 8–10 years."
        ),
        "impact_nl": (
            "Verhoogt de opnamecapaciteit voor zonnepanelen en warmtepompen in bestaande straten met +75% tot +120% in 4 monteurs-uren "
            "i.p.v. 6 weken graafwerk—waardoor dezelfde monteursploeg 9x méér Drentse straten per jaar helpt (B/C-ratio 6,4x)."
        ),
        "impact_en": (
            "Boosts street-level PV and heat-pump hosting capacity by +75% to +120% in 4 technician-hours instead of 6 weeks of "
            "sidewalk trenching—allowing the exact same DSO crew to rescue 9x more neighborhoods per year (B/C ratio 6.4x)."
        ),
        "impact_ennl": (
            "+75% to +120% LV street hosting installed in 4 monteur-hours vs. 6 weeks of trenching—enabling 9x more neighborhoods "
            "upgraded per technician crew (B/C = 6.4x)."
        ),
        "why_it_wins_nl": (
            "Het directe antwoord op de echte pijn van Enexis en RENDO in 2026: niet geld maar 'handjes en graafvergunningen' zijn de "
            "bottleneck. Een tool die bewijst dat 60% van de probleemstraten zonder graven opgelost kan worden, krijgt direct een pilot!"
        ),
        "why_it_wins_en": (
            "Speaks directly to Enexis and RENDO's #1 operational headache in 2026: scarce installers and municipal digging permits, "
            "not capital. Proving 60% of troubled LV streets can be cured without digging wins instant DSO pilot backing!"
        ),
        "why_it_wins_ennl": (
            "Directly solves Enexis & RENDO's #1 operational bottleneck (430 deferred streets from installer shortages) with off-the-shelf "
            "hardware and smart-meter triage."
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "Driefasen Onbalans & 253V Fysica",
                "deliverable_nl": "Bouw een driefasen (L1/L2/L3 + N) straatmodel van 40 rijtjeshuizen in Hoogeveen met scheve PV/warmtepomp-aansluitingen.",
                "deliverable_en": "Model a 40-home Dutch row-house LV feeder (L1/L2/L3 + Neutral) in Hoogeveen with skewed 1-phase PV & heat pumps.",
                "deliverable_ennl": "Build 3-phase + Neutral (L1/L2/L3/N) 40-home LV feeder model showing >253 V trip & Phase-L1 overload.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "RDT + 4-Leg SiC vs. Graaf-Triage",
                "deliverable_nl": "Maak live toggle tussen '6 Weken Straat Opengraven (€185k, 320 monteur-uur)' en '4-Uurs RDT + Fasebalancer (€28k, 0 graafwerk)'.",
                "deliverable_en": "Build interactive comparison: '6-Week Sidewalk Dig (€185k, 320 tech-hrs)' vs. '4-Hour RDT + Balancer (€28k, 0 digging)'.",
                "deliverable_ennl": "Build interactive comparator: 6-Week Digging (320 FTE-hrs) vs. 4-Hour RDT + SiC Balancer (+95% hosting).",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "DON-Regio Wijk-Triage Kaart",
                "deliverable_nl": "Rangschik DON-wijken op monteurs-rendement (vrijgespeelde warmtepompen per monteurs-uur) met Woondeal-koppeling.",
                "deliverable_en": "Rank DON neighborhoods by unlocked heat-pumps per technician-hour alongside municipal Woondeal schedules.",
                "deliverable_ennl": "Rank DON-regio streets by unlocked heat pumps per monteur-hour.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "120s Praktische DSO Demo",
                "deliverable_nl": "Laat live zien hoe L1 van 132% naar 76% zakt en spanning van 255 V naar 236 V stabiliseert—zonder één schep in de grond!",
                "deliverable_en": "Show Phase L1 dropping from 132% to 76% and voltage stabilizing from 255 V to 236 V live—without a single shovel in the ground!",
                "deliverable_ennl": "Record live L1 drop (132% -> 76%) and voltage stabilization (255 V -> 236 V) in <115s .MP4.",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. 430 Deferred Streets & 253V Trips",
                "script_nl": "430 wijkverzwaringen zijn uitgesteld door monteurstekort—terwijl zonnepanelen uitvallen op 253 V in straten waar de trafo nog 45% ruimte heeft!",
                "script_en": "430 neighborhood upgrades sit delayed by technician shortages—while solar trips at 253 V on streets with 45% spare transformer MVA!",
                "script_ennl": "430 Buurtaanpak streets sit deferred while inverters trip at 253 V despite 45% spare 3-phase kiosk MVA!",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live 3-Phase + RDT Street Fix",
                "script_nl": "WijkVersneller spoort fase-scheefstand op en plaatst in 4 uur een regelbare trafo + 4-been SiC fasebalancer: L1 daalt naar 76%, 0 meter graven!",
                "script_en": "WijkVersneller pinpoints phase skew and drops in an On-Load RDT + 4-leg SiC balancer in 4 hours: L1 drops to 76% with zero digging!",
                "script_ennl": "Triage flags phase-skewed streets and deploys a 4-hour RDT + SiC balancer: L1 drops to 76% with 0 trenching!",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. 9x Technician Multiplier",
                "script_nl": "Eén monteursploeg maakt zo 9x meer Drentse en RENDO-straten warmtepomp-klaar per jaar en koopt 8 jaar tijd voor definitief koper.",
                "script_en": "The exact same technician crew makes 9x more Drenthe and RENDO streets heat-pump-ready per year, buying 8 years for permanent copper.",
                "script_ennl": "Same technician crew upgrades 9x more streets per year, buying an 8-year bridge before cable digging.",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. Ready-to-Deploy Kiosk Pilot",
                "script_nl": "Bewezen componenten (Maschinenfabrik Reinhausen ECOTAP + SiC): klaar voor een 10-wijken proef bij Enexis en N.V. RENDO in Q1 2027.",
                "script_en": "Proven industrial hardware (on-load ECOTAP + SiC active filter): ready for a 10-kiosk RENDO & Enexis field trial in Q1 2027.",
                "script_ennl": "Commercially proven ECOTAP + SiC hardware—ready for a 10-kiosk Enexis/RENDO trial in Q1 2027.",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Mag een netbeheerder volgens de AVG (GDPR) wel slimme-meter spanningen uitlezen om fase-scheefstand per straat te zien?",
                "question_en": "Does GDPR permit a DSO to read smart-meter voltages to detect street-level phase imbalance?",
                "question_ennl": "Is reading smart-meter voltage bands for LV triage GDPR-compliant under the 2026 Energiewet?",
                "answer_nl": "Ja: netbewaking op geaggregeerd niveau (>=10 aansluitingen per LS-afgaande kabel) plus anonieme spanningsoverschrijdings-events (>253 V / <207 V) is expliciet toegestaan onder de Gedragscode Slimme Meters en Energiewet voor wettelijke spanningskwaliteit (NEN-EN 50160).",
                "answer_en": "Yes: feeder-aggregated telemetry (k>=10 connections) plus power-quality threshold alarms (>253 V / <207 V) is explicitly lawful under the Dutch Smart Meter Code of Conduct and 2026 Energy Act for statutory NEN-EN 50160 voltage compliance.",
                "answer_ennl": "Yes—k>=10 feeder aggregation and NEN-EN 50160 voltage-limit alarms (>253 V / <207 V) are explicitly permitted under Dutch DSO privacy codes.",
            },
            {
                "question_nl": "Past een RDT en fasebalancer fysiek wel in een bestaand compact betonnen transformatorhuisje?",
                "question_en": "Do an On-Load RDT and 4-leg SiC phase balancer physically fit inside existing compact Dutch transformer kiosks?",
                "question_ennl": "Does the hardware fit inside compact Dutch MS/LS betonnen trafohuisjes?",
                "answer_nl": "Ja! Compacte onder-last regelaars (zoals ECOTAP VPD) hebben exact dezelfde voetafdruk als een standaard 400/630 kVA olietrafo, en een 50–100 A wand-gemonteerde SiC fasebalancer hangt als een schoenendoos naast het LS-rek.",
                "answer_en": "Yes! Compact on-load tap modules (e.g., ECOTAP VPD) match the exact footprint of standard 400/630 kVA oil transformers, and a 60 A 4-leg SiC balancer mounts directly on the LV cabinet wall.",
                "answer_ennl": "Yes—compact ECOTAP VPD transformers share standard 400/630 kVA footprints, and the 60 A SiC balancer wall-mounts beside the LV busbar.",
            },
        ],
        "repo_accelerators": [
            {"label": "Scale & 430 Deferred Streets Data", "href": "congestion_scale_dashboard.html"},
            {"label": "Track 5 DON Work Packages", "href": "powerup_drenthe.html#pu-sec-don"},
            {"label": "Vol 05: RDT & Power Electronics PDF", "href": "../docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf"},
        ],
    },
    {
        "id": "WIN-07",
        "track_id": "TRK-03",
        "track_num": 3,
        "owner": "Provincie Drenthe (Bedrijventerrein v/d Toekomst)",
        "is_blue_ocean": False,
        "prize_targets": ["PARTNER_PILOT", "OVERALL_1000", "IMPACT_500"],
        "ideal_skills": ["SKILL_POWER_MATH", "SKILL_DATA_GIS", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 95,
            "architecture": 95,
            "impact": 94,
            "mvp_30h": 88,
            "blue_ocean": 87,
            "design_ux": 86,
            "student_fit": 87,
        },
        "metrics": {
            "mw_or_hosting_gain": "85% Steam Electrified on 0 Extra Winter MW",
            "lead_time_saved": "Bridges >2035 Coevorden Lock Today",
            "bc_ratio": 7.2,
            "anchor_stations": "NB-CVD-i1 (Coevorden >2035), MP (Meppel), WT (Wijster)",
            "pilot_horizon": "Q3 2027 Agro-Park Hub",
        },
        "title_nl": "StoomHub Drenthe: Kabelgepoolde Zand/Zout-Warmteaccu (€35/kWh) & Groengas-Schild",
        "title_en": "StoomHub Drenthe: Cable-Pooled Thermal Steam Battery (€35/kWh) & Biogas Shield",
        "title_ennl": "StoomHub Drenthe: Art. 3.109 Cable Pooling + €35/kWh_th Steam Battery + Agro-Biogas Hub",
        "tagline_nl": (
            "Overbrugt het >2035 net-slot bij Coevorden en Meppel voor Drentse voedings-/procesindustrie: combineert kabelpooling "
            "en TDTR-daluren met een 10x goedkopere hoge-temperatuur warmteaccu (€35/kWh_th) + lokaal agro-groengas tijdens Dunkelflauten."
        ),
        "tagline_en": (
            "Breaks the >2035 grid lock at Coevorden and Meppel for Drenthe food/process parks: pairs Art. 3.109 Cable Pooling and "
            "TDTR off-peak windows with a 10x-cheaper thermal steam battery (€35/kWh_th) + local agro-biogas for winter Dunkelflauten."
        ),
        "tagline_ennl": (
            "Unlocks 85% process-steam electrification 9 years ahead of Coevorden's >2035 HV upgrade using €35/kWh_th thermal "
            "storage (10x cheaper than Li-ion!) + TDTR off-peak charging + Drenthe agro-biogas peak shaving."
        ),
        "knelpunt_nl": (
            "Rond Coevorden Europark (NB-CVD-i1: TenneT oplevering pas >2035!), Meppel (MP: 9,9 MW tekort) en Wijster willen "
            "aardappel-, zuivel- en recyclingbedrijven van aardgas af voor 130–200 °C processtoom, maar e-boilers krijgen 0 MW "
            "vast transportrecht en Li-ion batterijen (€260/kWh_e) zijn veel te duur voor meerdaagse industriële warmte."
        ),
        "knelpunt_en": (
            "Around Coevorden Europark (NB-CVD-i1: TenneT completion >2035!), Meppel (MP: 9.9 MW deficit), and Wijster, agro-food, "
            "dairy, and recycling plants need 130–200 °C process steam decarbonized now, yet e-boilers face a 0 MW GTV freeze and "
            "Li-ion batteries (€260/kWh_e) are 8–10x too costly for multi-day industrial heat."
        ),
        "knelpunt_ennl": (
            "At Coevorden (NB-CVD-i1 >2035!) and Meppel (MP 9.9 MW deficit), agro/food factories cannot get firm MW for e-boilers, "
            "and €260/kWh_e Li-ion is 10x too expensive for 150 °C process steam."
        ),
        "architecture_nl": (
            "Multi-Carrier Bedrijventerrein-Architectuur op typisch Drents DNA: "
            "(1) Kabelpooling (Art. 3.109 Energiewet verruimd naar alle bedrijven >=100 kVA!) koppelt omliggende zonne-/windparken "
            "direct achter dezelfde aansluiting; "
            "(2) Een 500 °C Zand-/Smeltzout Warmteaccu (€25–45/kWh_th) laadt uitsluitend tijdens zonnepieken en TDTR nacht-/daluren "
            "(minimaal 85% jaaruren vrij beschikbaar op het net!) en levert 24/7 stoom; "
            "(3) Tijdens de 5% koudste winterpieken (CBC-afroep) neemt lokaal Drents mestvergistings-groengas naadloos over -> 0 MW winterpiek!"
        ),
        "architecture_en": (
            "Multi-Carrier Industrial Hub tailored to Drenthe's agro-industrial DNA: "
            "(1) Expanded Art. 3.109 Cable Pooling (>=100 kVA) wires adjacent solar/wind parks directly behind the factory meter; "
            "(2) A 500 °C Sand / Phase-Change Thermal Battery (€25–45/kWh_th) charges strictly during local PV peaks and TDTR off-peak "
            "hours (>=85% of the year with 50–65% tariff discount!) to supply 24/7 steam; "
            "(3) During the 5% winter Dunkelflaute curtailment windows, local Drenthe manure-biogas fires backup burners -> 0 MW winter grid peak!"
        ),
        "architecture_ennl": (
            "Art. 3.109 Cable Pooling (>=100 kVA) + €35/kWh_th 500 °C Thermal Steam Battery charged in TDTR off-peak windows "
            "(50–65% grid tariff discount) + local Drenthe agro-biogas backup for the 5% winter peak hours."
        ),
        "impact_nl": (
            "Verduurzaamt 85% van de industriële stoomvraag op Drentse bedrijventerreinen nú (9 jaar vóór Coevorden >2035!), met "
            "0,0 MW extra winter-GTV, 10x lagere opslag-CAPEX dan Li-ion en 68% CO2-reductie (B/C-ratio 7,2x)."
        ),
        "impact_en": (
            "Decarbonizes 85% of industrial process steam on Drenthe business parks immediately—9 years ahead of Coevorden's >2035 "
            "substation—requiring 0.0 MW of new winter peak GTV at 1/10th the CAPEX of Li-ion storage (B/C ratio 7.2x)."
        ),
        "impact_ennl": (
            "85% steam electrification 9 years ahead of NB-CVD-i1 (>2035), 0.0 MW extra winter GTV, and 10x lower CAPEX/kWh than Li-ion (B/C = 7.2x)."
        ),
        "why_it_wins_nl": (
            "Drenthe is dé agro- en maakprovincie van Noord-Nederland én Coevorden (>2035) is het zwaarste uitstelgeval in heel IP2026. "
            "Door 'elektronen -> goedkope zandwarmte + Drents groengas' te rekenen i.p.v. dure batterijen, overtuig je elk industrieel jurylid!"
        ),
        "why_it_wins_en": (
            "Coevorden (>2035) is the starkest delay in Drenthe's IP2026 ledger, and agro-process heat is Drenthe's industrial backbone. "
            "Beating €260/kWh Li-ion with €35/kWh thermal storage + TDTR tariffs + local biogas shows mature engineering economics!"
        ),
        "why_it_wins_ennl": (
            "Directly targets Drenthe's hardest IP2026 bottleneck (Coevorden NB-CVD-i1 >2035) with 10x cheaper €35/kWh_th thermal "
            "storage + TDTR + agro-biogas."
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "8.760-Uurs EPEX + TDTR Model",
                "deliverable_nl": "Koppel een 8.760-uurs EPEX prijsreeks + Enexis TDTR-venster (85% vrije uren) aan een 10 MW_th stoomvraag in Coevorden.",
                "deliverable_en": "Couple an 8,760-hour EPEX spot curve + TDTR 85%-window availability to a 10 MW_th Coevorden steam load.",
                "deliverable_ennl": "Simulate 8,760h EPEX + TDTR off-peak charging against a 10 MW_th Coevorden factory steam load.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "Li-Ion vs. StoomAccu + Biogas Calculator",
                "deliverable_nl": "Bouw interactieve CAPEX/OPEX vergelijker: Li-ion (€260/kWh) vs. Zand/Zout StoomAccu (€35/kWh) + 5% Drents groengas.",
                "deliverable_en": "Build interactive CAPEX/LCOH comparator: Li-ion (€260/kWh) vs. Thermal Steam Battery (€35/kWh) + 5% agro-biogas.",
                "deliverable_ennl": "Build live LCOH/CAPEX comparator: €260/kWh Li-ion vs. €35/kWh StoomAccu + 5% agro-biogas.",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "Kabelpooling Kaart Europark Coevorden",
                "deliverable_nl": "Teken op de kaart hoe omliggende zonneparken rond Coevorden/Meppel via Art. 3.109 direct de StoomAccu voeden.",
                "deliverable_en": "Map adjacent solar fields around Coevorden/Meppel pooling directly into the StoomAccu under Art. 3.109.",
                "deliverable_ennl": "Map Art. 3.109 cable-pooled solar parks around Coevorden Europark & Meppel.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "120s Industriële Businesscase Video",
                "deliverable_nl": "Laat zien waarom wachten tot >2035 niet hoeft: vandaag aansluiten op een TDTR-contract met 50–65% nettariefkorting!",
                "deliverable_en": "Prove factories don't have to wait until >2035: connect now via TDTR with a 50–65% ACM tariff discount!",
                "deliverable_ennl": "Show live how Coevorden firms bypass the >2035 wait today with TDTR + StoomAccu (<115s .MP4).",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. Coevorden >2035 Industrial Freeze",
                "script_nl": "Op Europark Coevorden komt hoogspanningsuitbreiding pas ná 2035—moeten Drentse fabrieken nog 10 jaar aardgas blijven stoken?",
                "script_en": "At Coevorden Europark, HV expansion won't arrive until after 2035—must Drenthe industry burn fossil gas for another decade?",
                "script_ennl": "Coevorden NB-CVD-i1 sits locked past 2035—how do Drenthe factories decarbonize process steam today?",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. 10x Cheaper Thermal Storage + TDTR",
                "script_nl": "StoomHub gebruikt géén dure Li-ion batterij, maar een €35/kWh warmteaccu die laadt op gekabelpoolde zon en TDTR-daluren (50–65% tariefkorting!).",
                "script_en": "StoomHub skips pricey Li-ion for a €35/kWh thermal battery charged via cable-pooled solar and TDTR off-peak windows (50–65% tariff discount!).",
                "script_ennl": "Replace €260/kWh Li-ion with a €35/kWh thermal battery charged via Art. 3.109 solar + TDTR off-peak windows!",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Winter Dunkelflaute Biogas Shield",
                "script_nl": "Tijdens de 5% koudste winterpieken schakelt het systeem terug naar lokaal Drents agro-groengas: 85% elektrisch, 0 MW extra winterbelasting!",
                "script_en": "During the 5% coldest winter grid peaks, local Drenthe agro-biogas takes over seamlessly: 85% electrified, 0 MW winter peak added!",
                "script_ennl": "Local agro-biogas covers the 5% winter curtailment hours: 85% steam electrified with 0.0 MW winter grid peak!",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. Immediate SDE++ & Flex-e Rollout",
                "script_nl": "Direct financierbaar uit SDE++ en RVO Flex-e voor Coevorden, Meppel en Wijster—9 jaar vóór het koper er ligt.",
                "script_en": "Bankable today under SDE++ and RVO Flex-e across Coevorden, Meppel, and Wijster—9 years before new HV copper arrives.",
                "script_ennl": "Bankable today via SDE++ & RVO Flex-e for Coevorden, Meppel & Wijster—9 years ahead of HV copper.",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Hoe hoog zijn de stilstandsverliezen (warmtelek) van zo'n 500 °C zand- of zout-warmteaccu over meerdere dagen?",
                "question_en": "What is the standing heat loss of a 500 °C sand or phase-change thermal battery across multi-day holds?",
                "question_ennl": "Don't high-temperature thermal batteries lose too much heat over 48–72 hours?",
                "answer_nl": "Geïsoleerde industriële warmteaccu's (zoals Rondo/Polar Night/Kraftblock) verliezen slechts 1–2% thermische energie per etmaal (round-trip warmte-tot-stoom rendement >90%), vergeleken met ~12–15% AC-DC-AC omzettingsverlies bij Li-ion!",
                "answer_en": "Insulated industrial thermal stores (Kraftblock/Rondo/Polar Night class) lose only 1–2% per 24 hours (>90% electricity-to-steam efficiency), outperforming Li-ion's ~13% AC-DC-AC conversion losses at 1/10th the cost!",
                "answer_ennl": "Industrial thermal stores lose just 1–2%/day (>90% power-to-steam efficiency) at 1/10th the CAPEX of Li-ion.",
            },
            {
                "question_nl": "Is er in Drenthe wel genoeg duurzaam groengas beschikbaar voor die laatste 15% winteruren?",
                "question_en": "Does Drenthe actually produce enough sustainable green gas to cover the remaining 15% winter hours?",
                "question_ennl": "Is regional Drenthe groengas supply sufficient for the winter backup window?",
                "answer_nl": "Juist doordat we 85% van het jaarverbruik elektrificeren daalt de gasvraag van het park met factor 6,7x! De bestaande invoeding van groengas op het RENDO- en Enexis-net in Zuidwest- en Zuidoost-Drenthe dekt die smalle winterpiek ruimschoots.",
                "answer_en": "Because we electrify 85% of annual steam hours, gas volume drops 6.7x! Existing biomethane injection into RENDO and Enexis gas grids across southern Drenthe easily covers that narrow 15% winter peaking wedge.",
                "answer_ennl": "Electrifying 85% cuts gas volume 6.7x, fitting comfortably within existing Drenthe RENDO/Enexis biomethane injection!",
            },
        ],
        "repo_accelerators": [
            {"label": "Coevorden & Meppel Cluster Data", "href": "../data/enexis_grootverbruikers_industrial_clusters.csv"},
            {"label": "TDTR & Cable Pooling Economics", "href": "grid_congestion_nl.html"},
            {"label": "Vol 06: Solutions & Contracts PDF", "href": "../docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf"},
        ],
    },
    {
        "id": "WIN-08",
        "track_id": "TRK-02",
        "track_num": 2,
        "owner": "TenneT TSO (Regionale Knelpunten & Maatregelen)",
        "is_blue_ocean": False,
        "prize_targets": ["DESIGN_500", "STUDENT_1000", "OVERALL_1000"],
        "ideal_skills": ["SKILL_DATA_GIS", "SKILL_UI_3D", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 95,
            "architecture": 92,
            "impact": 93,
            "mvp_30h": 96,
            "blue_ocean": 80,
            "design_ux": 96,
            "student_fit": 96,
        },
        "metrics": {
            "mw_or_hosting_gain": "2.99 GW GOTORK + >60 GW Queue De-Duped",
            "lead_time_saved": "3–6 Months Paper Unlock",
            "bc_ratio": 11.2,
            "anchor_stations": "All 12 Provinces + 119 Enexis Stations",
            "pilot_horizon": "Immediate Open Web Portal",
        },
        "title_nl": "SpookSlot Radar: GOTORK 'Papieren Congestie' Ontmaskeraar & GTV-Matchmaker",
        "title_en": "SpookSlot Radar: GOTORK 'Paper Congestion' Unmasker & GTV Sub-Lease Matchmaker",
        "title_ennl": "SpookSlot Radar: GOTORK Ghost-Capacity (2.99 GW) & Speculative Queue De-Duplicator",
        "tagline_nl": (
            "Maakt het onzichtbare verschil tussen '100% vol op papier' en '48% fysiek belast' visueel per station, schoont >60 GW "
            "aan dubbele spook-batterijaanvragen op en koppelt slapend GTV direct aan wachtende buurbedrijven vóór GOTORK-terugname."
        ),
        "tagline_en": (
            "Exposes the shocking gap between '100% locked on paper' and '48% physically loaded' per station, strips >60 GW of duplicate "
            "phantom BESS requests from the 76 GW queue, and matches idle GTV holders with waitlisted neighbors before GOTORK clawback."
        ),
        "tagline_ennl": (
            "Visualizes '100% Paper GTV Lock vs. 48% Physical Loading', de-duplicates the 76 GW -> 8.6 GW real queue, and matches "
            "hoarded GTV with waitlisted neighbors under ACM GOTORK & GTO rules."
        ),
        "knelpunt_nl": (
            "Nederland lijkt voor 75,98 GW 'op slot', maar twee papieren illusies verlammen de besluitvorming: (1) Bestaande grootverbruikers "
            "benutten gemiddeld slechts 40–50% van hun gecontracteerde GTV (Enexis vorderde via GOTORK al 2.986 MW terug!), en (2) >70 GW "
            "aan speculatieve batterij-aanvragen (vaak 5x dezelfde ontwikkelaar op 5 stations) vertroebelt de echte 8,6 GW wachtrij."
        ),
        "knelpunt_en": (
            "The Netherlands looks paralyzed by a 75.98 GW queue, yet two paper illusions blind planners: (1) Incumbent firms physically use "
            "only 40–50% of their contracted GTV (Enexis has already clawed back 2,986 MW via GOTORK!), and (2) >70 GW of duplicate "
            "speculative BESS filings obscure the genuine 8.6 GW real-economy waitlist."
        ),
        "knelpunt_ennl": (
            "Two paper illusions distort the 75.98 GW queue: 50%+ unused incumbent GTV ('spookcongestie' — 2,986 MW reclaimed by Enexis "
            "GOTORK) and >60 GW of duplicate speculative battery filings hiding the real 8.6 GW waitlist."
        ),
        "architecture_nl": (
            "Interactieve X-Ray Kaart ('Röntgenfoto van het Net') + Tweezijdige GTV-Clearingmarkt: "
            "(1) Dubbele laag per station: schuif een 'X-Ray lens' over Nederland om het contrast te zien tussen Contractuele Kleur (Rood) "
            "en Fysieke Piekbelasting + GOTORK-potentieel (Oranje/Groen); "
            "(2) 'Gate-2 Queue De-Duplicator' filtert speculatieve aanvragen op grondpositie/waarborgsom; en "
            "(3) 'Vrijwillige GTV-Deelmarkt': laat bedrijven met slapend GTV hun ruimte vrijwillig in een GTO inbrengen met een wachtende "
            "buurman (win-win vergoeding) vóórdat de netbeheerder het gratis afpakt onder ACM GOTORK!"
        ),
        "architecture_en": (
            "Interactive 'Grid X-Ray Lens' + Pre-GOTORK Voluntary GTV Matchmaker: "
            "(1) Draggable X-Ray map loupe revealing Contractual Red Lock vs. Physical 95th-Percentile Transformer Loading per station; "
            "(2) Gate-2 Readiness Filter stripping duplicate speculative BESS filings lacking land/escrow; and "
            "(3) Voluntary GTV Sharing Board incentivizing incumbents to pool unused GTV into an Art. 3.110 GTO with a waitlisted neighbor "
            "before mandatory zero-compensation GOTORK clawback!"
        ),
        "architecture_ennl": (
            "Draggable 'Paper vs. Physics X-Ray Loupe' across 12 provinces + Gate-2 speculative queue filter + voluntary pre-GOTORK "
            "GTV/GTO matchmaker between under-utilizing incumbents and waitlisted neighbors."
        ),
        "impact_nl": (
            "Maakt 1,5 tot 3,0 GW aan direct inzetbare 'papieren' transportruimte inzichtelijk tegen vrijwel €0 infrastructuurkosten "
            "(hoogste B/C-ratio van alle maatregelen: 11,2x!) en geeft TenneT/provincies zuivere zichtbaarheid op de echte wachtrij."
        ),
        "impact_en": (
            "Surfaces 1.5–3.0 GW of zero-copper 'paper headroom' at near-zero infrastructure cost (highest B/C ratio in the toolkit: 11.2x!) "
            "while giving TenneT and provincial governments clean visibility into genuine economic demand."
        ),
        "impact_ennl": (
            "Surfaces 1.5–3.0 GW of zero-copper GOTORK/GTO headroom (B/C = 11.2x!) and cleans >60 GW of speculative noise from planning maps."
        ),
        "why_it_wins_nl": (
            "Visueel goud voor de €500 Beste Design én €1.000 Studentenprijs: een sleepbare 'Röntgen-lens' die live over een rode kaart "
            "van Nederland beweegt en daaronder groene onbenutte fysieke ruimte laat oplichten is in 5 seconden door iedereen begrepen!"
        ),
        "why_it_wins_en": (
            "Pure visual gold for €500 Best Design and €1,000 Best Student Team: dragging an 'X-Ray Lens' across a solid-red map of the "
            "Netherlands to reveal green unused physical transformer capacity underneath is understood by every juror in 5 seconds!"
        ),
        "why_it_wins_ennl": (
            "Dragging a live 'Paper-vs-Physics X-Ray Loupe' over a red Netherlands map to reveal green physical headroom underneath is "
            "an instant showstopper for Best Design (€500) and Student (€1,000) judges!"
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "Paper-vs-Physics Dataset",
                "deliverable_nl": "Bereken per provincie en voor alle 119 stations de verhouding Gecontracteerd GTV vs. Fysieke Piek + 2.986 MW GOTORK-data.",
                "deliverable_en": "Compute Contracted GTV vs. Physical Peak + Enexis's 2,986 MW GOTORK benchmark across 12 provinces & 119 stations.",
                "deliverable_ennl": "Compute Contracted GTV vs. Physical Peak & 2,986 MW GOTORK headroom across 12 provinces & 119 stations.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "Interactieve SVG Röntgen-Lens",
                "deliverable_nl": "Bouw een vloeiende cirkelvormige muis-lens (X-Ray) over de PDOK-kaart: buiten de cirkel 'Contract-Rood', binnen de cirkel 'Fysiek-Groen'.",
                "deliverable_en": "Code a smooth circular SVG clipPath X-Ray loupe over the PDOK map: outside = Contractual Red, inside = Physical Load!",
                "deliverable_ennl": "Build interactive SVG clipPath X-Ray loupe revealing Physical Load underneath Contractual Red.",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "Pre-GOTORK Buur-Matchmaker",
                "deliverable_nl": "Voeg een klikbare 'Deel Slapend GTV'-module toe waar bedrijf A (42% benutting) matcht met wachtend buurbedrijf B op hetzelfde MS-station.",
                "deliverable_en": "Add clickable 'Pool Idle GTV' matchmaker pairing Incumbent A (42% utilization) with Waitlisted Neighbor B on the same substation.",
                "deliverable_ennl": "Add pre-GOTORK 'Pool Idle GTV' matchmaker on shared MS stations.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "120s X-Ray Demo Video",
                "deliverable_nl": "Open de video direct met de bewegende Röntgen-lens over Drenthe en Overijssel—visueel de meest memorabele pitch van de dag!",
                "deliverable_en": "Open frame 1 with the X-Ray lens sweeping over Drenthe and Overijssel—easily the most memorable visual of Friday!",
                "deliverable_ennl": "Open second 0:01 with the live X-Ray sweep over Drenthe/Overijssel (<115s .MP4).",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. Live X-Ray Sweep Over Red NL",
                "script_nl": "Nederland kleurt dieprood met 76 GW wachtrij—maar haal onze SpookSlot Röntgen-lens eroverheen en zie dat trafo's fysiek vaak halfleeg zijn!",
                "script_en": "The Netherlands looks solid red with a 76 GW queue—now sweep our SpookSlot X-Ray lens across it and see transformers sitting half-empty!",
                "script_ennl": "Sweep the X-Ray loupe over the solid-red 76 GW map to expose half-empty physical transformers underneath!",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. De-Duplicating 76 GW -> 8.6 GW",
                "script_nl": "Met één klik filteren we >60 GW aan dubbele speculatieve batterij-aanvragen weg én tonen we per station het GOTORK 'use-it-or-lose-it' potentieel.",
                "script_en": "One click strips >60 GW of duplicate speculative battery filings and maps exact station-by-station GOTORK 'use-it-or-lose-it' headroom.",
                "script_ennl": "Filter >60 GW of duplicate phantom BESS requests and map per-station GOTORK headroom.",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Win-Win Pre-GOTORK Matchmaking",
                "script_nl": "In plaats van juridisch touwtrekken koppelt SpookSlot bedrijven met slapend GTV vrijwillig in een GTO aan hun wachtende buurman.",
                "script_en": "Instead of slow legal clawbacks, SpookSlot pairs GTV-hoarding firms into a voluntary GTO with their waitlisted next-door neighbor.",
                "script_ennl": "Turn adversarial GOTORK clawbacks into fast voluntary Art. 3.110 GTO sharing between neighbors!",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. €0-Copper Capacity Today",
                "script_nl": "Enexis haalde al 2,99 GW terug met GOTORK; SpookSlot versnelt de volgende 2 GW landelijk met €0 koper en maximale transparantie.",
                "script_en": "Enexis already reclaimed 2.99 GW via GOTORK; SpookSlot unlocks the next 2 GW nationwide with €0 copper and full transparency.",
                "script_ennl": "Accelerates the next 2 GW of zero-copper GOTORK/GTO capacity nationwide (B/C = 11.2x).",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Mogen individuele GTV-contracten en benuttingscijfers van bedrijven wel openbaar op een kaart staan?",
                "question_en": "Can individual company GTV contracts and utilization rates be shown publicly without violating commercial confidentiality?",
                "question_ennl": "Doesn't showing unused GTV violate individual customer confidentiality?",
                "answer_nl": "De publieke Röntgen-kaart toont uitsluitend geaggregeerde ruimte per HS/MS-station (100% conform Netcode/Capaciteitskaart), en de buur-matchmaker werkt 'dubbel-blind' (opt-in zoals een dark pool) totdat beide bedrijven op hetzelfde station akkoord klikken!",
                "answer_en": "The public X-Ray map aggregates strictly at the HS/MS substation level (100% Netcode-compliant), while the neighbor matchmaker operates double-blind (opt-in dark pool) until two firms on the same feeder mutually consent!",
                "answer_ennl": "Public X-Ray aggregates at HS/MS station level; firm-to-firm matchmaking runs as an opt-in double-blind board.",
            },
            {
                "question_nl": "Waarom zou een bedrijf met onbenut GTV vrijwillig meedoen in plaats van zijn recht vast te houden voor latere groei?",
                "question_en": "Why would a firm voluntarily share idle GTV instead of hoarding it for future expansion?",
                "question_ennl": "Why would incumbents share unused GTV voluntarily?",
                "answer_nl": "Omdat ACM's aangescherpte GOTORK-regel ('Use-It-Or-Lose-It') onbenut GTV anders gratis en permanent inneemt! Door het vrijwillig tijdelijk in een GTO met een buurman te delen, behoudt het bedrijf medezeggenschap én bespaart het direct 30–50% op zijn eigen kW-contracttarief.",
                "answer_en": "Because ACM's strict GOTORK 'Use-It-Or-Lose-It' rule claws back chronic unused GTV permanently with €0 compensation! Pooling it voluntarily in a time-bounded GTO preserves expansion clauses AND cuts their own kW contract fee by 30–50%.",
                "answer_ennl": "Because ACM GOTORK claws back unused GTV permanently for €0—whereas voluntary GTO pooling preserves rights and cuts kW fees 30–50%!",
            },
        ],
        "repo_accelerators": [
            {"label": "75.98 GW vs. 8.6 GW Bento Dashboard", "href": "congestion_scale_dashboard.html"},
            {"label": "PDOK 12-Province GeoJSON", "href": "../data/nl_provinces_pdok_cbs_2024.json"},
            {"label": "GOTORK 2,986 MW Evidence Ledger", "href": "../data/nl_grid_congestion_economics_and_solutions.json"},
        ],
    },
    {
        "id": "WIN-09",
        "track_id": "TRK-04",
        "track_num": 4,
        "owner": "Provincie Drenthe (Natuur & Draagvlak)",
        "is_blue_ocean": True,
        "prize_targets": ["DESIGN_500", "PUBLIC_250", "IMPACT_500"],
        "ideal_skills": ["SKILL_UI_3D", "SKILL_DATA_GIS", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 91,
            "architecture": 89,
            "impact": 93,
            "mvp_30h": 95,
            "blue_ocean": 98,
            "design_ux": 99,
            "student_fit": 94,
        },
        "metrics": {
            "mw_or_hosting_gain": "-65% Zienswijzen / Appeal Delay",
            "lead_time_saved": "-18 to -30 Months Local Permitting",
            "bc_ratio": 6.1,
            "anchor_stations": "NB-WT-i1 (Wijster), NB-MPN-i1 (Meppel Noord), 2,500 LV Kiosks",
            "pilot_horizon": "Immediate Municipal Co-Design App",
        },
        "title_nl": "MeeBouw Drenthe 3D: Interactieve Buurt- & Landschapsstudio voor Trafo's en Stations",
        "title_en": "MeeBouw Drenthe 3D: Participatory Landscape & Acoustic Co-Design Studio",
        "title_ennl": "MeeBouw Drenthe 3D: Citizen Co-Design Studio (Drentse Houtwallen, 100 Hz Sound & Buurtfonds)",
        "tagline_nl": (
            "Blue-Ocean favoriet voor €500 Beste Design & €250 Publieksprijs: laat omwonenden in een 3D-landschapsstudio zelf "
            "Drentse houtwallen, geluidsdempende aardwallen (-12 dB op 100 Hz brom!) en een Buurtfonds inrichten rond nieuwe stations."
        ),
        "tagline_en": (
            "Blue-Ocean favorite for €500 Best Design & €250 Public Vote: lets neighbors co-design native Drenthe hedgerows, acoustic "
            "earth berms (-12 dB on 100 Hz transformer hum!), sedum kiosks, and a Community Fund in live 3D before permits are filed."
        ),
        "tagline_ennl": (
            "Blue-Ocean Track 4 + €500 Design standout: interactive 3D studio where residents co-design Drentse houtwallen, -12 dB(A) "
            "100 Hz acoustic earth berms, and Buurtfonds benefits while maintaining NEN 3840 safety clearances."
        ),
        "knelpunt_nl": (
            "Elke maand moeten tientallen nieuwe MS/LS-wijktrafohuisjes en grote 110/20 kV-stations (4–6 hectare zoals Meppel Noord "
            "NB-MPN-i1 en Wijster NB-WT-i1) in Drenthe ingepast worden. Bewoners krijgen nu achteraf een platte technische tekening, "
            "vrezen uitzichtverlies en 100 Hz trafobrom, en dienen massaal zienswijzen in die projecten 2+ jaar vertragen."
        ),
        "knelpunt_en": (
            "Thousands of compact MV/LV kiosks and 4–6 hectare 110/20 kV substations (like Meppel Noord NB-MPN-i1 and Wijster NB-WT-i1) "
            "must be sited inside Drenthe communities. Handing residents flat CAD blueprints sparks anger over visual blight and 100 Hz "
            "transformer hum, triggering formal objections (zienswijzen) that stall permits by 2+ years."
        ),
        "knelpunt_ennl": (
            "Siting 4–6 ha substations (NB-MPN-i1, NB-WT-i1) and thousands of neighborhood kiosks with static CAD blueprints triggers "
            "fierce objections over visual blight and 100 Hz hum, stalling Omgevingswet permits by 2+ years."
        ),
        "architecture_nl": (
            "Browser-native 3D Participatie- & Akoestiek-Sandbox met ingebouwde NEN-veiligheidsregels: "
            "(1) Bewoners plaatsen in 3D inheemse 'Drentse Houtwallen' (eik/hazelaar/meidoorn), bloemrijke aardwallen en sedumdaken, "
            "terwijl de engine automatisch de verplichte NEN 3840 blus-/onderhoudszones en koellucht-roosters vrijhoudt!; "
            "(2) Live '100 Hz Geluidsmeter' laat zien én horen hoe een schuine begroeide aardwal het trafogeluid bij de gevel van "
            "44 dB(A) naar een onhoorbare 31 dB(A) dempt; en (3) Bewoners stemmen over de besteding van het Buurtfonds (speelplek/buurtbatterij)."
        ),
        "architecture_en": (
            "Browser-native 3D Co-Design & Acoustic Sandbox with hardwired DSO safety envelopes: "
            "(1) Residents drag-and-drop native Drenthe hedgerows (houtwallen), biodiverse earth berms, and sedum kiosk roofs while the "
            "engine automatically enforces NEN 3840 truck/fire clearances and transformer cooling airflow!; "
            "(2) Live '100 Hz Acoustic Ray-Tracer' calculates & plays how a vegetated berm drops facade hum from 44 dB(A) to 31 dB(A); "
            "and (3) Neighbors vote on allocating the statutory Community Benefit Fund, exporting a signed Omgevingsakkoord."
        ),
        "architecture_ennl": (
            "WebGL/3D Co-Design Studio enforcing NEN 3840 DSO clearances & cooling airflow while computing live 100 Hz acoustic "
            "attenuation (-12 dB(A) earth berms), biodiversity points, and Buurtfonds voting."
        ),
        "impact_nl": (
            "Vermindert formele zienswijzen en beroepszaken bij wijktrafo's en onderstations met 60–75%, versnelt ruimtelijke inpassing "
            "met 18–30 maanden én verhoogt lokale biodiversiteit met inheemse Drentse landschapselementen (B/C-ratio 6,1x)."
        ),
        "impact_en": (
            "Reduces formal resident objections and court appeals on substations and kiosks by 60–75%, saves 18–30 months on municipal "
            "spatial procedures, and embeds native Drenthe landscape ecology into every grid asset (B/C ratio 6.1x)."
        ),
        "impact_ennl": (
            "-60% to -75% formal zienswijzen/appeals, 18–30 months faster Omgevingswet permitting, and verified <35 dB(A) night "
            "acoustic comfort (B/C = 6.1x)."
        ),
        "why_it_wins_nl": (
            "Combineert de Blue-Ocean finalekans van Track 4 met een onweerstaanbare 3D visuele beleving én een klikbare 'Luister naar "
            "het verschil in 100 Hz trafobrom'-knop—dé gedroomde winnaar voor Beste Design (€500) en Publieksprijs (€250)!"
        ),
        "why_it_wins_en": (
            "Combines Track 4's Blue-Ocean Finale odds with gorgeous 3D interactive visuals and a WebAudio 'Hear the 100 Hz Hum Drop' "
            "toggle—making it the runaway favorite for €500 Best Design and €250 Public Vote!"
        ),
        "why_it_wins_ennl": (
            "Unites Track 4 Blue-Ocean Finale odds with interactive 3D landscaping + a live WebAudio 100 Hz hum-attenuation demo—built "
            "to sweep €500 Best Design & €250 Public Vote!"
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "3D Kiosk/Station + NEN-SafetyZones",
                "deliverable_nl": "Bouw een lichtgewicht Three.js/Canvas 3D-scène rond een Drents station met rode verboden NEN-onderhoudsvlakken en groene inrichtingszones.",
                "deliverable_en": "Build lightweight 3D WebGL scene of a Drenthe substation showing red no-build NEN maintenance clearances and green co-design rings.",
                "deliverable_ennl": "Build WebGL 3D substation/kiosk scene with enforced NEN 3840 maintenance/cooling clearance zones.",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "Houtwal-Bouwer & 100 Hz WebAudio",
                "deliverable_nl": "Voeg plaatsbare Drentse houtwallen, sedumdak en aardwal toe + WebAudio 100 Hz geluidsdemping van 44 dB(A) naar 31 dB(A)!",
                "deliverable_en": "Add draggable Drenthe hedgerows, sedum roof & earth berm + live WebAudio 100 Hz hum attenuation (44 -> 31 dB(A))!",
                "deliverable_ennl": "Add draggable houtwallen, earth berms + WebAudio 100 Hz hum synthesizer dropping from 44 to 31 dB(A).",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "Buurtfonds Stemming & Akkoord-PDF",
                "deliverable_nl": "Laat bewoners €75.000 omgevingsbudget verdelen (bijenweide / zonnedak buurthuis / deelauto) en exporteer het 'Drents Buurtakkoord'.",
                "deliverable_en": "Let neighbors allocate a €75k community budget (pollinator meadow / community solar / playground) and export a 'Buurtakkoord' PDF.",
                "deliverable_ennl": "Add €75k Buurtfonds voting slider + 1-click Enexis-ready Omgevingsakkoord summary.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "Empathische & Visuele 120s .MP4",
                "deliverable_nl": "Laat in 115s een kaal grijs betonblok veranderen in een stil, groen Drents esdorpen-landschap mét buurtsteun!",
                "deliverable_en": "Transform a stark grey concrete box into a quiet, biodiverse Drenthe esdorp landscape on camera in 115 seconds!",
                "deliverable_ennl": "Transform a stark concrete kiosk/station into a quiet, biodiverse Drenthe landscape live (<115s .MP4).",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. Why Neighbors Fight Grey Concrete",
                "script_nl": "Niemand wil uitkijken op een kaal hekwerk van 5 hectare of wakker liggen van 100 Hz trafobrom—daarom stranden Drentse stations jarenlang in bezwaar.",
                "script_en": "Nobody wants a 5-hectare chain-link fence or a 100 Hz hum outside their bedroom—that's why grid permits stall for years in objections.",
                "script_ennl": "Stark concrete & 100 Hz hum trigger years of NIMBY appeals across Drenthe villages.",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live 3D Co-Design & 100 Hz Audio",
                "script_nl": "In MeeBouw Drenthe 3D slepen bewoners zelf Drentse houtwallen en een bloemrijke aardwal rond het station: hoor hoe de brom met 12 dB verdwijnt!",
                "script_en": "In MeeBouw Drenthe 3D, residents drag native hedgerows and an acoustic berm around the site—listen live as the 100 Hz hum drops 12 dB!",
                "script_ennl": "Drag Drentse houtwallen & an acoustic berm in 3D while NEN safety stays locked—hear the 100 Hz hum drop 12 dB!",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Enexis Safety + Biodiversity Score",
                "script_nl": "Onder de motorkap bewaakt onze tool 100% de koellucht en kraanopstelplaatsen van Enexis/TenneT én berekent hij direct de Drentse natuurpunten.",
                "script_en": "Under the hood, the engine enforces 100% of Enexis/TenneT cooling and crane clearances while scoring provincial biodiversity net-gain.",
                "script_ennl": "Enforces 100% of Enexis crane/cooling clearances automatically while scoring biodiversity net-gain.",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. From Objection to Buurtakkoord",
                "script_nl": "Van 3 jaar Raad van State naar één gezamenlijke ontwerpavond in het dorpshuis—klaar voor Meppel Noord en Wijster!",
                "script_en": "Turns 3 years of courtroom appeals into one collaborative village-hall evening—ready for Meppel Noord and Wijster!",
                "script_ennl": "Replaces 3 years of appeals with one village-hall co-design night—ready for Meppel Noord & Wijster!",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Blokkeert een begroeide aardwal of houtwal rond een transformator niet de natuurlijke luchtkoeling waardoor de trafo juist oververhit raakt?",
                "question_en": "Won't wrapping an earth berm or hedgerow around a substation choke natural airflow and overheat the transformers?",
                "question_ennl": "Doesn't landscaping around kiosks/substations choke ONAN transformer cooling?",
                "answer_nl": "Cruciaal punt! Daarom dwingt onze 3D-engine een minimale 3,5 m vrije konvectie-gracht en schoorsteeneffect af, en plaatst de aardwal op de akoestische brekingsafstand—waardoor 100 Hz geluidsgolven omhoog buigen zónder dat de ONAN-koelluchtstroom daalt.",
                "answer_en": "Critical thermal check! Our 3D engine hard-locks a 3.5 m unobstructed convection moat around radiators and positions the sloped berm at the acoustic diffraction radius—deflecting 100 Hz sound waves skyward with zero ONAN airflow penalty.",
                "answer_ennl": "Our 3D engine enforces a 3.5 m unobstructed ONAN convection moat and places sloped berms at the diffraction radius—zero thermal derating!",
            },
            {
                "question_nl": "Wekt meebeslissen geen valse verwachtingen als de locatie van het station zelf niet meer kan schuiven?",
                "question_en": "Doesn't co-design create false expectations when the electrical location of the station itself is fixed?",
                "question_ennl": "How do you avoid false expectations when the grid node coordinates are fixed?",
                "answer_nl": "Juist door eerlijke kaders vooraf: de rode elektrotechnische kern en kraanbaan staan vast ('niet verschuifbaar'), terwijl de groene schil van 30 meter én het Buurtfonds 100% echt door het dorp bepaald worden—en Enexis zich vooraf committeert om het gekozen ontwerp te bouwen.",
                "answer_en": "Honest boundaries build trust: the red electrical footprint is visibly locked upfront, while the 30-meter green buffer and Community Fund are 100% genuinely decided by residents with pre-approved DSO buildable catalog items.",
                "answer_ennl": "Transparent guardrails: the red electrical core is locked, while every item in the 30m green ring comes from a pre-approved DSO build catalog.",
            },
        ],
        "repo_accelerators": [
            {"label": "Standalone WebGL 3D Engine", "href": "grid_congestion_3d.html"},
            {"label": "Wijster & Meppel Noord IP2026 Rows", "href": "../data/enexis_hs_ms_stations_ip2026_matrix.csv"},
            {"label": "Track 4 Provincie Drenthe Brief", "href": "powerup_drenthe.html?track=TRK-04"},
        ],
    },
    {
        "id": "WIN-10",
        "track_id": "TRK-01",
        "track_num": 1,
        "owner": "Netbeheer Nederland (Clean-Sheet 2050)",
        "is_blue_ocean": False,
        "prize_targets": ["OVERALL_1000", "PARTNER_PILOT", "IMPACT_500"],
        "ideal_skills": ["SKILL_POWER_MATH", "SKILL_DATA_GIS", "SKILL_POLICY_PITCH"],
        "scores": {
            "knelpunt": 98,
            "architecture": 97,
            "impact": 96,
            "mvp_30h": 89,
            "blue_ocean": 87,
            "design_ux": 89,
            "student_fit": 91,
        },
        "metrics": {
            "mw_or_hosting_gain": "-65% Winter Peak / €20B Copper Saved",
            "lead_time_saved": "Reuses 100% Existing RENDO/Enexis Gas Pipes",
            "bc_ratio": 8.0,
            "anchor_stations": "National 2050 + Drenthe/Zuidwending H2/Biogas",
            "pilot_horizon": "Immediate Hybrid Reflex Standard",
        },
        "title_nl": "WinterSchild -10°C: Gekoppeld Elektriciteit + Groengas + H2 Dunkelflaute-Ontwerp",
        "title_en": "WinterSchild -10°C: Coupled Electricity + Biogas + H2 Dunkelflaute Grid Architecture",
        "title_ennl": "WinterSchild -10°C: Multi-Carrier Electricity + RENDO/Enexis Groengas + H2 Coupled Grid",
        "tagline_nl": (
            "Beantwoordt Track 1 door te weigeren het stroomnet voor slechts 80 ijskoude winteruren per jaar 3x te overdimensioneren: "
            "koppelt elektriciteit fysiek aan bestaande RENDO/Enexis groengasleidingen en Noordelijke H2-zoutcavernes via een -2 °C reflex."
        ),
        "tagline_en": (
            "Answers Track 1 with a provocative truth: never overbuild copper 3x for 80 freezing Dunkelflaute hours/year! Physically "
            "couples the power grid with existing RENDO/Enexis green-gas pipes and Northern H2 salt caverns via an autonomous -2 °C reflex."
        ),
        "tagline_ennl": (
            "Clean-sheet Multi-Carrier Architecture preventing 163.2 °C IEC 60076-7 transformer flashovers and saving €20B+ in "
            "80-hour winter copper by coupling electricity with existing RENDO/Enexis groengas & Northern H2 caverns."
        ),
        "knelpunt_nl": (
            "Als heel Nederland all-electric verwarmt, zakt tijdens een windstille vorstweek (-10 °C Dunkelflaute) de COP van warmtepompen "
            "van 4,2 naar 1,8 en springen elektrische bijstookelementen tegelijk aan: een 3,4x gelijktijdigheidspiek die wijktrafo's naar "
            "163,2 °C drijft (IEC 60076-7 isolatiesloop!) terwijl onze uitstekende gasleidingen werkloos in de grond liggen."
        ),
        "knelpunt_en": (
            "In a 100% all-electric Netherlands, a windless -10 °C Dunkelflaute collapses heat-pump COP from 4.2 to 1.8 and triggers "
            "resistive backup heaters simultaneously—a 3.4x winter spike that drives MV/LV oil transformers to 163.2 °C (IEC 60076-7 "
            "thermal runaway!) and demands €20B+ of copper used <80 hours/year while existing gas pipes get scrapped."
        ),
        "knelpunt_ennl": (
            "All-electric heating during a -10 °C Dunkelflaute collapses COP (4.2 -> 1.8), driving transformers to 163.2 °C (IEC 60076-7 "
            "flashover) and demanding €20B+ of copper used <80 h/yr while existing RENDO/Enexis gas pipes sit underused."
        ),
        "architecture_nl": (
            "Integraal Moleculen + Elektronen Systeemontwerp ('Ontwerp voor 8.680 uur op stroom, vang 80 vorsturen op met moleculen'): "
            "(1) Bestaande lagedruk-gasnetten (RENDO/Enexis) voor woonwijken op lokaal Drents groengas + het Hynetwork waterstofnet "
            "(gevoed uit zoutcavernes Zuidwending/Gasseltenijveen!) voor industrie fungeren als TWh-winterbatterij; "
            "(2) Elke bivalente warmtepomp/ketel bevat een autonome dual-trigger reflex: zodra T_buiten <= -2 °C ÓF wijkspanning U < 216 V, "
            "schakelt de warmtevraag 100% over op groene moleculen -> knipt 65% van de nationale ontwerp-elektriciteitspiek permanent weg!"
        ),
        "architecture_en": (
            "Clean-Sheet 'Electrons for 8,680h + Molecules for 80h' Coupled System Architecture: "
            "(1) Repurposes existing RENDO/Enexis low-pressure biomethane grids (residential) and Hynetwork hydrogen pipelines + Northern "
            "salt caverns at Zuidwending (industrial/peaking) as multi-terawatt-hour seasonal storage; "
            "(2) Hardwires an autonomous bivalent edge reflex (T_outdoor <= -2 °C OR local voltage U < 216 V) switching heating 100% "
            "onto green molecules during freeze events—permanently shaving 65% off national peak copper sizing!"
        ),
        "architecture_ennl": (
            "Integrated Electrons + Molecules Grid: sizes copper for 8,680 normal hours while existing RENDO/Enexis groengas pipes & "
            "Northern H2 salt caverns absorb the 80-hour -10 °C Dunkelflaute via an autonomous (T <= -2 °C or U < 216 V) bivalent reflex."
        ),
        "impact_nl": (
            "Bespaart €18 tot €25 miljard aan onnodig '80-uurs winterkoper' in Nederland, houdt trafo-hotspots veilig onder 98 °C "
            "(0% verouderingsversnelling volgens IEC 60076-7) en geeft Noord-Nederland (Drenthe/Groningen) de sleutelrol als nationale "
            "winterbatterij (B/C-ratio 8,0x)."
        ),
        "impact_en": (
            "Saves €18B–€25B in over-dimensioned national '80-hour winter peak copper', caps transformer hotspots safely below 98 °C "
            "(zero accelerated IEC 60076-7 aging), and positions Drenthe/Northern Netherlands' gas & cavern assets as the nation's "
            "seasonal backbone (B/C ratio 8.0x)."
        ),
        "impact_ennl": (
            "Avoids €18B–€25B in 80-hour winter copper, keeps IEC 60076-7 transformer hotspots <98 °C (vs. 163.2 °C), and leverages "
            "100% existing Drenthe/Northern gas & H2 infrastructure (B/C = 8.0x)."
        ),
        "why_it_wins_nl": (
            "Juryleden van zowel Netbeheer Nederland, Enexis als N.V. RENDO beheren elektriciteit ÉN gas! Een Track 1-visie die bewijst "
            "dat het slopen van gasnetten €20 mrd extra stroomcongestie veroorzaakt—onderbouwd met echte IEC 60076-7 trafofysica—raakt een gevoelige snaar!"
        ),
        "why_it_wins_en": (
            "Judges from Netbeheer Nederland, Enexis, and N.V. RENDO operate BOTH electricity and gas networks! Proving with exact "
            "IEC 60076-7 thermal physics that decommissioning gas pipes creates a €20B 80-hour power spike resonates deeply with every executive in the room!"
        ),
        "why_it_wins_ennl": (
            "NBNL, Enexis & RENDO manage BOTH power and gas grids—proving via IEC 60076-7 hotspot math that keeping green-molecule pipes "
            "saves €20B in 80-hour winter copper is an executive-level masterstroke!"
        ),
        "sprint_30h": [
            {
                "window": "Thu 10:00–14:00",
                "milestone": "IEC 60076-7 -10°C Vorst-Model",
                "deliverable_nl": "Gebruik de IEC 60076-7 thermische trafo-vergelijkingen uit deze repo om het verschil te tonen tussen All-Electric (163,2 °C!) en WinterSchild (94 °C).",
                "deliverable_en": "Use the IEC 60076-7 transformer thermal equations already in this repo to contrast All-Electric (163.2 °C!) vs. WinterSchild (94 °C).",
                "deliverable_ennl": "Run our repo's IEC 60076-7 thermal solver contrasting All-Electric (163.2 °C flashover) vs. WinterSchild (94 °C).",
            },
            {
                "window": "Thu 14:30–23:00",
                "milestone": "8.760u Belastingduurkromme & €20B Besparing",
                "deliverable_nl": "Bouw een interactieve 'Snijd de 80 Vorsturen Af'-schuifbalk op de jaarlijkse belastingduurkromme die live miljarden € aan uitgespaard koper toont.",
                "deliverable_en": "Build interactive 'Shave the Top 80 Freeze Hours' slider on the 8,760h load-duration curve computing €B of avoided copper.",
                "deliverable_ennl": "Build interactive 8,760h Load-Duration Curve 'Top-80h Molecule Shave' slider computing €B copper saved.",
            },
            {
                "window": "Fri 08:00–12:30",
                "milestone": "Noordelijke Multi-Carrier Systeemkaart",
                "deliverable_nl": "Visualiseer de koppeling tussen Drentse groengas-invoeding, Hynetwork Drenthe en de 110/20 kV elektriciteitsstations.",
                "deliverable_en": "Map the physical coupling between Drenthe biomethane injection, Hynetwork H2 backbone, and 110/20 kV power substations.",
                "deliverable_ennl": "Map coupled Drenthe RENDO/Enexis biomethane + Hynetwork H2 + 110/20 kV stations.",
            },
            {
                "window": "Fri 12:30–16:00",
                "milestone": "120s Visie & Fysica Pitch",
                "deliverable_nl": "Open met de 163,2 °C exploderende trafo bij -10 °C en eindig met €20 mrd besparing door elektronen + moleculen slim samen te smeden.",
                "deliverable_en": "Open with the 163.2 °C transformer runaway at -10 °C and close on €20B saved by uniting electrons and green molecules.",
                "deliverable_ennl": "Open with the -10 °C 163.2 °C hotspot spike and close with €20B saved via coupled Drenthe molecules (<115s .MP4).",
            },
        ],
        "video_storyboard_120s": [
            {
                "timecode": "0:00 – 0:20",
                "scene": "1. The 80-Hour -10°C Trap",
                "script_nl": "Gaan we echt €20 miljard aan extra koper begraven dat 8.680 uur per jaar leeg ligt, puur voor één koude windstille vorstweek bij -10 °C?",
                "script_en": "Are we really going to bury €20 billion of extra copper that sits idle 8,680 hours a year, just for one windless -10 °C freeze week?",
                "script_ennl": "Why bury €20B of copper that sits idle 99% of the year just to survive 80 windless -10 °C freeze hours?",
            },
            {
                "timecode": "0:20 – 0:55",
                "scene": "2. Live IEC 60076-7 Hotspot Proof",
                "script_nl": "Zie onze simulatie: all-electric jaagt wijktrafo's naar een dodelijke 163 °C, maar een simpele -2 °C groengas/H2-reflex houdt elke trafo veilig op 94 °C!",
                "script_en": "Watch our thermal solver: all-electric drives kiosks to a fatal 163 °C, while an autonomous -2 °C green-gas/H2 reflex holds them safely at 94 °C!",
                "script_ennl": "Live IEC 60076-7 solver: all-electric hits 163.2 °C flashover; autonomous -2 °C molecule switch holds 94 °C!",
            },
            {
                "timecode": "0:55 – 1:35",
                "scene": "3. Reusing Drenthe Pipes & Caverns",
                "script_nl": "92% van de jaarwarmte komt schoon uit elektronen; de piek van 8% komt uit bestaande RENDO/Enexis-leidingen op Drents groengas en Noordelijke H2-opslag.",
                "script_en": "92% of annual heat runs on clean electrons; the sharp 8% winter peak rides existing RENDO/Enexis biomethane pipes and Northern H2 caverns.",
                "script_ennl": "92% clean electrons + 8% winter peak carried by existing RENDO/Enexis biomethane pipes & Northern H2 caverns.",
            },
            {
                "timecode": "1:35 – 2:00",
                "scene": "4. Clean-Sheet 2050 = Multi-Carrier",
                "script_nl": "Het slimste elektriciteitsnet van 2050 is géén stroom-eiland, maar een gekoppeld elektronen-én-moleculennet—en Drenthe heeft beide al liggen!",
                "script_en": "The smartest 2050 electricity grid isn't an electric island—it's a coupled electron-and-molecule system, and Drenthe already owns both!",
                "script_ennl": "The optimal 2050 power grid is a coupled electron-molecule system—and Drenthe already owns the pipes!",
            },
        ],
        "jury_qa_defense": [
            {
                "question_nl": "Twee netten in de grond houden (elektriciteit én gas) kost toch dubbele onderhoudskosten voor burgers?",
                "question_en": "Doesn't keeping both electricity and gas distribution pipes in the ground burden citizens with double maintenance tariffs?",
                "question_ennl": "Isn't maintaining dual electricity + gas networks in residential streets too expensive?",
                "answer_nl": "CE Delft & Netbeheer Nederland II3050 tonen aan dat onderhoud van reeds afgeschreven lagedruk PVC/PE-gasleidingen (~€60–90/aansluiting/jr) 3 tot 4x goedkoper is dan het verdriedubbelen van alle LS/MS/HS-kabels en stations én aanschaf van zwaardere all-electric warmtepompen in naoorlogse woningen!",
                "answer_en": "II3050 and CE Delft studies confirm maintaining already-depreciated PE/PVC gas pipes (~€60–90/home/yr) costs 3–4x LESS than tripling LV/MV/HV cables & substations plus retrofitting pre-1990 homes for all-electric peak loads!",
                "answer_ennl": "Maintaining depreciated PE/PVC gas pipes (~€75/home/yr) is 3–4x cheaper than tripling LV/MV/HV copper for an 80-hour winter spike!",
            },
            {
                "question_nl": "Hoe voorkom je dat iedereen ook bij +8 °C nog goedkoop gas stookt in plaats van elektriciteit?",
                "question_en": "How do you ensure hybrid systems only burn scarce green gas during true winter grid stress rather than mild +8 °C weather?",
                "question_ennl": "How do you prevent scarce groengas from being wasted in mild +8 °C weather?",
                "answer_nl": "Door de regeling te verankeren in de NEN-firmware en nettarieven: boven 0 °C én bij normale netspanning draait uitsluitend de warmtepomp (COP >3,5); de gasketel ontgrendelt alléén bij vorst (<= -2 °C), lokale onderspanning (<216 V) of een GOPACS/netbeheer-signaal.",
                "answer_en": "Firmware + tariff locking: above 0 °C at normal voltage, only the electric heat pump runs (COP >3.5); the biomethane burner unlocks strictly under frost (<= -2 °C), local undervoltage (<216 V), or a DSO congestion broadcast.",
                "answer_ennl": "Smart firmware interlock: electric HP runs 100% above 0 °C; biomethane unlocks strictly at T <= -2 °C, U < 216 V, or DSO congestion signal.",
            },
        ],
        "repo_accelerators": [
            {"label": "Vol 04: Dunkelflaute & 163.2°C Physics PDF", "href": "../docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf"},
            {"label": "IEC 60076-7 Thermal & Load Simulator", "href": "grid_congestion_nl.html"},
            {"label": "Dutch Energy Market & Multi-Carrier Guide", "href": "energy_market_nl.html"},
        ],
    },
]

WINNING_IDEAS: list[dict[str, Any]] = WINNING_IDEAS_PART_1 + WINNING_IDEAS_PART_2


def build_winning_ideas_payload() -> dict[str, Any]:
    """Assemble deterministic JSON payload for `data/powerup_winning_ideas.json`."""
    return {
        "dataset_id": "powerup_winning_ideas",
        "version": "1.0.0",
        "reference_date": "2026-10-29",
        "scoring_dimensions": SCORING_DIMENSIONS,
        "strategy_presets": STRATEGY_PRESETS,
        "team_skills": TEAM_SKILLS,
        "winning_ideas": WINNING_IDEAS,
        "submission_checklist": SUBMISSION_CHECKLIST,
    }
