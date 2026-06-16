import math


def display_flights_and_logistics(flight_list: list) -> None:
    """Chức năng 1: Duyệt và thống kê hậu cần nước khoáng dự phòng."""
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flight_list:
        print("Hiện tại chưa có chuyến bay nào trong lịch trình.")
        return

    for index, flight in enumerate(flight_list, start=1):
        # Cứ 10 hành khách cần 1 thùng nước, làm tròn lên bằng math.ceil
        water_boxes = math.ceil(flight["passengers"] / 10)
        
        print(
            f"{index}. Mã: {flight['flight_id']} | "
            f"Khởi hành: {flight['depart_time']} | "
            f"Số khách: {flight['passengers']:<3} | "
            f"Dự phòng: {water_boxes} thùng nước."
        )