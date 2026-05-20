while True:
    status = 0
    client_name = input('Nhap ten: ').strip()
    client_birthdate = input('Nhap nam sinh: ')
    sick_day = input('Nhap so ngay bi benh: ')
    body_temp = input('Nhap nhiet do co the: ')
    examination_fee = input('Nhap chi phi kham: ')

    if client_name: 
        status +=1
    else:
        print("Tên không được để trống. Vui lòng nhập lại!")
        continue

    if client_birthdate > 1900 and client_birthdate< 2026:
        status +=1
    else:
        print("Vui lòng nhập lại!")
        continue

    if sick_day >=0:
        status+=1
    else:
        print("Vui lòng nhập lại!")
        continue
    if body_temp>= 30 and body_temp<=45:
        status+=1
    else:
        print("Vui lòng nhập lại!")
        continue
    if examination_fee>0:
        status+=1
    else:
        print("Vui lòng nhập lại!")
        continue

    if status == 5:
        break