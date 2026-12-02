"""Point d'entrée de la ligne de commande — squelette.

Aucune sous-commande n'est implémentée : le projet est en conception.
"""

import sys

__version__ = "0.0.0"


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] in ("-v", "--version"):
        print(f"netcli {__version__} (projet en conception)")
        return 0
    print("netcli — projet en conception, aucune commande implémentée.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
