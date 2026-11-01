"""Regression checks for review provenance and unresolved event requirements."""
import hashlib
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from hackathon_review import (
    build_argon_review_payload,
    build_fable_review_payload,
    build_review_payload,
)
from powerup_drenthe_assets import EVENT_METADATA, CHALLENGE_TRACKS, TIMETABLE_SLOTS


class HackathonReviewTests(unittest.TestCase):
    def test_ballot_provenance_and_independent_counts(self):
        review = build_review_payload()
        self.assertEqual({r['reviewer'] for r in review['reviewers']}, {'critic', 'skeptic', 'judge'})
        for reviewer in review['reviewers']:
            self.assertEqual(reviewer['sha256'], hashlib.sha256((ROOT / reviewer['source']).read_bytes()).hexdigest())
            initial = ROOT / 'docs/fact-check/hackathon' / (reviewer['reviewer'] + '-initial.json')
            self.assertEqual(len(json.loads(initial.read_text(encoding='utf-8'))['ballots']), 10)
        for idea in review['ideas']:
            for vote in ('support', 'conditional', 'oppose'):
                self.assertEqual(idea['votes'][vote], sum(b['vote'] == vote for b in idea['ballots']))
            self.assertEqual(sum(idea['votes'].values()), 3)
            self.assertEqual(idea['rank_sum'], sum(b['rank'] for b in idea['ballots']))

    def test_generated_assessments_are_reproducible_not_legacy_odds(self):
        payload = json.loads((ROOT / 'data/powerup_winning_ideas.json').read_text(encoding='utf-8'))
        review = build_review_payload()
        expected = {i['id']: i for i in review['ideas']}
        for idea in payload['winning_ideas']:
            self.assertEqual(idea['review'], expected[idea['id']])
            self.assertIsNone(idea['metrics']['bc_ratio'])
            for key, source in [('knelpunt', 'problem_fit'), ('architecture', 'technical_clarity'), ('impact', 'demo_value'), ('blue_ocean', 'distinctiveness'), ('design_ux', 'design_value'), ('student_fit', 'student_fit')]:
                self.assertEqual(idea['scores'][key], expected[idea['id']]['assessments'][source] * 20)
            self.assertEqual(idea['scores']['mvp_30h'], expected[idea['id']]['build_feasibility'] * 20)
        self.assertEqual(payload['review_meta']['top_pick'], review['ideas'][0]['id'])

    def test_fable_panel_is_separate_and_provenanced(self):
        astra = build_review_payload()
        fable = build_fable_review_payload(astra)
        self.assertEqual([r['reviewer'] for r in fable['reviewers']], ['evaluator'])
        self.assertEqual(fable['reviewer_count'], 1)
        self.assertEqual(fable['model'], 'claude-fable-5-1')
        reviewer = fable['reviewers'][0]
        self.assertEqual(reviewer['sha256'], hashlib.sha256((ROOT / reviewer['source']).read_bytes()).hexdigest())
        initial_path = ROOT / fable['initial_ballot']['source']
        self.assertEqual(fable['initial_ballot']['sha256'], hashlib.sha256(initial_path.read_bytes()).hexdigest())
        initial = json.loads(initial_path.read_text(encoding='utf-8'))
        self.assertEqual(initial['ballot_stage'], 'independent_initial_frozen')
        self.assertEqual(len(initial['ballots']), 10)
        initial_by_id = {b['id']: b for b in initial['ballots']}
        for idea in fable['ideas']:
            self.assertEqual(sum(idea['votes'].values()), 1)
            self.assertEqual(idea['rank_sum'], idea['ballots'][0]['rank'])
            self.assertEqual(idea['group_rank'], idea['rank_sum'])
            self.assertEqual(idea['ballots'][0]['initial_vote'], initial_by_id[idea['id']]['vote'])
            self.assertEqual(idea['ballots'][0]['initial_rank'], initial_by_id[idea['id']]['rank'])
        self.assertEqual({c['id'] for c in fable['astra_comparison']}, {i['id'] for i in astra['ideas']})
        # Astra aggregate stays three ballots per idea and carries no Fable data.
        self.assertEqual({r['reviewer'] for r in astra['reviewers']}, {'critic', 'skeptic', 'judge'})
        self.assertFalse(any('fable' in key for key in astra))
        for idea in astra['ideas']:
            self.assertEqual(len(idea['ballots']), 3)
        written = json.loads((ROOT / 'data/hackathon_review_votes_fable.json').read_text(encoding='utf-8'))
        self.assertEqual(written, fable)
        payload = json.loads((ROOT / 'data/powerup_winning_ideas.json').read_text(encoding='utf-8'))
        self.assertEqual(payload['review_panels']['astra']['reviewer_count'], 3)
        self.assertEqual(payload['review_panels']['fable']['reviewer_count'], 1)
        self.assertEqual(payload['review_panels']['fable']['top_pick'], fable['ideas'][0]['id'])
        expected = {i['id']: i for i in fable['ideas']}
        for idea in payload['winning_ideas']:
            self.assertEqual(idea['review_fable'], expected[idea['id']])
            self.assertEqual(len(idea['review']['ballots']), 3)

    def test_argon_panel_is_separate_four_reviewer_and_provenanced(self):
        astra = build_review_payload()
        argon = build_argon_review_payload(astra)
        self.assertEqual([r['reviewer'] for r in argon['reviewers']], ['coordinator', 'critic', 'skeptic', 'judge'])
        self.assertEqual(argon['reviewer_count'], 4)
        self.assertEqual(argon['model'], 'antigravity-argon')
        self.assertEqual(argon['top_pick'], 'WIN-03')
        self.assertEqual(len(argon['initial_ballots']), 4)

        init_by_role = {}
        for item in argon['initial_ballots']:
            init_path = ROOT / item['source']
            self.assertEqual(item['sha256'], hashlib.sha256(init_path.read_bytes()).hexdigest())
            init_doc = json.loads(init_path.read_text(encoding='utf-8'))
            self.assertIn('initial', init_doc['ballot_stage'])
            self.assertEqual(len(init_doc['ballots']), 10)
            init_by_role[item['reviewer']] = {b['id']: b for b in init_doc['ballots']}

        for reviewer in argon['reviewers']:
            self.assertEqual(reviewer['sha256'], hashlib.sha256((ROOT / reviewer['source']).read_bytes()).hexdigest())

        prev_key = None
        for idx, idea in enumerate(argon['ideas'], 1):
            self.assertEqual(idea['group_rank'], idx)
            self.assertEqual(len(idea['ballots']), 4)
            self.assertEqual(sum(idea['votes'].values()), 4)
            self.assertEqual(idea['rank_sum'], sum(b['rank'] for b in idea['ballots']))
            order_key = (idea['rank_sum'], -idea['votes']['support'], idea['id'])
            if prev_key is not None:
                self.assertGreater(order_key, prev_key)
            prev_key = order_key
            for ballot in idea['ballots']:
                ref_init = init_by_role[ballot['reviewer']][idea['id']]
                self.assertEqual(ballot['initial_vote'], ref_init['vote'])
                self.assertEqual(ballot['initial_rank'], ref_init['rank'])

        self.assertEqual({c['id'] for c in argon['astra_comparison']}, {i['id'] for i in astra['ideas']})
        self.assertFalse(any('argon' in key for key in astra))

        written = json.loads((ROOT / 'data/hackathon_review_votes_argon.json').read_text(encoding='utf-8'))
        self.assertEqual(written, argon)
        payload = json.loads((ROOT / 'data/powerup_winning_ideas.json').read_text(encoding='utf-8'))
        self.assertEqual(payload['review_panels']['astra']['reviewer_count'], 3)
        self.assertEqual(payload['review_panels']['argon']['reviewer_count'], 4)
        self.assertEqual(payload['review_panels']['argon']['top_pick'], argon['ideas'][0]['id'])
        self.assertEqual(payload['review_panels']['fable']['reviewer_count'], 1)
        expected = {i['id']: i for i in argon['ideas']}
        for idea in payload['winning_ideas']:
            self.assertEqual(idea['review_argon'], expected[idea['id']])
            self.assertEqual(len(idea['review']['ballots']), 3)

    def test_unverified_requirements_stay_unknown(self):
        for key in ('start_iso', 'deadline_iso', 'finale_iso', 'weighted_repo_coverage_pct'):
            self.assertIsNone(EVENT_METADATA[key], key)
        self.assertEqual(len(TIMETABLE_SLOTS), 3)
        self.assertFalse(any(slot['mandatory'] for slot in TIMETABLE_SLOTS))
        for track in CHALLENGE_TRACKS:
            self.assertIsNone(track['coverage_pct'])
            self.assertTrue(all(value is None for value in track['criteria_scores'].values()))


if __name__ == '__main__':
    unittest.main()
