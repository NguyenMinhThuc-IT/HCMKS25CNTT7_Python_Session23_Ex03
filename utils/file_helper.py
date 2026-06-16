import os


def create_aviation_log_dir() -> None:
    """Chức năng 4: Khởi tạo an toàn thư mục lưu trữ nhật ký bay."""
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    dir_name = "aviation_logs"

    # Bẫy 3: Sử dụng os.path.exists() chặn lỗi FileExistsError trùng lặp
    if not os.path.exists(dir_name):
        print(f"[SYSTEM] Thư mục '{dir_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(dir_name)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print("[SYSTEM] Thư mục đã tồn tại, bỏ qua bước khởi tạo.")