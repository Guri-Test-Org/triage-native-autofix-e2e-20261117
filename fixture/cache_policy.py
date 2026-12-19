import math


def remaining(header, age):
    lifetimes = {}
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            value = value.strip()
            if not (value.isascii() and value.isdigit()):
                return 0
            try:
                lifetimes[key] = int(value)
            except ValueError:
                return 0
    ttl = lifetimes.get('s-maxage', lifetimes.get('max-age', 0))
    age = max(0, age)
    if age >= ttl:
        return 0
    # With an integer TTL, this floors the remainder without float subtraction.
    return ttl - math.ceil(age)
