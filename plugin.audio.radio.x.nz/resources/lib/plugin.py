import codecs
import os

from slyguy import plugin
from slyguy.constants import ADDON_PATH, QUALITY_DISABLED

from .language import _
from .streams import get_stream_url


RADIO_X = {
    'radio-x': {
        'name': 'Radio X',
        'description': 'Just great rock minus the bullshit with your favourite radio host DJ Quaife',
        'logo': os.path.join(ADDON_PATH, 'resources', 'art', 'radio-x-quafie.jpg'),
        'headers': {'user-agent': 'Kodi Radio X NZ'},
        'mjh_master': (
            'https://playerservices.streamtheworld.com/'
            'api/livestream-redirect/SAM02AAC65'
        ),
    },
}


@plugin.route('')
def home(**kwargs):
    return _stations()


@plugin.route()
def stations(**kwargs):
    return _stations()


def _stations():
    folder = plugin.Folder(_.STATIONS)

    channels = get_channels()
    for slug in sorted(channels, key=lambda k: channels[k]['name']):
        channel = channels[slug]

        folder.add_item(
            label = channel['name'],
            path = plugin.url_for(play, slug=slug, _is_live=True),
            info = {'plot': channel.get('description')},
            art = {'thumb': channel.get('logo'), 'fanart': channel.get('fanart')},
            playable = True,
        )

    return folder


@plugin.route()
def play(slug, **kwargs):
    channel = get_channels()[slug]

    item = plugin.Item(
        label = channel['name'],
        path = get_stream_url(slug, channel),
        headers = channel['headers'],
        info = {'plot': channel.get('description')},
        art = {'thumb': channel.get('logo'), 'fanart': channel.get('fanart')},
        quality = QUALITY_DISABLED,
    )

    return item


def get_channels():
    return RADIO_X

@plugin.route()
@plugin.merge()
def playlist(output, **kwargs):
    channels = get_channels()

    with codecs.open(output, 'w', encoding='utf8') as f:
        f.write(u'#EXTM3U\n')

        for slug in sorted(channels, key=lambda k: channels[k]['name']):
            channel = channels[slug]

            f.write(u'#EXTINF:-1 tvg-id="{id}" tvg-chno="{chno}" tvg-logo="{logo}" radio="true",{name}\n{path}\n'.format(
                id=slug, logo=channel.get('logo', ''), name=channel['name'], chno=channel.get('chno', ''),
                    path=plugin.url_for(play, slug=slug, _is_live=True)))
