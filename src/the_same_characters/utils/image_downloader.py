from pathlib import Path
from urllib.parse import urlparse

import requests


def download_image(url: str, dest_dir: Path, session: requests.Session | None = None, timeout: int = 12) -> Path:
    session = session or requests.Session()
    dest_dir.mkdir(parents=True, exist_ok=True)

    filename = Path(urlparse(url).path).name or "comment_image.jpg"
    target = dest_dir / filename

    response = session.get(url, timeout=timeout)
    response.raise_for_status()
    target.write_bytes(response.content)
    return target
