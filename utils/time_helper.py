from datetime import datetime, timedelta


def calculate_flight_eta(flight_list: list) -> None:
    """Chức năng 3: Tìm kiếm chuyến bay và tính thời gian hạ cánh dự kiến."""
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()

    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == search_id:
            target_flight = flight
            break

    if not target_flight:
        print(f"Không tìm thấy chuyến bay '{search_id}' trên hệ thống.")
        return

    # Chuyển chuỗi depart_time thành đối tượng datetime bằng strptime
    depart_datetime = datetime.strptime(
        target_flight["depart_time"], "%Y-%m-%d %H:%M:%S"
    )
    
    # Sử dụng timedelta cộng thêm số phút bay để tìm ra thời gian hạ cánh
    eta_datetime = depart_datetime + timedelta(
        minutes=target_flight["duration_min"]
    )

    # In kết quả ra màn hình điều phối
    print(f"-> Chuyến bay {search_id} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_datetime.strftime('%Y-%m-%d %H:%M:%S')}")