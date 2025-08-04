import string
import random
import re

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

def is_valid_url(url):
    # Require http:// or https:// at start, then domain and optional path
    regex = re.compile(
        r'^(https?://)'    # http:// or https:// required
        r'([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}'  # domain (e.g. example.com)
        r'(/[^\s]*)?$'    # optional path
    )
    return re.match(regex, url) is not None
