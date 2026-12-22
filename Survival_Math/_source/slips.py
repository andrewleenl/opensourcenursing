"""What a wrong number says about the mistake.

find(rat, ans) reads the calculation out of a finished solution, such as "8 × 60 = 480" and then "1000 × 15 ÷ 480 = 31.25",
makes each common slip on purpose, and returns the wrong answers with one sentence each. The web page shows the sentence
when a student types that number. Nothing here is typed by hand, so it always matches the solution.
"""
import re

NUM = r"\d+(?:\.\d+)?"
EQ = re.compile(rf"(?<![\d.])({NUM}(?: [÷×+−] {NUM})+) = ({NUM})")


def _parts(e):
    t = e.split(" ")
    return [float(x) for x in t[::2]], t[1::2], t[::2]


def value(nums, ops):
    """Left to right for × and ÷, as the book types it. A sum is only + and −."""
    v = nums[0]
    for o, n in zip(ops, nums[1:]):
        v = v * n if o == "×" else v / n if o == "÷" and n else v + n if o == "+" else v - n
    return v


def steps(rat):
    """The calculations of a solution, in order, without the check at the end."""
    t = re.split(r"<b>Check", rat)[0]
    t = re.sub(r"<[^>]+>", " ", t).replace("\u00a0", " ").replace("…", "")
    t = re.sub(r"(?<=\d) (?=\d{3}\b)", "", t)
    t = re.sub(rf"({NUM}) (?:mL|mg|mcg|g|kg|lb|L|units?|hours?|minutes?|drops)(?= [÷×+−=])", r"\1", t)
    t = re.sub(r" +", " ", t)
    out = []
    for m in EQ.finditer(t):
        nums, ops, words = _parts(m.group(1))
        mixed = set(ops) & set("+−") and set(ops) & set("÷×")
        r = float(m.group(2))
        if not mixed and abs(value(nums, ops) - r) <= max(1e-3, 1e-3 * abs(r)):
            out.append({"n": nums, "o": ops, "w": words, "r": value(nums, ops), "t": m.group(1), "rt": m.group(2)})
    return out


def find(rat, ans):
    st = steps(rat)
    last = next((i for i in range(len(st) - 1, -1, -1) if abs(st[i]["r"] - ans) <= max(.5 if ans >= 10 else .051, .001)), None)
    if last is None:
        return []
    f, before, out = st[last], st[:last], []
    nums, ops, w = f["n"], f["o"], f["w"]
    for b in before:                                                   # a step that comes first
        k = next((i for i, x in enumerate(nums) if abs(x - b["r"]) < 1e-9), None)
        if k is None:
            continue
        out.append((b["r"], f"You stopped too soon. {b['t']} = {b['rt']} is only one step. The last step is {f['t']}."))
        for x in b["n"][:1]:
            out.append((value(nums[:k] + [x] + nums[k + 1:], ops), f"A step is missing. First, {b['t']} = {b['rt']}. Then use {b['rt']}."))
        if len(b["n"]) == 2 and b["n"][1] == 1000:
            wrong = b["n"][0] / 1000 if b["o"][0] == "×" else b["n"][0] * 1000
            out.append((value(nums[:k] + [wrong] + nums[k + 1:], ops), f"The units were changed the wrong way. It is {b['t']}, not {b['w'][0]} {'÷' if b['o'][0] == '×' else '×'} 1000."))
    if set(ops) <= set("÷×"):
        for i in range(len(ops) - 1, 0, -1):
            out.append((value(nums[:i + 1] + nums[i + 2:], ops[:i] + ops[i + 1:]), f"You left out {ops[i]} {w[i + 1]}."))
        if ops[0] == "÷":
            out.append((value([nums[1], nums[0]] + nums[2:], ops), f"{'The first two' if len(nums) > 2 else 'The'} numbers are the wrong way around. It is {w[0]} ÷ {w[1]}, not {w[1]} ÷ {w[0]}."))
        if len(ops) == 1:
            other = "÷" if ops[0] == "×" else "×"
            out.append((value(nums, [other]), f"You {'divided' if other == '÷' else 'multiplied'}. {'Multiply' if other == '÷' else 'Divide'} here: {f['t']}."))
    elif set(ops) == {"+"} and len(nums) > 2:
        for i, x in enumerate(nums):
            if nums.count(x) == 1:
                out.append((f["r"] - x, f"You left out {w[i]}."))
    elif ops == ["−"]:
        out.append((nums[0] + nums[1], f"You added. Subtract here: {f['t']}."))
    good, seen = [], []
    for v, why in out:
        v = float(f"{v:.6g}")
        near = lambda a: abs(v - a) <= max(.12 * abs(a), 1e-9)
        if v > 0 and not near(ans) and not any(abs(v - s) < 1e-9 for s in seen):
            seen.append(v)
            good.append([v, why])
    return good
