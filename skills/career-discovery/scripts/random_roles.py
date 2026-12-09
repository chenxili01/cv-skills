#!/usr/bin/env python3
"""Random role explorer / 随机岗位生成器.

Draws role cards weighted by how well each role's RIASEC code matches the
user's code, so results are surprising but still relevant. Use --wild for
fully random picks.

Usage:
  python3 random_roles.py --code IAS --n 5
  python3 random_roles.py --wild --n 3 --seed 42
  python3 random_roles.py --code ESC --lang zh --json
"""
import argparse
import json
import random
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "roles.json"
POSITION_WEIGHTS = (3, 2, 1)  # 1st, 2nd, 3rd letter


def match_score(user_code: str, role_code: str) -> int:
    """Higher when the same letters appear early in both codes."""
    score = 0
    for i, letter in enumerate(user_code[:3]):
        j = role_code.find(letter)
        if j != -1:
            score += POSITION_WEIGHTS[i] * POSITION_WEIGHTS[j]
    return score


def draw(roles, user_code, n, wild, rng):
    pool = list(roles)
    picks = []
    for _ in range(min(n, len(pool))):
        if wild or not user_code:
            weights = [1] * len(pool)
        else:
            # +1 keeps every role possible, so the explorer can still surprise.
            weights = [match_score(user_code, r["code"]) + 1 for r in pool]
        choice = rng.choices(pool, weights=weights, k=1)[0]
        pool.remove(choice)
        picks.append(choice)
    return picks


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--code", default="", help="User's RIASEC code, e.g. IAS")
    p.add_argument("--n", type=int, default=5)
    p.add_argument("--wild", action="store_true", help="Ignore the code; pick uniformly")
    p.add_argument("--seed", type=int)
    p.add_argument("--lang", choices=["zh", "en", "both"], default="both")
    p.add_argument("--json", action="store_true", help="Print JSON instead of cards")
    p.add_argument("--data", default=str(DATA), help="Path to a roles JSON file")
    a = p.parse_args()

    code = "".join(c for c in a.code.upper() if c in "RIASEC")
    roles = json.loads(Path(a.data).read_text(encoding="utf-8"))
    rng = random.Random(a.seed)
    picks = draw(roles, code, a.n, a.wild, rng)

    if a.json:
        for r in picks:
            r["match"] = match_score(code, r["code"]) if code else None
        print(json.dumps(picks, ensure_ascii=False, indent=2))
        return

    for i, r in enumerate(picks, 1):
        name = {"zh": r["zh"], "en": r["en"]}.get(a.lang, f'{r["zh"]} / {r["en"]}')
        m = f"  match {match_score(code, r['code'])}/14" if code else ""
        print(f"🎲 {i}. {name}  [{r['code']}]{m}")
        print(f"   {r['hook']}")
        print(f"   First step: {r['entry']}\n")


if __name__ == "__main__":
    main()
