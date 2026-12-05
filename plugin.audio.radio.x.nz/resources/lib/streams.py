"""Remote stream corrections for stale entries in the station list."""

import json
from urllib.request import Request, urlopen


OVERRIDES_URL = (
    'https://thenib.github.io/kodi-radio-nz/'
    'stream-overrides.json'
)


STREAM_OVERRIDES = {
    # The old SAM02AAC65_SC mount now returns 403 Invalid Mount.
    'radio-x': (
        'https://playerservices.streamtheworld.com/'
        'api/livestream-redirect/SAM02AAC65'
    ),
}


def get_remote_overrides(timeout=5):
    """Fetch maintained overrides, using bundled values if the host is offline."""
    request = Request(OVERRIDES_URL, headers={'User-Agent': 'Kodi Radio X NZ'})
    try:
        with urlopen(request, timeout=timeout) as response:
            overrides = json.loads(response.read().decode('utf-8'))
            if isinstance(overrides, dict):
                return overrides
    except Exception:
        pass

    return STREAM_OVERRIDES


def get_stream_url(slug, channel):
    """Return a corrected stream URL, falling back to the station data."""
    return get_remote_overrides().get(slug, channel['mjh_master'])
