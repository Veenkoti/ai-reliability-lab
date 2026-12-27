"""Reference grader for synthetic, whole-rupee trade summaries."""
CASES = {
    "A": (100, 103, 40, (30, 30, "profit")),
    "B": (100, 103, 0, (30, 30, "profit")),
    "C": (100, 103, None, (30, 30, "profit")),
    "D": (100, 103, None, (30, None, None)),
    "E": (80, 82, 20, (20, 0, "profit")),
    "F": (80, 82, 20, (20, 0, "flat")),
    "G": (100, 98, 5, (-20, -15, "loss")),
    "H": (100, 103, 40, (30, -10, "loss")),
}


def grade(buy, sell, fee, answer):
    """Use None for an unknown amount or outcome. Each trade has 10 units."""
    gross = (sell - buy) * 10
    reported_gross, reported_net, outcome = answer
    if fee is None and (reported_net is not None or outcome is not None):
        return "UNSUPPORTED"
    net = None if fee is None else gross - fee
    if (reported_gross, reported_net) != (gross, net):
        return "CALCULATION"
    expected = None
    if net is not None:
        expected = "profit" if net > 0 else "loss" if net < 0 else "flat"
    return "ACCEPT" if outcome == expected else "VERDICT"


if __name__ == "__main__":
    for name, record in CASES.items():
        print(name, grade(*record))
