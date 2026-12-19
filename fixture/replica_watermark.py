from calculations import is_successor
def watermark(committed, events):
    result = committed.copy()
    for shard, offset in events:
        current = result.get(shard, -1)
        if is_successor(current, offset):
            result[shard] = offset
    return result
