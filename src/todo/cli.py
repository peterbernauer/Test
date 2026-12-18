import argparse
import sys
from pathlib import Path

from todo.store import TodoStore


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="todo", description="Einfache Aufgabenliste")
    parser.add_argument("--file", default="todo.json", help="Speicherdatei (Standard: todo.json)")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Aufgabe hinzufügen")
    add_p.add_argument("title", nargs="+", help="Titel der Aufgabe")

    sub.add_parser("list", help="Aufgaben anzeigen")

    done_p = sub.add_parser("done", help="Aufgabe als erledigt markieren")
    done_p.add_argument("id", type=int)

    rm_p = sub.add_parser("remove", help="Aufgabe löschen")
    rm_p.add_argument("id", type=int)

    args = parser.parse_args(argv)
    store = TodoStore(Path(args.file))

    try:
        if args.command == "add":
            task = store.add(" ".join(args.title))
            print(f"Hinzugefügt: [{task['id']}] {task['title']}")
        elif args.command == "list":
            tasks = store.load()
            if not tasks:
                print("Keine Aufgaben vorhanden.")
            for task in tasks:
                mark = "x" if task["done"] else " "
                print(f"[{mark}] {task['id']}: {task['title']}")
        elif args.command == "done":
            task = store.complete(args.id)
            print(f"Erledigt: [{task['id']}] {task['title']}")
        elif args.command == "remove":
            task = store.remove(args.id)
            print(f"Gelöscht: [{task['id']}] {task['title']}")
    except KeyError as e:
        print(f"Fehler: {e.args[0]}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
