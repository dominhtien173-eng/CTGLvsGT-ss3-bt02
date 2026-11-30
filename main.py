
import timeit

from quetthe import (
    make_logs,
    make_big_logs,
    format_time,
    get_latest_logs,
    add_swipe,
    count_card,
    busiest_hour
)


def show_latest(logs):
    """Hiển thị các lượt quẹt gần nhất."""
    try:
        k_text = input("Nhập số lượt muốn xem: ").strip()

        if not k_text.isdigit() or int(k_text) <= 0:
            raise ValueError("Lỗi: Số lượt phải là số nguyên dương")

        k = int(k_text)
        latest = get_latest_logs(logs, k)

        print("\nNhật ký quẹt thẻ:")

        for index, record in enumerate(latest, start=1):
            card_id, minute = record
            print(
                f"{index}. {format_time(minute)} | {card_id}"
            )

    except ValueError as error:
        print(error)


def record_swipe(logs):
    """Nhập và ghi nhận lượt quẹt mới."""
    card_id = input("Nhập mã thẻ: ").strip()
    time_text = input("Nhập giờ quẹt (HH:MM): ").strip()

    try:
        add_swipe(logs, card_id, time_text)
        print("Đã ghi nhận lượt quẹt thành công.")

    except ValueError as error:
        print(error)


def lookup_menu(logs):
    """Menu tra cứu nhật ký."""
    while True:
        print("\n===== TRA CỨU =====")
        print("1. Đếm lượt quẹt của một thẻ")
        print("2. Tìm khung giờ đông nhất")
        print("0. Quay lại")

        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            card_id = input("Nhập mã thẻ cần tra cứu: ").strip()

            try:
                result = count_card(logs, card_id)
                print(f"Mã thẻ {card_id.upper()} có {result} lượt quẹt.")

            except ValueError as error:
                print(error)

        elif choice == "2":
            result = busiest_hour(logs)

            if result is None:
                print("Chưa có dữ liệu nhật ký.")
            else:
                hour, total = result

                print(
                    f"Khung giờ đông nhất: "
                    f"{hour:02d}:00-{hour:02d}:59 "
                    f"({total} lượt quẹt)"
                )

        elif choice == "0":
            break

        else:
            print("Lựa chọn không hợp lệ.")


def run_benchmark():
    """Đo thời gian thực hiện hai thao tác tra cứu."""
    sizes = [20000, 40000, 80000]

    previous_count_time = None
    previous_hour_time = None

    print("\n===== BENCHMARK =====")
    print(
        "n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)"
    )

    for n in sizes:
        logs = make_big_logs(n)

        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1024"),
            number=1
        ) * 1000

        hour_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=1
        ) * 1000

        count_result = f"{count_time:.2f}"
        hour_result = f"{hour_time:.2f}"

        if previous_count_time is not None:
            count_ratio = count_time / previous_count_time
            hour_ratio = hour_time / previous_hour_time

            count_result += f" (x{count_ratio:.1f})"
            hour_result += f" (x{hour_ratio:.1f})"

        print(
            f"{n} | {count_result} | {hour_result}"
        )

        previous_count_time = count_time
        previous_hour_time = hour_time


def main():
    logs = make_logs()

    while True:
        print("\n===== VIETTEL TOWER ACCESS LOG =====")
        print("1. Xem nhật ký quẹt thẻ gần nhất")
        print("2. Ghi nhận lượt quẹt mới")
        print("3. Tra cứu")
        print("4. Benchmark")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_latest(logs)

        elif choice == "2":
            record_swipe(logs)

        elif choice == "3":
            lookup_menu(logs)

        elif choice == "4":
            run_benchmark()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
