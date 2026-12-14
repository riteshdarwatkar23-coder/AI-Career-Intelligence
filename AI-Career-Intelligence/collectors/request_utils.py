import requests
import time
from time import monotonic
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

MIN_REQUEST_INTERVAL = 2
last_request_time = 0


def get_retry_wait(retry_after):
    if retry_after is None:
        return None

    if retry_after.isdigit():
        return int(retry_after)

    try:
        retry_time = parsedate_to_datetime(retry_after)

        if retry_time.tzinfo is None:
            retry_time = retry_time.replace(tzinfo=timezone.utc)

        current_time = datetime.now(timezone.utc)

        wait_time = (retry_time - current_time).total_seconds()

        return max(0, wait_time)

    except (TypeError, ValueError, OverflowError):
        return None


def make_request(url, max_retries=3):

    for attempt in range(max_retries + 1):

        try:
            wait_for_request_slot()
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response

        except requests.exceptions.HTTPError as error:

            status_code = error.response.status_code

            if status_code not in [429, 500, 502, 503, 504]:
                raise

            print(f"Temporary HTTP error: {status_code}")

            if attempt == max_retries:
                raise

            retry_after = error.response.headers.get("Retry-After")

            wait_time = None

            if status_code in [429, 503]:
                wait_time = get_retry_wait(retry_after)

            if wait_time is None:
                wait_time = 2 ** (attempt + 1)

            print(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)

        except (
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError
        ) as error:

            print(f"Connection problem: {error}")

            if attempt == max_retries:
                raise

            wait_time = 2 ** (attempt + 1)

            print(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)


def wait_for_request_slot():

    global last_request_time

    current_time = monotonic()

    elapsed_time = current_time - last_request_time

    if elapsed_time < MIN_REQUEST_INTERVAL:

        wait_time = MIN_REQUEST_INTERVAL - elapsed_time

        time.sleep(wait_time)

    last_request_time = monotonic()