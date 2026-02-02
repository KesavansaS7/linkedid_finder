from ddgs import DDGS
from ddgs.exceptions import TimeoutException
import time

def find_linkedin(full_name, organization):
    query = f"{full_name} {organization} LinkedIn"

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=5):
                link = r.get("href", "")
                if "linkedin.com/in" in link:
                    return link
    except TimeoutException:
        return None
    except:
        return None
    finally:
        time.sleep(1)

    return None
