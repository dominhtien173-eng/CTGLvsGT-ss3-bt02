
def make_logs():
    return [
        ["VT1024", 470],  # 07:50
        ["VT2048", 480],  # 08:00
        ["VT1024", 485],  # 08:05
        ["VT3001", 490],  # 08:10
        ["VT4096", 515],  # 08:35
        ["VT1024", 720],  # 12:00
        ["VT3001", 725],  # 12:05
        ["VT4096", 810]   # 13:30
    ]


def make_big_logs(n):
    logs = []

    for i in range(n):
        card = f"VT{i % 5000:04d}"
        minute = 470 + i

        logs.append([card, minute % 1440])

    return logs
