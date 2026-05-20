print("=== HE THONG NHAP LIEU NHAN SU ===")

for i in range(1, 4):

    print("\nNhap thong tin nhan vien thu", i)

    employee_id = (input("Nhap ma nhan vien: "))
    name = input("Nhap ho ten nhan vien: ")
    department = input("Nhap phong ban: ")

    # kiem tra du lieu rong
    if employee_id == "" or name == "":
        print("CảnH Báo: Ma nhan vien hoac ho ten khong duoc de trong")
    else:
        print("\n--- PHIEU HO SO NHAN SU ---")
        print("Ma nhan vien:", employee_id)
        print("Ho ten:", name)
        print("Phong ban:", department)
        print("---------------------------")

print("\nDa hoan thanh onboarding cho 3 nhan vien")