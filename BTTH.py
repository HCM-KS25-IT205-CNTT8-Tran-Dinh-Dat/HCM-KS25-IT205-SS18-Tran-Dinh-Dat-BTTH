inventory_list = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]



menu = ("""
-------------- QUẢN LÝ KHO HÀNG - GROCERY STORE --------------
--------------------------------------------------------------
1. Xem danh sách hàng tồn kho
2. Nhập thêm hàng hoá mới
3. Cập nhật số lượng tồn kho theo ID
4. Thoát chương trình
--------------------------------------------------------------
""")

def show_inventory(inventory_list):
    print("----- DANH SÁCH HÀNG TỒN KHO -----")
    print("ID     | Tên hàng hoá    | Số lượng tồn ")
    print("----------------------------------------")
    print("G01    | Gạo tẻ          | 50")
    print("G02    | Mì tôm          | 120")
    print("----------------------------------------")
    if inventory == []:
        print('Kho hàng hiện đang trống')


def add_item(inventory_list):
    if id_inventory == "" and name == "":
        id_inventory = input("Nhập mã hàng hoá: ")
        name = input("Nhập tên hàng hoá")
    elif quantity < 0:
        print("Số lượng nhập kho phải lớn hơn không ")
        quantity = input("Nhập số lượng tồn kho")
    else:
        print("Thêm hàng hoá vào kho thành công")


def update_quantity(inventory_list):
    if id_inventory == inventory_list["id"]:
        id_modify = input("Nhập mã hàng hoá cần sửa")



print(menu)
choice = input("Mời bạn nhập chức năng (1-4): ") 

match choice:
    case "1":
        print("Bạn chọn chức năng 1")
        add_item(inventory_list)
    case" 2":
        print("Bạn chọn chức năng 2")
        id_inventory = input("Nhập mã hàng hoá: ")
        name = input("Nhập tên hàng hoá")
        quantity = input("Nhập số lượng tồn kho")
        add_item(inventory_list)


    case "3":
        print("Bạn chọn chức năng 3")
        id_modify = input("Nhập mã hàng hoá cần sửa")
        quantity_new = input("Nhập số lượng hàng hoá cần sửa: ")
    case "4":
        print("""Cảm ơn bạn đã sử dụng phần mềm!
                 [Chương trình kết thúc]
        """)
    case _:
        print("Lựa chọn không hợp lệ.Vui lòng chọn từ 1-4")