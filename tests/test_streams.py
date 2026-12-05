import importlib.util
from io import BytesIO
from pathlib import Path
import unittest
from unittest.mock import patch


MODULE_PATH = (
    Path(__file__).parents[1]
    / 'plugin.audio.radio.x.nz/resources/lib/streams.py'
)
SPEC = importlib.util.spec_from_file_location('streams', MODULE_PATH)
STREAMS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STREAMS)


class StreamUrlTests(unittest.TestCase):
    def test_radio_x_uses_current_mount(self):
        channel = {'mjh_master': 'https://example.invalid/SAM02AAC65_SC'}

        with patch.object(STREAMS, 'get_remote_overrides', return_value=STREAMS.STREAM_OVERRIDES):
            url = STREAMS.get_stream_url('radio-x', channel)

        self.assertTrue(url.endswith('/SAM02AAC65'))
        self.assertNotIn('_SC', url)

    def test_remote_override_can_change_without_addon_update(self):
        response = BytesIO(b'{"radio-x":"https://example.test/new"}')
        response.__enter__ = lambda value: value
        response.__exit__ = lambda *args: None

        with patch.object(STREAMS, 'urlopen', return_value=response):
            overrides = STREAMS.get_remote_overrides()

        self.assertEqual('https://example.test/new', overrides['radio-x'])

    def test_bundled_override_is_used_when_remote_fails(self):
        with patch.object(STREAMS, 'urlopen', side_effect=OSError):
            overrides = STREAMS.get_remote_overrides()

        self.assertEqual(STREAMS.STREAM_OVERRIDES, overrides)


if __name__ == '__main__':
    unittest.main()
