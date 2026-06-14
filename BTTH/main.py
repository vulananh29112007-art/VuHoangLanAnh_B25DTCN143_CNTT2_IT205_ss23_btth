from hrm_package import ui_display
from hrm_package import attendance_logic
from hrm_package import time_calc
attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, # Đang làm việc, chưa chấm công ra
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]

if __name__ == '__main__':

    while True:

        print('''
=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===
1. Xem bảng chấm công ngày
2. Chấm công Vào (Clock-in)
3. Chấm công Ra (Clock-out)
4. Đánh giá vi phạm
5. Thoát chương trình 
================================================= 
''')
        try:
            choice = int(input('Chọn chức năng (1 - 5): '))
        except ValueError:
            print('LỖI - Lựa chọn phải là số !')
            continue

        match choice:

            case 1:
                ui_display.display_records(attendance_book)
            case 2:
                attendance_logic.clock_in(attendance_book)
            case 3:
                attendance_logic.clock_out(attendance_book)
            case 4:
                time_calc.evaluate_flex_time(attendance_book)
            case 5:
                print('Thoát chương trình...')
                break
            case _:
                print('Vui lòng nhập lại lựa chọn !')


        

        
        