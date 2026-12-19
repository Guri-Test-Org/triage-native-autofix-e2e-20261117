from math import ceil


def remaining(header, age):
    lifetimes = {}
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            if not (value.isascii() and value.isdecimal()):
                return 0
            try:
                lifetimes[key] = int(value)
            except ValueError:
                return 0
    ttl = lifetimes.get('s-maxage', lifetimes.get('max-age', 0))
    age = max(0, age)
    if age >= ttl:
        return 0
    # For an integer ttl, floor(ttl - age) equals ttl - ceil(age).
    return ttl - ceil(age)
