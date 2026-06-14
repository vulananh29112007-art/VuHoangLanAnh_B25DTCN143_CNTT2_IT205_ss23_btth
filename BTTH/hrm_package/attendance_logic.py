
def clock_in(records: list) -> None:

    id = input('Nhập mã nhân viên: ').strip().upper()

    for employee in records:
        if id == employee['id']:
            print('Mã nhân viên không được trùng')
            return
        
    name = input('Nhập tên nhân viên: ').title()

    time_in = input('Nhập giờ vào (HH:MM): ')

    records.append({
        'id': id,
        'name': name,
        'times' : (time_in, None)    
    })
    print(f'Thành công: Đã ghi nhận {id} chấm công vào lúc {time_in}!')

def clock_out(records: list) -> None:

    id = input('Nhập mã nhân viên: ').strip().upper()

    found_employee = None
    for employee in records:
        if id == employee['id']:
            found_employee = employee
            break
    if not found_employee:
        print('Không tìm thấy nhân viên ')
        return
    
    time_out = input('Nhập giờ ra (HH:MM): ')
        
    time_in = found_employee['times'][1]

    found_employee['times'] = (time_in, time_out)

    print(f'Thành công: Đã ghi nhận {id} kêt thúc làm việc vào lúc {time_out}!')

