player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (int(mmr) * 0.5)

def process_rewards(player_records):
    print("BẢNG TÍNH THƯỞNG RP")

    for record in player_records:
        name = record[0]

        try:
            matches = record[1]
            mmr = record[2]

            bonus = calculate_bonus(matches, mmr)
            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            print(f"{name}: Hồ sơ bị thiếu thông tin")
            continue

        except ValueError:
            print(f"{name}: Dữ liệu MMR không hợp lệ")
            continue

process_rewards(player_records)