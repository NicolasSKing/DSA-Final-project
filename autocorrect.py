def edit_distance(a, b):
    """Fewest insertions, deletions and substitutions to turn a into b."""
    previous = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        current = [i]
        for j in range(1, len(b) + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            current.append(min(previous[j] + 1,           # delete
                               current[j - 1] + 1,        # insert
                               previous[j - 1] + cost))   # substitute
        previous = current
    return previous[-1]

def correct(word, vocabulary, max_distance=2):
    """Closest known word, or None if no correction is needed or found.

    vocabulary is a HashTable of word -> number of times it appears.
    """
    word = word.lower()
    if vocabulary.get(word) is not None:
        return None
    best = None  # (distance, -count, word), smallest wins
    for known, count in vocabulary.items():
        if abs(len(known) - len(word)) > max_distance:
            continue
        distance = edit_distance(word, known)
        if distance <= max_distance:
            candidate = (distance, -count, known)
            if best is None or candidate < best:
                best = candidate
    return best[2] if best else None