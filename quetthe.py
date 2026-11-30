
import re


def make_logs():
    """Tạo danh sách nhật ký mẫu."""
    logs = [
        ["VT1001", 470],  # 07:50
        ["VT1024", 480],  # 08:00
        ["VT2002", 485],  # 08:05
        ["VT3001", 490],  # 08:10
        ["VT1024", 600],  # 10:00
        ["VT1024", 720],  # 12:00
        ["VT3001", 725],  # 12:05
        ["VT4096", 810],  # 13:30
    ]

    return [record.copy() for record in logs]


def make_big_logs(n):
    """Tạo dữ liệu lớn để kiểm tra hiệu năng."""
    logs = []

    for i in range(n):
        card_id = f"VT{i % 10000:04d}"
        minute = (i * 1440) // n
        logs.append([card_id, minute])

    return logs


def validate_card(card_id):
    """Kiểm tra và chuẩn hóa mã thẻ."""
    card_id = card_id.strip().upper()

    if not re.fullmatch(r"VT\d{4}", card_id):
        raise ValueError("Lỗi: Mã thẻ phải gồm VT và 4 chữ số")

    return card_id


def parse_time(time_text):
    """Chuyển HH:MM thành số phút tính từ 00:00."""
    if not re.fullmatch(r"\d{2}:\d{2}", time_text):
        raise ValueError(
            "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
        )

    hour, minute = map(int, time_text.split(":"))

    if hour > 23 or minute > 59:
        raise ValueError(
            "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
        )

    return hour * 60 + minute


def format_time(total_minutes):
    """Chuyển số phút thành HH:MM."""
    hour = total_minutes // 60
    minute = total_minutes % 60

    return f"{hour:02d}:{minute:02d}"


def get_latest_logs(logs, k):
    """Lấy k lượt quẹt gần nhất theo thứ tự mới nhất trước."""
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Lỗi: Số lượt phải là số nguyên dương")

    return logs[-k:][::-1]


def add_swipe(logs, card_id, time_text):
    """Thêm lượt quẹt mới vào nhật ký."""
    card_id = validate_card(card_id)
    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        previous_time = format_time(logs[-1][1])
        raise ValueError(
            f"Lỗi: Giờ quẹt không được sớm hơn lượt trước ({previous_time})"
        )

    logs.append([card_id, minute])


def count_card(logs, card_id):
    """Đếm số lượt quẹt của một mã thẻ."""
    card_id = validate_card(card_id)

    count = 0

    for record in logs:
        if record[0] == card_id:
            count += 1

    return count


def busiest_hour(logs):
    """
    Tìm khung giờ có nhiều lượt quẹt nhất.
    Nếu bằng nhau, chọn khung giờ sớm hơn.
    Bộ nhớ phụ O(1) vì chỉ sử dụng 24 phần tử cố định.
    """
    if not logs:
        return None

    hour_counts = [0] * 24

    for record in logs:
        hour = record[1] // 60
        hour_counts[hour] += 1

    busiest = 0

    for hour in range(1, 24):
        if hour_counts[hour] > hour_counts[busiest]:
            busiest = hour

    return busiest, hour_counts[busiest]
