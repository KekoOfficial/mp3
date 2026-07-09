import concurrent.futures
from typing import List, Dict, Any, Callable
from core.logger import log_download, log_error
from core.downloader import download_video
from core.progress import ProgressIndicator

def download_parallel(
    items: List[Dict[str, Any]],
    category: str,
    parent_name: str,
    max_workers: int = 10,
    quality: str = "192",
    on_progress: Callable[[int, int], None] = None
) -> List[bool]:
    """
    Downloads list of items (video metadata dicts with 'url' or 'webpage_url') in parallel.
    Uses ThreadPoolExecutor up to max_workers.
    """
    results = []
    total_items = len(items)
    completed = 0

    log_download(f"Starting parallel downloads: {total_items} items with {max_workers} workers.")

    def process_item(item: Dict[str, Any]) -> bool:
        url = item.get('webpage_url') or item.get('url')
        if not url:
            log_error("Parallel worker item has no url / webpage_url")
            return False

        # Separate progress hook for concurrent download
        indicator = ProgressIndicator(title=item.get('title', ''))

        success, _ = download_video(
            url=url,
            category=category,
            parent_name=parent_name,
            quality=quality,
            progress_indicator=indicator
        )
        return success

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit tasks
        future_to_item = {executor.submit(process_item, item): item for item in items}

        for future in concurrent.futures.as_completed(future_to_item):
            item = future_to_item[future]
            try:
                success = future.result()
                results.append(success)
            except Exception as exc:
                log_error(f"Worker generated an exception for {item.get('title')}", exc)
                results.append(False)

            completed += 1
            if on_progress:
                on_progress(completed, total_items)

    return results
