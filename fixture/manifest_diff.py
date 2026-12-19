from collections import defaultdict


def delta(local, remote):
    uploads = {p for p in local if local[p] != remote.get(p)}
    removed = set(remote) - set(local)
    removed_by_metadata = defaultdict(list)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    added_by_metadata = defaultdict(list)
    for path in local.keys() - remote.keys():
        added_by_metadata[local[path]].append(path)

    moves = []
    for metadata, destinations in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(sources) == len(destinations) == 1:
            source, = sources
            destination, = destinations
            removed.remove(source)
            uploads.remove(destination)
            moves.append((source, destination))
    return sorted(uploads), sorted(removed), sorted(moves)
