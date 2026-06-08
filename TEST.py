player = [
    {"id": 1, "name": "Nguyen Quang Hai", "battle": 5, "goal": 5, "assits": 4}
]

def list_player(players):
    print("Mã | Tên | Trận | Goal | Assists | Điểm hiệu suất | Phong độ")
    for p in players:
        performance = p["battle"] + (p["goal"] * 2) + (p["assits"] * 3)
        if performance < 15:
            status = "Cần thanh lý hoặc cho mượn"
        elif performance < 30:
            status = "Dự bị chiến lược!"
        elif performance < 50:
            status = "Trụ cột đẳng cấp"
        else:
            status = "Star!!!!"
        print("----- Cầu Thủ ---------")
        print(f'{p["id"]} | {p["name"]} | {p["battle"]} | {p["goal"]} | {p["assits"]} | {performance} | {status}')

def update_player(players):
    print("---- Tiếp Nhận Cầu Thủ -----")
    try:
        new_id = int(input("Nhập Id: ").strip())
    except ValueError:
        print("ID phải là số!")
        return
    for p in players:
        if p["id"] == new_id:
            print("Trùng ID rồi babe!!!")
            return
    new_name = input("Nhập tên cầu thủ: ").strip().title()
    try:
        new_battle = int(input("Nhập số trận đấu: ").strip())
        new_goal = int(input("Nhập số bàn thắng: ").strip())
        new_assits = int(input("Nhập số đường kiến tạo: ").strip())
    except ValueError:
        print("Lỗi định dạng")
        return

    if new_battle < 0 or new_goal < 0 or new_assits < 0:
        print("Không được nhập số âm!")
        return

    new_player = {
        "id": new_id,
        "name": new_name,
        "battle": new_battle,
        "goal": new_goal,
        "assits": new_assits
    }
    players.append(new_player)
    print("Đã thêm cầu thủ mới thành công!")
def upgrade_player(players):
    code = int(input("Nhập Id cần cập nhật: "))
    for p in players:
        if p["id"] == code:
            try:
                re_battle = int(input("Nhập lại trận đấu: ").strip())
                re_goal = int(input("Nhập lại bàn thắng: ").strip())
                re_assits = int(input("Nhập lại số đường kiến tạo: ").strip())
            except ValueError:
                print("Lỗi Định dạng! ")
                return
            p["battle"] = re_battle
            p["goal"] = re_goal
            p["assits"] = re_assits
            print(f"Cập nhật thành công cầu thủ {code}")
            break
    else:
        print("Không Hợp Lệ")
def delete_player(players):
    code = int(input("Nhập mã cầu thủ cần xóa: ").strip())
    for p in players:
        if p["id"] == code:
            players.remove(p)
            print(f"Đã đuổi cầu thủ {code}")
    else:
        print("Lỗi!!!!")
        return
def search_player(players):
    key = input("Nhập id hoặc tên cần tìm kiếm: ").strip().title()
    found = False
    for p in players:
        if key == str(p["id"]) or key in p["name"].title():
            performance = p["battle"] + (p["goal"] * 2) + (p["assits"] * 3)
        if performance < 15:
            status = "Cần thanh lý hoặc cho mượn"
        elif performance < 30:
            status = "Dự bị chiến lược!"
        elif performance < 50:
            status = "Trụ cột đẳng cấp"
        else:
            status = "Star!!!!"
        print("----- Cầu Thủ ---------")
        print(f'{p["id"]} | {p["name"]} | {p["battle"]} | {p["goal"]} | {p["assits"]} | {performance} | {status}')
        found = True
    if not found:
        print("Không tìm thấy cầu thủ này")
def statistical_player(players):
    print("--- Thống kê phân loại phong độ ---")
    stats = {"Star!!!!":0, "Trụ cột đẳng cấp":0, "Dự bị chiến lược!":0, "Cần thanh lý hoặc cho mượn":0}
    for p in players:
        performance = p["battle"] + (p["goal"] * 2) + (p["assits"] * 3)
        if performance < 15:
            stats["Cần thanh lý hoặc cho mượn"] += 1
        elif performance < 30:
            stats["Dự bị chiến lược!"] += 1
        elif performance < 50:
            stats["Trụ cột đẳng cấp"] += 1
        else:
            stats["Star!!!!"] += 1
    for k,v in stats.items():
        print(f"{k}: {v} cầu thủ")
def evaluate_performance(p):
    performance = p["battle"] + (p["goal"] * 2) + (p["assits"] * 3)
    if performance < 15:
        status = "Cần thanh lý hoặc cho mượn"
    elif performance < 30:
        status = "Dự bị chiến lược!"
    elif performance < 50:
        status = "Trụ cột đẳng cấp"
    else:
        status = "Star!!!!"
    return performance, status

def evaluate_player(players):
    print("--- ĐÁNH GIÁ PHONG Độ ---")
    for p in players:
        perf, status = evaluate_performance(p)
        print(f'{p["id"]} | {p["name"]} | Trận: {p["battle"]} | Goal: {p["goal"]} | Assists: {p["assits"]} | Điểm: {perf} | {status}')

def main():
    while True:
        print("""
1. Hiển thị danh sách cầu thủ
2. Tiếp Nhận Cầu Thủ Mới
3. Cập nhật thông tin và chỉ số
4. Xóa cầu thủ (Thanh lý hợp đồng)
5. Tìm kiếm cầu thủ
6. Thống kê phong độ
7. Đánh Giá Phong độ
8. Thoát Chương Trình
""")
        try:
            choice = int(input("Chọn 1 - 8: "))
        except ValueError:
            print("Lỗi định dạng!")
            continue
        match choice:
            case 1:
                list_player(player)
            case 2:
                update_player(player)
            case 3:
                upgrade_player(player)
            case 4:
                delete_player(player)
            case 5:
                search_player(player)
            case 6:
                statistical_player(player)
            case 7:
                evaluate_player(player)
            case 8:
                print("Leaving.........")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()
