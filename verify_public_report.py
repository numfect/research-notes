"""Validate the public aggregate report (not the proprietary NUMFECT engine).
Run with Python 3, no dependencies: python verify_public_report.py
"""
import json
from datetime import datetime
from decimal import Decimal as D
from pathlib import Path
import unittest

R=json.loads(Path(__file__).with_name('research-evidence-20261223.json').read_text(encoding='utf-8'))

class PublicReportChecks(unittest.TestCase):
    def test_block_partition(self):
        d=R['market']; self.assertEqual(sum(d[k] for k in ('complete','partial','no_data','pending')),d['planned_blocks'])
        self.assertEqual(d['complete']+d['partial']+d['no_data'],2206)
        self.assertEqual(round(100*2206/d['planned_blocks'],2),49.62)
    def test_record_ceiling(self):
        d=R['market']; self.assertGreater(d['candles'],0); self.assertLessEqual(d['candles'],d['active_pairs']*365*24)
    def test_monotonic_observations(self):
        d=R['market']; o=d['observations'];self.assertEqual(o[-1]['saved_candles'],d['candles'])
        self.assertEqual(o[-1]['processed_blocks'],d['planned_blocks']-d['pending'])
        for a,b in zip(o,o[1:]):
            self.assertLess(datetime.fromisoformat(a['cet']),datetime.fromisoformat(b['cet']))
            self.assertLessEqual(a['saved_candles'],b['saved_candles']); self.assertLessEqual(a['processed_blocks'],b['processed_blocks'])
    def test_paper_accounting(self):
        d=R['paper'];self.assertEqual(d['settled']+d['pending'],d['decisions']);self.assertEqual(d['orders_sent'],0)
    def test_latency_criterion(self):
        d=R['feed']; self.assertEqual(d['planned_eligible'],d['on_time']);self.assertEqual(d['missing'],0)
        self.assertLessEqual(d['p95_seconds'],d['timing_threshold_seconds']);self.assertEqual(d['controlled_restart'],'not_performed')
    def test_selected_suite_scope(self):
        d=R['lab'];self.assertEqual(d['selected_tests'],d['passed']);self.assertEqual(d['independent_review'],'pending')
    def test_replay_cost_arithmetic(self):
        for row in R['research']['replay_cases']:
            with self.subTest(scope=row['scope'],variant=row['variant']):
                for b in (10,20):
                    predicted=D(row['gross_pln'])-D(row['entries'])*D(50)*D(b)/D(10000)
                    self.assertLessEqual(abs(predicted-D(row[f'net_{b}bps_pln'])),D('0.01'))
    def test_synthetic_accounting(self):
        e=R['examples'];self.assertTrue(e['synthetic'])
        for j,b in enumerate(e['round_trip_bps']):
            cost=D(e['notional_pln'])*D(b)/D(10000)
            self.assertEqual(D(str(e['up'][j])),D('.5')-cost)
            self.assertEqual(D(str(e['down'][j])),-D('.5')-cost)
            self.assertEqual(e['wait'][j],0)
    def test_no_edge_claim(self):
        self.assertEqual(R['research']['status'],'edge_not_confirmed')

if __name__=='__main__':unittest.main(verbosity=2)
