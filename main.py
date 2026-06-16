from core.logistics import display_flights_and_logistics
from core.manager import add_new_flight
from utils.time_helper import calculate_flight_eta
from utils.file_helper import create_aviation_log_dir


def main() -> None:
    """Hàm điều phối trung tâm: Quản lý vòng lặp menu tuần hoàn."""
    # Khởi tạo cơ sở dữ liệu chuyến bay ban đầu phục vụ hệ thống
    flights = [
        {
            "flight_id": "RA001", 
            "passengers": 154, 
            "depart_time": "2026-06-15 08:00:00", 
            "duration_min": 120
        },
        {
            "flight_id": "RA002", 
            "passengers": 85,  
            "depart_time": "2026-06-15 13:30:00", 
            "duration_min": 45
        }
    ]

    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        
        # Bẫy 4: Kiểm tra bẫy lỗi gõ ký tự lạ hoặc nhập chữ tại menu
        try:
            choice_input = input("Nhập lựa chọn của bạn: ").strip()
            if not choice_input:
                continue
                
            choice = int(choice_input)
            
            if choice == 1:
                display_flights_and_logistics(flights)
            elif choice == 2:
                flights = add_new_flight(flights)
            elif choice == 3:
                calculate_flight_eta(flights)
            elif choice == 4:
                create_aviation_log_dir()
            elif choice == 5:
                print("\nCảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            else:
                print("Lựa chọn không hợp lệ. Vui lòng nhập số trong khoảng từ 1-5!")
                
        except ValueError:
            print("Lỗi: Lựa chọn không hợp lệ! Vui lòng nhập lại từ 1-5.")


if __name__ == "__main__":
    main()