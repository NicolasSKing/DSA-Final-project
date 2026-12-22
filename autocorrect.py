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
