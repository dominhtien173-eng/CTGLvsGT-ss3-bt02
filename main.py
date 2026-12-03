
from quetthe import make_logs, make_big_logs
import timeit


def format_time(minute):
    hour = minute // 60
    minute = minute % 60
    return f"{hour:02d}:{minute:02d}"


def valid_card(card):
    return (
        len(card) == 6
        and card[:2] == "VT"
        and card[2:].isdigit()
    )


def valid_time(time_text):
    if len(time_text) != 5 or time_text[2] != ":":
        return False

    hour_text = time_text[:2]
    minute_text = time_text[3:]

    if not hour_text.isdigit() or not minute_text.isdigit():
        return False

    hour = int(hour_text)
    minute = int(minute_text)

    return 0 <= hour <= 23 and 0 <= minute <= 59


def show_recent(logs):
    try:
        k = int(input("Số lượt cần xem: "))
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    for i, log in enumerate(reversed(logs[-k:]), 1):
        print(f"{i}. {format_time(log[1])} | {log[0]}")


def add_log(logs):
    card = input("Mã thẻ: ").upper()

    if not valid_card(card):
        print("Lỗi: Mã thẻ phải gồm VT và 4 chữ số")
        return

    time_text = input("Giờ quẹt (HH:MM): ")

    if not valid_time(time_text):
        print("Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
        return

    hour, minute = map(int, time_text.split(":"))
    total_minutes = hour * 60 + minute

    if logs and total_minutes < logs[-1][1]:
        previous = format_time(logs[-1][1])
        print(
            f"Lỗi: Giờ quẹt không được sớm hơn lượt trước ({previous})"
        )
        return

    logs.append([card, total_minutes])
    print("Đã ghi lượt quẹt mới.")


def count_card(logs, card):
    count = 0

    for log in logs:
        if log[0] == card:
            count += 1

    return count


def busiest_hour(logs):
    if not logs:
        return None, 0

    counts = [0] * 24

    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    max_hour = 0

    for hour in range(1, 24):
        if counts[hour] > counts[max_hour]:
            max_hour = hour

    return max_hour, counts[max_hour]


def search_logs(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ")

    if choice == "1":
        card = input("Mã thẻ: ").upper()

        if not valid_card(card):
            print("Lỗi: Mã thẻ phải gồm VT và 4 chữ số")
            return

        count = count_card(logs, card)
        print(f"Thẻ {card} quẹt {count} lượt.")

    elif choice == "2":
        if not logs:
            print("Chưa có lượt quẹt nào.")
            return

        hour, count = busiest_hour(logs)

        print(
            f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 "
            f"với {count} lượt."
        )

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_count(logs, card):
    return count_card(logs, card)


def benchmark_busy(logs):
    return busiest_hour(logs)


def benchmark():
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    sizes = [20000, 40000, 80000]

    previous_count = None
    previous_busy = None

    for n in sizes:
        logs = make_big_logs(n)

        count_time = timeit.timeit(
            lambda: benchmark_count(logs, "VT1024"),
            number=1
        ) * 1000

        busy_time = timeit.timeit(
            lambda: benchmark_busy(logs),
            number=1
        ) * 1000

        count_text = f"{count_time:.2f}"
        busy_text = f"{busy_time:.2f}"

        if previous_count is not None:
            count_text += f" (x{count_time / previous_count:.1f})"
            busy_text += f" (x{busy_time / previous_busy:.1f})"

        print(f"{n} | {count_text} | {busy_text}")

        previous_count = count_time
        previous_busy = busy_time


def main():
    logs = make_logs()

    while True:
        print("\n===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
        print("1. Xem các lượt quẹt gần nhất")
        print("2. Ghi lượt quẹt mới")
        print("3. Tra cứu")
        print("4. Đo hiệu năng")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            show_recent(logs)

        elif choice == "2":
            add_log(logs)

        elif choice == "3":
            search_logs(logs)

        elif choice == "4":
            benchmark()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()

