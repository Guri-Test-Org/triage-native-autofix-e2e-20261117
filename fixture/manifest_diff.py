from collections import defaultdict


def delta(local, remote):
    added = local.keys() - remote.keys()
    removed = remote.keys() - local.keys()
    uploads = added | {p for p in local.keys() & remote.keys() if local[p] != remote[p]}
    moves = []

    added_by_metadata = defaultdict(list)
    removed_by_metadata = defaultdict(list)
    for path in added:
        added_by_metadata[local[path]].append(path)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    for metadata, targets in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(targets) == len(sources) == 1:
            source, path = sources[0], targets[0]
            removed.remove(source)
            uploads.remove(path)
            moves.append((source, path))
    return sorted(uploads), sorted(removed), sorted(moves)
