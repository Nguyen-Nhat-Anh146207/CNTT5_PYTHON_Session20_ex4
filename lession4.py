import logging


logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)


roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def calculate_actual_pay(player):
    """
    Tính lương thực nhận.
    """

    status = player["status"]
    salary = player["salary"]

    if status == "Benched":
        return salary * 0.5

    return salary


def display_roster(roster_list):
    """
    Hiển thị đội hình.
    """
    logging.info("Coach viewed the team roster.")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return
    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"
        name = player["name"]
        if status == "Benched":
            name += " [DỰ BỊ]"
        print(
            f"{player['player_id']:8}"
            f"{name:25}"
            f"{player['role']:15}"
            f"{player['salary']:10.1f}"
            f"{status}"
        )

def sign_player(roster_list):
    print("--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    for player in roster_list:
        if player["player_id"] == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return
    name = input("Nhập tên tuyển thủ: ").title()
    role = input("Nhập vị trí thi đấu: ").title()
    while True:
        try:
            salary = float( input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                raise ValueError
            break
        except ValueError:
            print("Lương phải là số dương. Vui lòng nhập lại.")
            logging.warning( "Failed to sign player - Invalid salary input")
    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
    )
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("--- CẬP NHẬT THÔNG TIN ---")

    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    target_player = None
    for player in roster_list:
        if player["player_id"] == player_id:
            target_player = player
            break
    if target_player is None:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"Tuyển thủ: {target_player['name']}")
    print(f"Lương hiện tại: {target_player['salary']}")
    print(f"Trạng thái: {target_player['status']}")

    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái")
    choice = input("Lựa chọn: ")
    if choice == "1":

        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    raise ValueError
                old_salary = target_player["salary"]
                target_player["salary"] = new_salary

                logging.info(
                    f"Updated player {player_id} salary "
                    f"from {old_salary} to {new_salary}")
                print("Cập nhật thành công.")
                break
            except ValueError:
                print("Lương phải lớn hơn 0.")

    elif choice == "2":
        print("1. Active")
        print("2. Benched")
        status_choice = input( "Nhập lựa chọn: ")

        if status_choice == "1":
            new_status = "Active"
        else:
            new_status = "Benched"

        old_status = target_player["status"]
        target_player["status"] = new_status

        logging.info(
            f"Updated player {player_id} status "
            f"from {old_status} to {new_status}" )
        print("Cập nhật thành công.")

def generate_payroll_report(roster_list):
    print("--- BÁO CÁO QUỸ LƯƠNG ---")

    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    total_payroll = 0
    try:
        for player in roster_list:
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            print(
                player["player_id"],
                player["name"],
                player["status"],
                player["salary"],
                actual_pay
            )
        print( f"Tổng quỹ lương hàng tháng: {total_payroll}")
        logging.info( f"Generated monthly payroll report. Total: {total_payroll}")
    except KeyError as error:
        print( "Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        logging.error( f"Missing key while generating payroll report: {error}")


def main():

    while True:
        try:
            choice = int(input("""
===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
==================================================
Chọn chức năng (1-5):
"""))
        except ValueError:
            print("Vui lòng nhập số từ 1 đến 5.")
            continue
        match choice:
            case 1:
                display_roster(roster)
            case 2:
                sign_player(roster)
            case 3:
                update_player_status(roster)
            case 4:
                generate_payroll_report(roster)
            case 5:
                logging.info("System shutdown.")
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()