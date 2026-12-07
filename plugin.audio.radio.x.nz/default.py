import os
import sys
from urllib.parse import parse_qs, urlencode

import xbmcgui
import xbmcplugin

from resources.lib.streams import get_stream_url


NAME = 'Radio X'
DESCRIPTION = 'Just great rock minus the bullshit with your favourite radio host DJ Quaife'
SLUG = 'radio-x'
FALLBACK_URL = (
    'https://playerservices.streamtheworld.com/'
    'api/livestream-redirect/SAM02AAC65'
)
ADDON_PATH = os.path.dirname(os.path.abspath(__file__))
ART_PATH = os.path.join(ADDON_PATH, 'resources', 'art', 'radio-x-quafie.jpg')
FANART_PATH = os.path.join(ADDON_PATH, 'fanart.jpg')


def _apply_metadata(item):
    item.setInfo('video', {'title': NAME, 'plot': DESCRIPTION})
    item.setArt({'thumb': ART_PATH, 'icon': ART_PATH, 'fanart': FANART_PATH})
    item.setProperty('IsPlayable', 'true')


def show_station(handle, plugin_url):
    item = xbmcgui.ListItem(label=NAME)
    _apply_metadata(item)
    play_url = '{}?{}'.format(plugin_url, urlencode({'action': 'play', 'slug': SLUG}))
    xbmcplugin.addDirectoryItem(handle, play_url, item, isFolder=False)
    xbmcplugin.setContent(handle, 'songs')
    xbmcplugin.endOfDirectory(handle)


def play(handle):
    stream_url = get_stream_url(SLUG, {'mjh_master': FALLBACK_URL})
    item = xbmcgui.ListItem(label=NAME, path=stream_url)
    _apply_metadata(item)
    xbmcplugin.setResolvedUrl(handle, True, item)


def main(argv=None):
    argv = argv or sys.argv
    handle = int(argv[1])
    query = parse_qs(argv[2].lstrip('?')) if len(argv) > 2 else {}

    if query.get('action', [''])[0] == 'play':
        play(handle)
    else:
        show_station(handle, argv[0])


if __name__ == '__main__':
    main()
