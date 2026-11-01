"""Reproduce the hackathon comparison from the preserved review ballots.

Separate panels are aggregated with the same predeclared rank-sum rule and
are never pooled into one winner:

- Astra panel: three GPT-6 Astra ultra reviewers (critic, skeptic, judge) in
  ``docs/fact-check/hackathon/``.
- Argon panel: four Antigravity Argon High reviewers (coordinator, critic,
  skeptic, judge) in ``docs/fact-check/hackathon/argon/``.
- Fable panel: one Claude Fable 5.1 solo evaluator (no subagents) in
  ``docs/fact-check/hackathon/fable/``.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "docs" / "fact-check" / "hackathon"
ARGON_REVIEW = REVIEW / "argon"
FABLE_REVIEW = REVIEW / "fable"
ROLES = ("critic", "skeptic", "judge")
ARGON_ROLES = ("coordinator", "critic", "skeptic", "judge")
FABLE_ROLES = ("evaluator",)
IDS = {f"WIN-{i:02d}" for i in range(1, 11)}
DIMENSIONS = ("problem_fit", "technical_clarity", "demo_value", "distinctiveness", "design_value", "student_fit")
CONFIDENCE_SCALE = "Ordinal 1–5 certainty in each recommendation, including opposition; not winning probability."
ASSUMPTIONS = (
    "Assumed team of 3–4 experts combining energy/grid and web/data skills; 30 hours; public/synthetic data. "
    "Unknown hackathon data is a possible bonus. No hardware or privileged telemetry; existing-work eligibility unconfirmed."
)


def _load_reviewers(directory: Path, roles: tuple[str, ...]) -> list[dict]:
    """Fail closed on missing/incomplete final ballots; never invent a vote."""
    reviewers = []
    for role in roles:
        path = directory / f"{role}-final.json"
        raw = path.read_bytes()
        reviewer = json.loads(raw)
        ballots = reviewer["ballots"]
        if reviewer["reviewer"] != role or len(ballots) != 10 or {b["id"] for b in ballots} != IDS:
            raise ValueError(f"Invalid reviewer/idea coverage: {role}")
        if {b["rank"] for b in ballots} != set(range(1, 11)):
            raise ValueError(f"Ranks must be a complete permutation: {role}")
        for ballot in ballots:
            if ballot["vote"] not in {"support", "conditional", "oppose"}:
                raise ValueError(f"Unknown vote: {role}/{ballot['id']}")
            values = [ballot[k] for k in ("confidence", "evidence_readiness", "build_feasibility")]
            values += [ballot["assessments"][k] for k in DIMENSIONS]
            if any(type(v) is not int or not 1 <= v <= 5 for v in values):
                raise ValueError(f"Non-ordinal assessment: {role}/{ballot['id']}")
            for key in ("reason", "blocker", "vote_change_test"):
                if not ballot.get(key):
                    raise ValueError(f"Missing {key}: {role}/{ballot['id']}")
        reviewer["source"] = path.relative_to(ROOT).as_posix()
        reviewer["sha256"] = hashlib.sha256(raw).hexdigest()
        reviewers.append(reviewer)
    return reviewers


def _aggregate_ideas(reviewers: list[dict]) -> list[dict]:
    """Predeclared simple rank aggregation; confidence never weights a vote."""
    ideas = []
    for idea_id in sorted(IDS):
        ballots = [dict(next(b for b in r["ballots"] if b["id"] == idea_id), reviewer=r["reviewer"]) for r in reviewers]
        counts = {v: sum(b["vote"] == v for b in ballots) for v in ("support", "conditional", "oppose")}
        confidence = [b["confidence"] for b in ballots]
        ideas.append({
            "id": idea_id, "rank_sum": sum(b["rank"] for b in ballots), "votes": counts,
            "confidence": {"median": median(confidence), "min": min(confidence), "max": max(confidence)},
            "evidence_readiness": median(b["evidence_readiness"] for b in ballots),
            "build_feasibility": median(b["build_feasibility"] for b in ballots),
            "assessments": {k: median(b["assessments"][k] for b in ballots) for k in DIMENSIONS},
            "ballots": ballots,
        })
    ideas.sort(key=lambda i: (i["rank_sum"], -i["votes"]["support"], i["id"]))
    for position, idea in enumerate(ideas, 1):
        idea["group_rank"] = position
    return ideas


def build_review_payload() -> dict:
    """Astra panel: three preserved final ballots, unchanged aggregate."""
    reviewers = _load_reviewers(REVIEW, ROLES)
    ideas = _aggregate_ideas(reviewers)
    return {
        "review_date": "2026-10-30", "reviewers": reviewers, "ideas": ideas,
        "top_pick": ideas[0]["id"],
        "method": "Sum of three unique ranks, lowest first; ties: more support votes, then ID. No confidence weighting.",
        "confidence_scale": CONFIDENCE_SCALE,
        "assessment_scale": "Median subjective 1–5 assessment × 20 for the optional preference index; not official jury scores.",
        "assumptions": ASSUMPTIONS,
        "limitations": "Three instances of the same model family, not independent human experts or empirical validation. Initial general-team votes were blind; final expert-team votes followed user clarification and cross-challenge. Votes apply only to REVIEW_BRIEF bounded MVPs.",
        "report": "docs/fact-check/hackathon/FINAL_REPORT.md",
    }


def build_fable_review_payload(astra: dict | None = None) -> dict:
    """Fable panel: one preserved solo final ballot, aggregated separately with the same rule."""
    reviewers = _load_reviewers(FABLE_REVIEW, FABLE_ROLES)
    initial_path = FABLE_REVIEW / "evaluator-initial.json"
    initial_raw = initial_path.read_bytes()
    initial = json.loads(initial_raw)
    if len(initial["ballots"]) != 10 or {b["id"] for b in initial["ballots"]} != IDS:
        raise ValueError("Fable initial ballot must cover all ten ideas")
    initial_sha = hashlib.sha256(initial_raw).hexdigest()
    recorded = reviewers[0].get("initial_ballot", {}).get("sha256")
    if recorded != initial_sha:
        raise ValueError("Fable final ballot does not reference the frozen initial ballot")
    ideas = _aggregate_ideas(reviewers)
    astra = astra or build_review_payload()
    astra_by_id = {i["id"]: i for i in astra["ideas"]}
    comparison = []
    for idea in ideas:
        ref = astra_by_id[idea["id"]]
        ballot = idea["ballots"][0]
        comparison.append({
            "id": idea["id"], "fable_rank": idea["group_rank"], "fable_vote": ballot["vote"],
            "fable_confidence": ballot["confidence"], "initial_fable_vote": ballot.get("initial_vote"),
            "initial_fable_rank": ballot.get("initial_rank"), "astra_group_rank": ref["group_rank"],
            "astra_votes": ref["votes"], "rank_difference": idea["group_rank"] - ref["group_rank"],
            "same_vote_as_all_astra": ref["votes"].get(ballot["vote"], 0) == len(ref["ballots"]),
        })
    return {
        "panel": "fable", "label": "Fable panel", "reviewer_count": 1,
        "review_date": "2026-10-30", "reviewers": reviewers, "ideas": ideas,
        "top_pick": ideas[0]["id"],
        "model": reviewers[0]["model"],
        "model_configuration": reviewers[0]["model_configuration"],
        "method": "Same rank-sum rule as the Astra panel, applied within the Fable panel only: sum of unique ranks, lowest first; ties: more support votes, then ID. With one reviewer the sum equals that reviewer's rank. No confidence weighting. Never pooled with the Astra panel.",
        "confidence_scale": CONFIDENCE_SCALE,
        "assessment_scale": "Fable 1–5 assessments are shown per idea only; the optional preference index stays derived from the Astra panel medians.",
        "assumptions": ASSUMPTIONS,
        "limitations": "One instance of Claude Fable 5.1 working solo (no subagents), not an independent human expert or empirical validation. The initial ballot was frozen before reading any Astra ballot or score; the final ballot followed a cross-review of the Astra ballots and reports and the Argon coordinator's initial ballot, so it is not a blind vote. Votes apply only to REVIEW_BRIEF bounded MVPs.",
        "initial_ballot": {"source": initial_path.relative_to(ROOT).as_posix(), "sha256": initial_sha},
        "astra_comparison": comparison,
        "astra_reference": {"data": "data/hackathon_review_votes.json", "top_pick": astra["top_pick"], "reviewer_count": len(astra["reviewers"])},
        "report": "docs/fact-check/hackathon/fable/PANEL_REPORT.md",
    }


def _clean_num(val: int | float) -> int | float:
    return int(val) if isinstance(val, float) and val.is_integer() else val


def build_argon_review_payload(astra: dict | None = None) -> dict:
    """Argon panel: four preserved High-reasoning final ballots, aggregated separately with the same rule."""
    reviewers = _load_reviewers(ARGON_REVIEW, ARGON_ROLES)
    initial_ballots = []
    for reviewer in reviewers:
        role = reviewer["reviewer"]
        initial_path = ARGON_REVIEW / f"{role}-initial.json"
        initial_raw = initial_path.read_bytes()
        initial = json.loads(initial_raw)
        if initial.get("reviewer") != role or "initial" not in initial.get("ballot_stage", ""):
            raise ValueError(f"Invalid Argon initial ballot metadata: {role}")
        if len(initial["ballots"]) != 10 or {b["id"] for b in initial["ballots"]} != IDS:
            raise ValueError(f"Argon initial ballot must cover all ten ideas: {role}")
        if {b["rank"] for b in initial["ballots"]} != set(range(1, 11)):
            raise ValueError(f"Argon initial ranks must be a complete permutation: {role}")
        init_by_id = {b["id"]: b for b in initial["ballots"]}
        for ballot in reviewer["ballots"]:
            ref_init = init_by_id[ballot["id"]]
            if ballot.get("initial_vote") != ref_init["vote"] or ballot.get("initial_rank") != ref_init["rank"]:
                raise ValueError(f"Argon final ballot initial parity mismatch: {role}/{ballot['id']}")
        initial_ballots.append({
            "reviewer": role,
            "source": initial_path.relative_to(ROOT).as_posix(),
            "sha256": hashlib.sha256(initial_raw).hexdigest(),
        })

    ideas = _aggregate_ideas(reviewers)
    for idea in ideas:
        idea["confidence"]["median"] = _clean_num(idea["confidence"]["median"])
        idea["evidence_readiness"] = _clean_num(idea["evidence_readiness"])
        idea["build_feasibility"] = _clean_num(idea["build_feasibility"])
        idea["assessments"] = {k: _clean_num(v) for k, v in idea["assessments"].items()}

    astra = astra or build_review_payload()
    astra_by_id = {i["id"]: i for i in astra["ideas"]}
    comparison = []
    for idea in ideas:
        ref = astra_by_id[idea["id"]]
        comparison.append({
            "id": idea["id"],
            "argon_group_rank": idea["group_rank"],
            "argon_rank_sum": idea["rank_sum"],
            "argon_votes": idea["votes"],
            "argon_confidence": idea["confidence"],
            "astra_group_rank": ref["group_rank"],
            "astra_rank_sum": ref["rank_sum"],
            "astra_votes": ref["votes"],
            "rank_difference": idea["group_rank"] - ref["group_rank"],
        })
    return {
        "panel": "argon",
        "label": "Argon panel",
        "reviewer_count": 4,
        "review_date": "2026-10-30",
        "reviewers": reviewers,
        "ideas": ideas,
        "top_pick": ideas[0]["id"],
        "model": "antigravity-argon",
        "model_configuration": "Antigravity Argon (EFFORT LEVEL: 1.00 / High reasoning): 1 independent evaluator/coordinator + 3 Argon High subagents (critic, skeptic, judge)",
        "method": "Same rank-sum rule as the Astra panel, applied within the Argon panel only: sum of four unique ranks, lowest first; ties: more support votes, then ID. No confidence weighting. Never pooled with the Astra or Fable panels.",
        "confidence_scale": CONFIDENCE_SCALE,
        "assessment_scale": "Argon 1–5 median assessments are shown per idea only; the optional preference index stays derived from the Astra panel medians.",
        "assumptions": ASSUMPTIONS,
        "limitations": "Four instances of Antigravity Argon (High reasoning: coordinator plus critic, skeptic and judge subagents), not independent human experts or empirical validation. Initial ballots were frozen before reading any Astra score, Astra ballot/report or peer Argon ballot; final ballots followed adversarial cross-review and primary-source verification, so they are not blind votes. Votes apply only to REVIEW_BRIEF bounded MVPs.",
        "initial_ballots": initial_ballots,
        "astra_comparison": comparison,
        "astra_reference": {"data": "data/hackathon_review_votes.json", "top_pick": astra["top_pick"], "reviewer_count": len(astra["reviewers"])},
        "report": "docs/fact-check/hackathon/argon/FINAL_REPORT.md",
    }


def attach_review(payload: dict) -> dict:
    result = deepcopy(payload)
    review = build_review_payload()
    argon = build_argon_review_payload(review)
    fable = build_fable_review_payload(review)
    summaries = {i["id"]: i for i in review["ideas"]}
    argon_summaries = {i["id"]: i for i in argon["ideas"]}
    fable_summaries = {i["id"]: i for i in fable["ideas"]}
    for idea in result["winning_ideas"]:
        summary = summaries[idea["id"]]
        idea["review"] = summary
        assess = summary["assessments"]
        idea["scores"] = {
            "knelpunt": assess["problem_fit"] * 20,
            "architecture": assess["technical_clarity"] * 20,
            "impact": assess["demo_value"] * 20,
            "mvp_30h": summary["build_feasibility"] * 20,
            "blue_ocean": assess["distinctiveness"] * 20,
            "design_ux": assess["design_value"] * 20,
            "student_fit": assess["student_fit"] * 20,
        }
        idea["review_argon"] = argon_summaries[idea["id"]]
        idea["review_fable"] = fable_summaries[idea["id"]]
    result["review_meta"] = {k: v for k, v in review.items() if k not in {"ideas", "reviewers"}}
    result["review_panels"] = {
        "astra": {
            "label": "Astra panel", "reviewer_count": 3, "model": "gpt-6-astra",
            "reviewers": list(ROLES), "top_pick": review["top_pick"], "method": review["method"],
            "data": "data/hackathon_review_votes.json", "report": review["report"],
        },
        "argon": {k: v for k, v in argon.items() if k not in {"ideas", "reviewers", "astra_comparison"}} | {
            "reviewers": list(ARGON_ROLES), "data": "data/hackathon_review_votes_argon.json",
        },
        "fable": {k: v for k, v in fable.items() if k not in {"ideas", "reviewers", "astra_comparison"}} | {
            "reviewers": list(FABLE_ROLES), "data": "data/hackathon_review_votes_fable.json",
        },
        "pooling": "Panels are aggregated separately; ballots are never pooled into one overall winner.",
    }
    (ROOT / "data" / "hackathon_review_votes.json").write_text(json.dumps(review, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "data" / "hackathon_review_votes_argon.json").write_text(json.dumps(argon, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "data" / "hackathon_review_votes_fable.json").write_text(json.dumps(fable, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return result
