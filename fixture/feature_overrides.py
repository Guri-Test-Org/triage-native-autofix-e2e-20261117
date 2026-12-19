from copy import deepcopy


def overlay(defaults, override):
    result = deepcopy(defaults)
    for key, value in override.items():
        if value is None:
            result.pop(key, None)
        elif isinstance(value, dict):
            current = result.get(key)
            result[key] = overlay(current if isinstance(current, dict) else {}, value)
        else:
            result[key] = deepcopy(value)
    return result
