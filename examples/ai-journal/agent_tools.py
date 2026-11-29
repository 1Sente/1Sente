"""Companion to the Sente journal article: agent-tools."""

catalog = {
    "restore-rehearsal": ("резервная копия", "Проверить архив на отдельной тестовой базе."),
    "vpn-routes": ("маршрут vpn", "Сравнить путь к NAS и к публичному сайту."),
}

def run(decision, question, max_steps=4):
    trace, seen, opened = [], set(), set()
    for _ in range(max_steps):
        step = decision(question, tuple(trace))
        if not isinstance(step, tuple) or len(step) != 2:
            return "invalid_step", trace
        action, arg = step
        if not isinstance(action, str) or not isinstance(arg, str) or not arg.strip():
            return "invalid_step", trace
        if (action, arg) == ("stop", "no_match") and trace and trace[-1][0] == "search" and not trace[-1][2]:
            return "no_match", trace
        if action == "finish" and arg in opened:
            return catalog[arg][1], trace
        if (action, arg) in seen:
            return "repeated_step", trace
        seen.add((action, arg))
        if action == "search":
            result = [key for key, (title, _) in catalog.items()
                      if arg.casefold() in title.casefold()]
        elif action == "read" and arg in catalog:
            opened.add(arg)
            result = catalog[arg][1]
        else:
            return "invalid_step", trace
        trace.append((action, arg, result))
    return "step_limit", trace

def example_decision(question, trace):
    if not trace:
        return "search", "копия"
    if len(trace) == 1:
        matches = trace[-1][2]
        if not matches:
            return "stop", "no_match"
        return "read", matches[0]
    return "finish", trace[-1][1]

answer, trace = run(example_decision, "Как проверить копию?")
print(answer)
print([step[0] for step in trace])

assert run(lambda q, t: ("search", "копия"), "?")[0] == "repeated_step"
assert run(example_decision, "?", max_steps=1)[0] == "step_limit"
assert run(lambda q, t: ("finish", "vpn-routes"), "?")[0] == "invalid_step"

def missing_note(question, trace):
    if not trace:
        return "search", "репликация"
    return example_decision(question, trace)

status, history = run(missing_note, "Где заметка о репликации?")
assert status == "no_match" and history[-1][2] == []
