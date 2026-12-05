import asyncio
from io import BytesIO
from typing import Dict, List
import httpx
import imagehash
from PIL import Image
from urllib.parse import urljoin

async def fetch_avatar_hash(client: httpx.AsyncClient, base_url: str, avatar_url: str) -> imagehash.ImageHash | None:
    if not avatar_url: return
    full_url = urljoin(base_url, avatar_url)
    try:
        response = await client.get(full_url, follow_redirects=True)
        if response.status_code == 200 and response.content:
            image = Image.open(BytesIO(response.content))
            return imagehash.phash(image)
    except Exception:
        return None

async def match_avatars(results: List[Dict], proxy: str | None = None, threshold: int = 8) -> List[List[Dict]]:
    candidates = [result for result in results if result.get('metadata', {}).get('avatar')]
    if len(candidates) < 2:
        return []

    timeout = httpx.Timeout(12.0 if proxy else 6.0)
    async with httpx.AsyncClient(timeout=timeout, proxy=proxy) as client:
        tasks = [fetch_avatar_hash(client, item['url'], item['metadata']['avatar']) for item in candidates]
        hashes = await asyncio.gather(*tasks)

    valid_items = []
    for item, phash in zip(candidates, hashes):
        if phash is not None:
            item['metadata']['avatar_phash'] = str(phash)
            valid_items.append((item, phash))

    visited = set()
    clusters = []

    for i, (item_a, hash_a) in enumerate(valid_items):
        if i in visited:
            continue
        group = [item_a]
        for j in range(i + 1, len(valid_items)):
            if j in visited:
                continue
            item_b, hash_b = valid_items[j]
            if (hash_a - hash_b) <= threshold:
                group.append(item_b)
                visited.add(j)
        if len(group) > 1:
            visited.add(i)
            clusters.append(group)
        
    return clusters