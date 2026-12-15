"""YouTube test gate for Proton exits (proton.py + deploy/proton-yt.py's rotation file)."""
import json
import os
import tempfile
import time
import unittest

import proton


class ProtonYoutubeGate(unittest.TestCase):
    def setUp(self):
        self.saved = (proton.ROTATION_FILE, list(proton.EXITS), dict(proton.PLATFORM_EXITS), set(proton.PLATFORMS))
        self.dir = tempfile.mkdtemp()
        proton.ROTATION_FILE = os.path.join(self.dir, 'rotation.json')
        proton.EXITS = ['socks5://127.0.0.1:40201', 'socks5://127.0.0.1:40202', 'socks5://127.0.0.1:40203']
        proton.PLATFORM_EXITS = {'youtube': list(proton.EXITS), 'instagram': []}
        proton.PLATFORMS = {'youtube', 'instagram'}
        proton.clear()
        proton._GATE.update(mtime=None, checked=0.0, ok=set())

    def tearDown(self):
        proton.ROTATION_FILE, proton.EXITS, proton.PLATFORM_EXITS, proton.PLATFORMS = self.saved
        proton.clear()
        proton._GATE.update(mtime=None, checked=0.0, ok=set())

    def _rotation(self, ports, tested=None):
        with open(proton.ROTATION_FILE, 'w') as f:
            json.dump({'ok': ports, 'updated': time.time(), 'tested': tested or {}}, f)
        proton._GATE['checked'] = 0.0
        os.utime(proton.ROTATION_FILE, (time.time() + 1, time.time() + 1))

    def test_no_rotation_file_means_no_untested_exit_for_youtube(self):
        self.assertEqual(proton.exits('youtube'), [])
        self.assertEqual(len(proton.exits('instagram')), 3)   # other platforms are not gated

    def test_only_tested_exits_are_used(self):
        self._rotation([40202])
        self.assertEqual(proton.exits('youtube'), ['socks5://127.0.0.1:40202'])

    def test_bot_check_benches_at_once_and_asks_for_a_swap(self):
        self._rotation([40201, 40203])
        proton.bot_checked('socks5://127.0.0.1:40203', 'youtube')
        self.assertEqual(proton.exits('youtube'), ['socks5://127.0.0.1:40201'])
        self.assertTrue(os.path.isfile(os.path.join(self.dir, 'request.40203')))

    def test_other_platform_refusal_asks_nothing(self):
        self._rotation([40201])
        proton.bot_checked('socks5://127.0.0.1:40201', 'instagram')
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'request.40201')))

    def test_rewritten_file_after_bench_brings_exit_back(self):
        self._rotation([40201, 40203])
        proton.bot_checked('socks5://127.0.0.1:40203', 'youtube')
        time.sleep(0.01)
        self._rotation([40201, 40203])   # an unrelated rewrite: still benched
        self.assertEqual(len(proton.exits('youtube')), 1)
        self._rotation([40201, 40203], {'40203': time.time()})   # proton-yt.py tested a replacement server for it
        self.assertEqual(len(proton.exits('youtube')), 2)

    def test_gate_off_without_setting(self):
        proton.ROTATION_FILE = ''
        self.assertEqual(len(proton.exits('youtube')), 3)


if __name__ == '__main__':
    unittest.main()
