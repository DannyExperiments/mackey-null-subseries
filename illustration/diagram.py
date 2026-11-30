"""Exact samples of the all-failure probability J/(K+1)."""

title = "The probability of an empty trial window"
subtitle = "Exact independent-trial products in the diagonal coordinate"
formula = "P(all zeros on J...K) = J/(K+1)"
notes = [
    "Each teal curve starts at a different index J.",
    "Its height is the probability that every trial",
    "from J through K is zero.",
    "",
    "Moving along a curve increases K.",
    "The height then tends to zero for fixed J.",
    "",
    "In the coordinate assigned to a chosen subseries,",
    "the partial sums count successes. Hence they",
    "grow without bound almost surely.",
]
alt = "Four exact all-failure probability curves descend as the trial window grows, with distinct J indexed in the depth direction."
lines = []
dots = []
labels = []
for lane, start in enumerate((1, 2, 4, 8)):
    depth = .74 - .50 * lane
    lines.append(('grid', [(-1.0, depth, -.83), (1.25, depth, -.83)]))
    samples = [(-1.0 + 2.25 * (end - 1) / 47, depth,
                -.83 + 2.0 * start / (end + 1))
               for end in range(start, 49)]
    lines.append(('curve', samples))
    dots.append(('focus', samples[0]))
    labels.append((f'J={start}', samples[0], -12, -22 - 12 * (lane % 2)))
labels.append(('K = 48', (1.25, -.76, -.83), 0, 9))
