import argparse
import sys
from parking_system import SmartParking


def main():
    parser = argparse.ArgumentParser(
        description="Barrier-Free Smart Parking CLI"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    reg_parser = subparsers.add_parser(
        "register", help="Link vehicle plate to a bank card"
    )
    reg_parser.add_argument(
        "--plate", required=True, help="Vehicle license plate (e.g., 34ABC123)"
    )
    reg_parser.add_argument(
        "--card", required=True, help="16-digit bank card number"
    )
    reg_parser.add_argument(
        "--balance", type=float, default=100.0, help="Initial card balance"
    )

    in_parser = subparsers.add_parser("enter", help="Simulate entry camera scan")
    in_parser.add_argument("--plate", required=True, help="Vehicle license plate")

    out_parser = subparsers.add_parser(
        "exit", help="Simulate exit camera scan and payment"
    )
    out_parser.add_argument(
        "--plate", required=True, help="Vehicle license plate"
    )
    out_parser.add_argument(
        "--minutes", type=int, default=None, help="Simulate parking duration"
    )

    args = parser.parse_args()
    system = SmartParking()

    try:
        if args.command == "register":
            print(system.register_vehicle(args.plate, args.card, args.balance))
        elif args.command == "enter":
            print(system.camera_entry(args.plate))
        elif args.command == "exit":
            print(system.camera_exit(args.plate, args.minutes))
    except ValueError as e:
        print(f"[VALIDATION ERROR] {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"[SYSTEM ERROR] {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
