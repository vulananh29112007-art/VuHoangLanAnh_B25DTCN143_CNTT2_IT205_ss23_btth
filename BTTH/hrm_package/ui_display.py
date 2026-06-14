from tabulate import tabulate

def display_records(records: list) -> None:

    if len(records) == 0:
        print('Danh sách hiện đang trống !')
        return
    
    print(tabulate(
                    [
                        [
                            r['id'], 
                            r['name'], 
                            r['times'][0], 
                            r['times'][1] if not r['times'][1] is None else 'Đang làm việc'
                        ] 
                            for r in records
                    ], 
                   headers=['Mã NV', 'Tên nhân viên', 'Giờ vào', 'Giờ ra'],
                   tablefmt='github'
                   )
            )
    