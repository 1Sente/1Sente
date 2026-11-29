"""Companion to the Sente journal article: agent-evals."""

gold = {
    "backup": "restore-rehearsal",
    "tunnel": "vpn-routes",
    "price": None,
}

runs = {
    "backup": {"source": "restore-rehearsal", "reads": ["restore-rehearsal"]},
    "tunnel": {"source": "vpn-routes", "reads": []},
    "price": {"source": "request-path", "reads": ["request-path"]},
}

def evaluate(expected, actual):
    assert expected.keys() == actual.keys()
    right = supported = with_link = 0
    for case, wanted in expected.items():
        row = actual[case]
        link = row["source"]
        right += link == wanted
        if link is not None:
            with_link += 1
            supported += link in row["reads"]
        print(case, "ok" if link == wanted else "wrong source")
    print("selection:", right, "/", len(expected))
    print("opened links:", supported, "/", with_link)

evaluate(gold, runs)
