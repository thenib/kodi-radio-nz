import importlib.util
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET


PROJECT_DIR = Path(__file__).parents[1]
ADDON_DIR = PROJECT_DIR / 'plugin.audio.radio.x.nz'


class FakeListItem:
    def __init__(self, label=None, path=None):
        self.label = label
        self.path = path
        self.info = {}
        self.art = {}
        self.properties = {}

    def setInfo(self, kind, info):
        self.info[kind] = info

    def setArt(self, art):
        self.art.update(art)

    def setProperty(self, key, value):
        self.properties[key] = value


class AddonTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.xbmcgui = types.SimpleNamespace(ListItem=FakeListItem)
        self.xbmcplugin = types.SimpleNamespace(
            addDirectoryItem=lambda *args, **kwargs: self.calls.append(('add', args, kwargs)),
            setContent=lambda *args: self.calls.append(('content', args)),
            endOfDirectory=lambda *args: self.calls.append(('end', args)),
            setResolvedUrl=lambda *args: self.calls.append(('resolve', args)),
        )

        with (
            patch.dict(sys.modules, {'xbmcgui': self.xbmcgui, 'xbmcplugin': self.xbmcplugin}),
            patch.object(sys, 'path', [str(ADDON_DIR)] + sys.path),
        ):
            spec = importlib.util.spec_from_file_location('radio_x_default', ADDON_DIR / 'default.py')
            self.module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(self.module)

    def test_addon_has_no_slyguy_dependency(self):
        root = ET.parse(ADDON_DIR / 'addon.xml').getroot()
        dependencies = [node.attrib['addon'] for node in root.findall('./requires/import')]
        self.assertEqual(['xbmc.python'], dependencies)

    def test_source_page_uses_raw_github_installer(self):
        source_page = (PROJECT_DIR / 'site-index.html').read_text(encoding='utf-8')
        expected_url = (
            'https://raw.githubusercontent.com/thenib/kodi-radio-nz/'
            'main/docs/repository.thenib.kodi.radio.nz.zip'
        )
        self.assertIn('href="{}"'.format(expected_url), source_page)

    def test_home_lists_one_playable_station(self):
        self.module.main(['plugin://plugin.audio.radio.x.nz/', '7', ''])

        add_call = next(call for call in self.calls if call[0] == 'add')
        item = add_call[1][2]
        self.assertEqual('Radio X', item.label)
        self.assertEqual('true', item.properties['IsPlayable'])
        self.assertIn('action=play', add_call[1][1])

    def test_play_resolves_remote_stream(self):
        with patch.object(self.module, 'get_stream_url', return_value='https://example.test/live'):
            self.module.main(['plugin://plugin.audio.radio.x.nz/', '8', '?action=play&slug=radio-x'])

        resolve_call = next(call for call in self.calls if call[0] == 'resolve')
        self.assertTrue(resolve_call[1][1])
        self.assertEqual('https://example.test/live', resolve_call[1][2].path)


if __name__ == '__main__':
    unittest.main()
