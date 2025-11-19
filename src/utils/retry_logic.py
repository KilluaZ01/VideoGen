from time import sleep
import logging

def retry_with_exponential_backoff(func, max_retries=5, initial_delay=1, backoff_factor=2):
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            logging.warning(f"Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                sleep_time = initial_delay * (backoff_factor ** attempt)
                logging.info(f"Retrying in {sleep_time} seconds...")
                sleep(sleep_time)
            else:
                logging.error("Max retries reached. Function failed.")
                raise e