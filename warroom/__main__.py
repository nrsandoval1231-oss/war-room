"""Local operator interface."""

import argparse
import sqlite3

from .kernel import Kernel
from .research import encode, read_json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", required=True, help="Private local ledger directory")
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("submit").add_argument("file")
    for name in ("grant", "run", "status", "pause", "resume", "cancel", "digest", "grant-read", "decide", "export"):
        action = actions.add_parser(name)
        action.add_argument("mission_id")
        if name in {"grant", "grant-read", "decide"}:
            action.add_argument("sha256")
        if name == "decide":
            action.add_argument("disposition")
            action.add_argument("rationale")
    args = parser.parse_args()
    try:
        kernel = Kernel(args.ledger)
        if args.action == "submit":
            result = kernel.submit(read_json(args.file))
        elif args.action == "grant":
            result = kernel.grant(args.mission_id, args.sha256)
        elif args.action == "grant-read":
            result = kernel.allow_read(args.mission_id, args.sha256)
        elif args.action == "decide":
            result = kernel.decide(args.mission_id, args.sha256, args.disposition, args.rationale)
        elif args.action == "digest":
            result = {"dossier_sha256": kernel.dossier_digest(args.mission_id)}
        elif args.action in {"run", "export"}:
            operation = {"run": kernel.run, "export": kernel.export}[args.action]
            result = operation(args.mission_id)
        else:
            result = kernel.operate(args.mission_id, args.action)
    except (ValueError, OSError, sqlite3.Error) as error:
        parser.exit(1, encode({"error": type(error).__name__, "detail": str(error)}) + "\n")
    print(encode(result))


if __name__ == "__main__":
    main()
