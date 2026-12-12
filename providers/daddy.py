"""
Provider DaddyLive - Usa il resolver Cloudflare.

Assetto v11.1b:
- Cascade con NTV prima (piu' stabile), poi kaizu, vavoo, daddy.
- Daddy HDM1 resta disponibile come fallback quando edge e' morto.
"""

import logging
from urllib.parse import quote

logger = logging.getLogger(__name__)

WORKER_BASE = "https://resolvers.simone-scorrano-2011.workers.dev"

ID_TO_SLUG = {
    "869": "sky-sport-24", "461": "sky-sport-uno", "870": "sky-sport-calcio",
    "576": "sky-sport-tennis", "462": "sky-sport-arena", "875": "sky-sport-basket",
    "460": "sky-sport-max", "577": "sky-sport-f1", "575": "sky-sport-motogp",
    "574": "sky-sport-golf", "877": "dazn-1", "878": "eurosport-1", "879": "eurosport-2",
    "871": "sky-calcio-251", "872": "sky-calcio-252", "873": "sky-calcio-253",
    "860": "sky-cinema-uno", "861": "sky-cinema-action", "862": "sky-cinema-comedy",
    "859": "sky-cinema-collection", "864": "sky-cinema-romance", "865": "sky-cinema-family",
    "867": "sky-cinema-drama", "868": "sky-cinema-suspense", "863": "sky-crime",
    "880": "sky-serie", "855": "la7", "882": "rai-sport",
}

def resolve(channel, stream):
    query = str(stream.get("query") or "").strip()
    if not query:
        raise ValueError("DaddyLive: query (ID canale) mancante nello stream")

    slug = stream.get("slug") or ID_TO_SLUG.get(query) or query

    # NTV prima: stabile. Daddy HDM1 solo se gli altri falliscono.
    stable_url = (
        f"{WORKER_BASE}/live?ch={quote(str(slug))}"
        f"&p=ntv,kaizu,vavoo,daddy"
    )

    logger.info("DaddyLive: %s (ID %s -> %s) -> %s", channel.get("name", "Unknown"), query, slug, stable_url)

    return {
        "url": stable_url,
        "provider": "DaddyLive",
        "quality": "HD",
        "headers": {},
        "extra_vlcopts": [
            "network-caching=15000",
            "http-reconnect",
            "http-user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        ],
    }
