"""Refuse to deploy anything but a live build: python src/check_live.py site/data/dashboard.json"""
import json
import sys


def check(path):
    board = json.load(open(path, encoding="utf-8"))
    if board.get("source") != "live":
        return f"{path} is a {board.get('source')!r} build, not live data. Not deploying."
    if not board.get("types"):
        return f"{path} has no scam types."
    return None


if __name__ == "__main__":
    problem = check(sys.argv[1])
    if problem:
        print(problem, file=sys.stderr)
        sys.exit(1)
    print("live data, ok to deploy")
