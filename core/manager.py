def check_duplicate_id(flight_id: str, flight_list: list) -> bool:
    """Hàm trợ giúp (Helper Function) kiểm tra trùng lặp mã chuyến bay."""
    clean_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == clean_id:
            return True
    return False


def add_new_flight(flight_list: list) -> list:
    """Chức năng 2: Tiếp nhận và chuẩn hóa chuyến bay mới từ bàn phím."""
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id_input = input("Nhập mã chuyến bay: ").strip().upper()

    # Bẫy 1: Chặn ngay lập tức nếu mã chuyến bay đã tồn tại
    if check_duplicate_id(flight_id_input, flight_list):
        print(f"Lỗi: Mã chuyến bay '{flight_id_input}' đã tồn tại trên hệ thống!")
        return flight_list

    # Nhập số lượng hành khách
    while True:
        try:
            passengers = int(input("Nhập số lượng hành khách: "))
            if passengers < 0:
                print("Số lượng hành khách không được âm. Vui lòng nhập lại!")
                continue
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

    # Bẫy 2: Kiểm tra định dạng thời gian cất cánh
    from datetime import datetime
    while True:
        depart_time_str = input(
            "Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): "
        ).strip()
        try:
            # Nếu ép kiểu lỗi, Python sẽ tự động ném ra ValueError
            datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
            break
        except ValueError:
            print(
                "Sai định dạng thời gian! Vui lòng nhập đúng chuẩn "
                "YYYY-MM-DD HH:MM:SS"
            )

    # Nhập số phút bay
    while True:
        try:
            duration_min = int(input("Nhập số phút bay: "))
            if duration_min <= 0:
                print("Số phút bay phải lớn hơn 0. Vui lòng nhập lại!")
                continue
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

    # Thêm bản ghi mới vào danh sách gốc
    new_flight = {
        "flight_id": flight_id_input,
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }
    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id_input} thành công!")
    return flight_list