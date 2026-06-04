from seat_reservation_system.seat_store import SeatStore
from seat_reservation_system.seats import SEAT_IDS

HELP_TEXT = """Commands:
list                               - List all seats
reserve <seat_id> <name>           - Reserve a seat
cancel <seat_id> [name]            - Cancel a reservation
status <seat_id>                   - Show seat status
stats                              - Show summary stats
move <from_seat_id> <to_seat_id>   - Move a reservation to another seat
help                               - Show this help
exit                               - Exit the program"""


def run_cli():
    store = SeatStore(SEAT_IDS)
    print("Seat Reservation System CLI")
    print("Type 'help' to see available commands.")
    while True:
        try:
            raw = input("seat> ").strip()
        except EOFError:
            print()
            break
        if not raw:
            continue

        parts = raw.split()
        command, args = parts[0].lower(), parts[1:]
        if command in {"exit", "quit"}:
            break
        if command == "help":
            print(HELP_TEXT)
            continue
        try:
            if command == "list":
                for seat_id, name in store.list_seats():
                    _print_seat(seat_id, name)
            elif command == "reserve":
                _require_args(command, args, 2)
                seat_id, name = store.reserve(int(args[0]), args[1])
                _print_seat(seat_id, name)
            elif command == "cancel":
                _require_args(command, args, 1)
                name = args[1] if len(args) > 1 else None
                seat_id, name = store.cancel(int(args[0]), name)
                _print_seat(seat_id, name)
            elif command == "status":
                _require_args(command, args, 1)
                seat_id, name = store.status(int(args[0]))
                _print_seat(seat_id, name)
            elif command == "stats":
                stats = store.stats()
                print(
                    "Total: {total}, Reserved: {reserved}, Available: {available}".format(
                        **stats
                    )
                )
            # 좌석 변경 명령어 처리 로직 추가
            elif command == "move":
                # 사용자가 인자를 부족하게 입력했을 때 (예: move 3 만 쳤을 때)
                if len(args) < 2:
                    print("사용법: move [현재좌석] [변경할좌석]")
                    continue
                
                try:
                    from_seat_id = int(args[0])
                    to_seat_id = int(args[1])
                    
                    # 좌석 이동 함수 호출 (이동 성공 시 예약자 이름을 반환)
                    owner = store.move_seat(from_seat_id, to_seat_id)
                    print(f"[이동 완료] {owner}님의 좌석이 {from_seat_id}번에서 {to_seat_id}번으로 변경되었습니다.")
                    
                except ValueError as e:
                    # 입력한 좌석 정보가 숫자가 아니거나, 함수 내에서 ValueError가 발생했을 때 경고 메세지 노출
                    if "invalid literal" in str(e):
                        print("좌석 번호는 숫자로만 입력해 주세요.")
                    else:
                        print(f"{e}")
            else:
                print("Unknown command. Type 'help' for commands.")
        except ValueError as exc:
            print(f"Error: {exc}")


def _print_seat(seat_id, name):
    label = f"reserved by {name}" if name else "available"
    print(f"Seat {seat_id}: {label}")


def _require_args(command, args, count):
    if len(args) < count:
        raise ValueError(f"Usage: {command} requires {count} argument(s).")
