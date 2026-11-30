
from quetthe import (
    make_logs,
    make_big_logs,
    validate_card,
    parse_time,
    format_time,
    get_latest_logs,
    add_swipe,
    count_card,
    busiest_hour
)


def test_make_logs():
    logs = make_logs()

    assert len(logs) == 8
    assert logs[0] == ["VT1001", 470]
    assert logs[-1] == ["VT4096", 810]

    print("PASS: make_logs")


def test_validate_card():
    assert validate_card("vt1024") == "VT1024"
    assert validate_card("VT1024") == "VT1024"

    invalid_cards = [
        "VT123",
        "VT12345",
        "AB1234",
        "VT12A4",
        "1024"
    ]

    for card in invalid_cards:
        try:
            validate_card(card)
            assert False, f"Mã thẻ {card} phải bị từ chối"
        except ValueError:
            pass

    print("PASS: validate_card")


def test_parse_time():
    assert parse_time("08:05") == 485
    assert parse_time("00:00") == 0
    assert parse_time("23:59") == 1439

    invalid_times = [
        "7:05",
        "24:00",
        "08:60",
        "08-30",
        "abc"
    ]

    for value in invalid_times:
        try:
            parse_time(value)
            assert False, f"Giờ {value} phải bị từ chối"
        except ValueError:
            pass

    print("PASS: parse_time")


def test_latest_logs():
    logs = make_logs()

    latest = get_latest_logs(logs, 3)

    assert latest == [
        ["VT4096", 810],
        ["VT3001", 725],
        ["VT1024", 720]
    ]

    assert len(get_latest_logs(logs, 100)) == 8

    try:
        get_latest_logs(logs, 0)
        assert False
    except ValueError:
        pass

    print("PASS: get_latest_logs")


def test_add_swipe():
    logs = make_logs()

    add_swipe(logs, "vt5000", "13:30")

    assert logs[-1] == ["VT5000", 810]

    try:
        add_swipe(logs, "VT5001", "13:00")
        assert False
    except ValueError:
        pass

    try:
        add_swipe(logs, "AB1234", "14:00")
        assert False
    except ValueError:
        pass

    print("PASS: add_swipe")


def test_count_card():
    logs = make_logs()

    assert count_card(logs, "VT1024") == 3
    assert count_card(logs, "vt1024") == 3
    assert count_card(logs, "VT9999") == 0

    print("PASS: count_card")


def test_busiest_hour():
    logs = make_logs()

    result = busiest_hour(logs)

    assert result == (8, 3)

    # Kiểm tra trường hợp hòa: phải chọn giờ sớm hơn.
    test_logs = [
        ["VT1001", 60],
        ["VT1002", 120],
        ["VT1003", 180],
        ["VT1004", 240]
    ]

    assert busiest_hour(test_logs) == (1, 1)

    assert busiest_hour([]) is None

    print("PASS: busiest_hour")


def test_big_logs():
    logs = make_big_logs(200000)

    assert len(logs) == 200000
    assert count_card(logs, "VT1024") > 0
    assert busiest_hour(logs) is not None

    print("PASS: make_big_logs với 200000 bản ghi")


def run_all_tests():
    print("===== BAT DAU KIEM TRA =====\n")

    test_make_logs()
    test_validate_card()
    test_parse_time()
    test_latest_logs()
    test_add_swipe()
    test_count_card()
    test_busiest_hour()
    test_big_logs()

    print("\n===== TAT CA KIEM TRA THANH CONG =====")


if __name__ == "__main__":
    run_all_tests()
