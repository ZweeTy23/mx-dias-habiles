import argparse
import sys
from datetime import date

from .core import add_business_days, business_days_between, holidays


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="diashabiles", description="Dias habiles en Mexico.")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("sumar", help="sumar dias habiles a una fecha")
    a.add_argument("fecha", type=date.fromisoformat)
    a.add_argument("dias", type=int)
    b = sub.add_parser("entre", help="dias habiles entre dos fechas")
    b.add_argument("inicio", type=date.fromisoformat)
    b.add_argument("fin", type=date.fromisoformat)
    c = sub.add_parser("feriados", help="dias festivos de un año")
    c.add_argument("anio", type=int)
    args = p.parse_args(argv)
    if args.cmd == "sumar":
        print(add_business_days(args.fecha, args.dias).isoformat())
    elif args.cmd == "entre":
        print(business_days_between(args.inicio, args.fin))
    else:
        for d, n in sorted(holidays(args.anio).items()):
            print(f"{d.isoformat()}  {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())