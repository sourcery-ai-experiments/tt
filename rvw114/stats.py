def mean(values):
    return sum(values) / len(values)


def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    return ordered[middle]


def percentile(values, p):
    ordered = sorted(values)
    index = int(len(ordered) * p / 100)
    return ordered[index]
