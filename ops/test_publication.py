"""Offline publication transactions using real bare Git and simulated Pages."""
import contextlib
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import publication as pub


class Transactions(unittest.TestCase):
    def setUp(self):
        stack = self.enterContext(contextlib.ExitStack())
        root = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        stack.enter_context(contextlib.chdir(root))
        stack.enter_context(patch.dict(os.environ, ATLAS_BUDGET_UNTIL='2099-01-01', GITHUB_RUN_ID='1',
                         GITHUB_RUN_ATTEMPT='1', CLOUDFLARE_API_TOKEN='test', CLOUDFLARE_ACCOUNT_ID='0'*32))
        self.repo = root / 'remote.git'
        pub.git('init', '--bare', '-q', str(self.repo))
        pub.git('init', '-q', '-b', 'main')
        pub.git('config', 'user.name', 'Local test')
        pub.git('config', 'user.email', 'test@example.invalid')
        pub.git('remote', 'add', 'origin', str(self.repo))
        pub.git('commit', '-q', '--allow-empty', '-m', 'old')
        self.old = pub.git('rev-parse', 'HEAD')
        pub.git('push', '-q', 'origin', 'main', self.old + ':' + pub.LIVE)
        self.base = self.old
        self.payload = root / 'payload'
        self.payload.mkdir()
        self.current = ('old-id', self.old, '')
        self.uploads = 0
        self.rollbacks = 0
        self.corrupt = False
        self.other = False
        stack.enter_context(patch.object(pub, 'active', side_effect=lambda: self.current))
        stack.enter_context(patch.object(pub, 'manifest', return_value={'index.html': 'test', pub.PROOF: 'proof'}))
        stack.enter_context(patch.object(pub, 'anchors', return_value=['proof']))
        stack.enter_context(patch.object(pub, 'verify', side_effect=self.check))
        stack.enter_context(patch.object(pub.time, 'sleep'))
        stack.enter_context(patch.object(pub, 'api', side_effect=self.api))
        # Patch just wrangler. Git still executes against the temporary bare repository.
        original = pub.subprocess.run
        def run(args, **kw):
            if args[0] != 'wrangler':
                return original(args, **kw)
            self.uploads += 1
            self.assertNotIn('GH_TOKEN', kw['env'])
            self.current = ('new-id', self.target, 'foreign' if self.other else 'atlas-1-1')
            return pub.subprocess.CompletedProcess(args, 1)
        stack.enter_context(patch.object(pub.subprocess, 'run', side_effect=run))

    def check(self, files):
        if self.corrupt:
            raise ValueError('bad public bytes')

    def api(self, path, method):
        self.assertEqual((path, method), ('/deployments/old-id/rollback', 'POST'))
        self.rollbacks += 1
        self.current = ('old-id', self.old, '')

    def commit(self, file):
        p = Path(file)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(file)
        pub.git('add', file)
        pub.git('commit', '-qm', file)
        return pub.git('rev-parse', 'HEAD')

    def prepare_data(self, file='data/ruian.json'):
        self.target = self.commit(file)
        pub.git('bundle', 'create', str(self.payload/'candidate.bundle'), 'HEAD', '^'+self.base)
        pub.git('checkout', '-q', '--detach', self.base)

    def managed(self):
        self.base = self.target = self.commit('tools/app.py')
        pub.git('push', '-q', 'origin', 'main')

    def publish(self, mode='data'):
        pub.publish(self.payload, mode, self.base, self.target)

    def test_data_and_ambiguous_cli_exit(self):
        self.prepare_data()
        self.publish()
        self.assertEqual([pub.remote(pub.LIVE), pub.remote(pub.MAIN), pub.remote(pub.PENDING)],
                         [self.target, self.target, ''])
        self.assertEqual(self.uploads, 1)
        self.assertEqual(pub.remote(pub.budget()), self.target)

    def test_managed(self):
        self.managed()
        self.publish('release')
        self.assertEqual(pub.remote(pub.LIVE), self.target)

    def test_bad_publication_rolls_back_once_and_blocks_retry(self):
        self.prepare_data()
        self.corrupt = True
        with self.assertRaises(RuntimeError):
            self.publish()
        with self.assertRaises(ValueError):
            self.publish()
        self.assertEqual((self.uploads, self.rollbacks), (1, 1))
        self.assertEqual(pub.remote(pub.PENDING), self.target)
        self.assertEqual(pub.remote(pub.MAIN), self.old)

    def test_foreign_release_is_never_rolled_back(self):
        self.prepare_data()
        self.other = True
        with self.assertRaises(RuntimeError):
            self.publish()
        self.assertEqual(self.rollbacks, 0)

    def test_unpublished_editorial_change(self):
        self.managed()
        self.prepare_data()
        with self.assertRaisesRegex(ValueError, 'Unreleased'):
            self.publish()
        self.assertEqual(self.uploads, 0)

    def test_outside_data_scope(self):
        self.prepare_data('data/evidence/history.json')
        with self.assertRaisesRegex(ValueError, 'scope'):
            self.publish()
        self.assertFalse(pub.remote(pub.PENDING))

    def test_missing_live(self):
        self.prepare_data()
        pub.git('push', '-q', 'origin', ':'+pub.LIVE)
        with self.assertRaisesRegex(ValueError, 'first release'):
            self.publish()

    def test_expired_budget(self):
        self.managed()
        os.environ['ATLAS_BUDGET_UNTIL'] = '2000-01-01'
        with self.assertRaisesRegex(ValueError, 'expired'):
            self.publish('release')
        self.assertEqual(self.uploads, 0)

    def test_consumed_month(self):
        self.managed()
        pub.git('push', '-q', 'origin', self.old + ':' + pub.budget())
        with self.assertRaisesRegex(ValueError, 'monthly'):
            self.publish('release')
        self.assertEqual(self.uploads, 0)

    def test_release_rejects_different_sha(self):
        self.managed()
        self.target = self.old
        with self.assertRaisesRegex(ValueError, 'approved main SHA'):
            self.publish('release')
        self.assertEqual(self.uploads, 0)

    def test_drift(self):
        self.prepare_data()
        self.current = ('another-id', '1'*40, '')
        with self.assertRaisesRegex(ValueError, 'disagree'):
            self.publish()
        self.assertEqual(self.uploads, 0)

    def test_pending_blocks_both_modes(self):
        self.managed()
        pub.git('push', '-q', 'origin', self.old + ':' + pub.PENDING)
        for mode in ('data', 'release'):
            with self.assertRaisesRegex(ValueError, 'Pending'):
                self.publish(mode)
        self.assertEqual(self.uploads, 0)
