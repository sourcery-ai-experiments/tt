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


def variance(values):
    m = mean(values)
    return sum((v - m) ** 2 for v in values) / (len(values) - 1)


def stdev(values):
    return variance(values) ** 0.5
