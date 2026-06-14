from datetime import datetime
from datetime import timedelta
def evaluate_flex_time(records: list) -> None:

    for employee in records:

        try:
            time_in = datetime.strptime(employee['times'][0], "%H:%M")
            time_out = datetime.strptime(employee['times'][1], "%H:%M")


            time_valid = datetime.strptime("10:00", "%H:%M")

            if time_in > time_valid:
                print(f'{employee['id']} - Vi phạm: Đến muộn quá 90 phút')
                continue
            
            total_time = time_out - time_in
            

            if total_time < timedelta(hours=9):
                print(f'{employee['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ')
            else:
                print(f'{employee['id']} - Hợp lệ: Hoàn thành ca làm việc')
            


        except TypeError:
            print(f'{employee['id']} chưa check-out')
            continue