def xem_viec(danh_sach):
    if not danh_sach:
        print("MÀY ĐANG RẤT RẢNH, KHÔNG CÓ VIỆC GÌ ĐỂ LÀM")
        return
    else:
        for i in range(len(danh_sach)):
            a=danh_sach[i]
            print(f"{i+1}.{a.get("name")}-{a.get("status")}")
def them_viec(danh_sach):
    new_viec= input("nhập 1 công việc mới:")
    if not new_viec:
        print("không được để trống")
    else:
        new_dict={"name":new_viec,"status":"chưa hoàn thành"}
        danh_sach.append(new_dict)
        print(f"đã thêm công việc{new_viec} vào hệ thống")
def hoan_thanh_viec(danh_sach):
    if not danh_sach:
        return
    else:
        try:
            stt=int(input("nhập số thứ tự công việc mày đã đã xong:"))
            index=stt-1
        except ValueError:
            print("mày vui lòng nhập 1 số có trong danh sách")
            return
        if index<0 or index>=len(danh_sach):
            print("mày vui lòng nhập 1 số có trong danh sách")
        else:
            danh_sach[index]["status"]="đã xong"
            print(f"\n✅ OK! Đã đánh dấu '{danh_sach[index]["name"]}' là [đã xong].")
cong_viec=[]
while True:
    print("---ỨNG DỤNG QUẢN LÝ CÔNG VIỆC---")
    try:
        a=int(input("chọn 1 để hiển thị danh sách \n chọn 2 để thêm công việc mới \n chọn 3 để đánh dấu đã xong 1 công việc \n chọn 4 để thoát ứng dụng"))
    except ValueError:
        print("vui lòng nhập đúng số 1,2,3,4 ")
        continue
    if a==1:
            xem_viec(cong_viec)
    elif a==2:
            while True:
                them_viec(cong_viec)
                try:
                    a2=int(input("chọn 1 để nhập thêm việc \n chọn phím bất kì để quay lại màn hình chính"))
                except ValueError:
                    break
                if a2==1:
                        continue
                    
                else:
                    break
            continue
    elif a==3:
            while True:
                hoan_thanh_viec(cong_viec)
                try:
                    a3=int(input("chọn 1 sửa thêm \n chọn phím bất kì để quay lại màn hình chính"))
                except ValueError:
                        break 
                if a3==1:
                    continue
                    
                else:
                    break

            continue
    elif a==4:
            print("---THOÁT ỨNG DỤNG---")       
            break 
    else:
            print("VUI LÒNG NHẬP ĐÚNG SỐ!!!")  