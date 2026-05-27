playlist = []

while True:
    print("========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("=================================================")
    # Kiểm tra nhập bằng .isdigit()
    choice_input = input("Nhập lựa chọn của bạn: ").strip()
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
        continue
        
    choice = int(choice_input)

    if choice == 1:
        print("--- THÊM BÀI HÁT ---")
        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí cụ thể")
        
        sub_choice_input = input("Nhập lựa chọn: ").strip()
        if not sub_choice_input.isdigit():
            print("Lựa chọn không hợp lệ.")
            continue
            
        sub_choice = int(sub_choice_input)
            
        if sub_choice == 1:
            song_name = input("Nhập tên bài hát: ").strip()
            playlist.append(song_name)
            print(f"Đã thêm '{song_name}' vào danh sách. (Tổng: {len(playlist)} bài)")
            
        elif sub_choice == 2:
            song_name = input("Nhập tên bài hát: ").strip()
            
            insert_idx_input = input("Nhập số thứ tự muốn chèn: ").strip()
            if not insert_idx_input.isdigit():
                print("Vị trí phải là một số nguyên dương.")
            else:
                insert_idx = int(insert_idx_input)
                # Kiểm tra giới hạn vị trí khi chèn
                if insert_idx < 1 or insert_idx > len(playlist) + 1:
                    print("Vị trí không hợp lệ.")
                else:
                    # Trừ 1 để khớp với index 0
                    playlist.insert(insert_idx - 1, song_name)
                    print(f"Đã chèn '{song_name}' vào vị trí {insert_idx}. (Tổng: {len(playlist)} bài)")
        else:
            print("Lựa chọn không hợp lệ.")

    elif choice == 2:
        # Kiểm tra danh sách rỗng
        if not playlist:
            print("Danh sách phát hiện đang trống!")
            continue
            
        print("--- DANH SÁCH PHÁT ---")
        for i, song in enumerate(playlist, start=1):
            print(f"{i}. {song}")
        print(f"Tổng số bài hát: {len(playlist)}")

    elif choice == 3:
        if not playlist:
            print("Danh sách phát hiện đang trống!")
            continue
            
        print("--- XÓA BÀI HÁT ---")
        print("1. Xóa theo tên bài hát")
        print("2. Xóa theo số thứ tự")
        
        sub_choice_input = input("Nhập lựa chọn: ").strip()
        if not sub_choice_input.isdigit():
            print("Lựa chọn không hợp lệ.")
            continue
            
        sub_choice = int(sub_choice_input)
            
        if sub_choice == 1:
            song_name = input("Nhập tên bài hát cần xóa: ").strip()
            # Kiểm tra bài hát có tồn tại không trước khi xóa
            if song_name in playlist:
                playlist.remove(song_name)
                print(f"Đã xóa bài hát '{song_name}' khỏi danh sách.")
            else:
                print("Không tìm thấy bài hát trong danh sách phát.")
                
        elif sub_choice == 2:
            del_idx_input = input("Nhập số thứ tự muốn xóa: ").strip()
            if not del_idx_input.isdigit():
                print("Vị trí phải là một số nguyên dương.")
            else:
                del_idx = int(del_idx_input)
                # Kiểm tra giới hạn vị trí khi xóa
                if del_idx < 1 or del_idx > len(playlist):
                    print("Vị trí không hợp lệ.")
                else:
                    deleted_song = playlist.pop(del_idx - 1)
                    print(f"Đã xóa bài hát '{deleted_song}' khỏi danh sách.")
        else:
            print("Lựa chọn không hợp lệ.")

    elif choice == 4:
        if not playlist:
            print("Danh sách phát hiện đang trống!")
            continue
            
        print("--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
        print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
        print("2. Hiển thị 3 bài hát đầu tiên")
        
        sub_choice_input = input("Nhập lựa chọn: ").strip()
        if not sub_choice_input.isdigit():
            print("Lựa chọn không hợp lệ.")
            continue
            
        sub_choice = int(sub_choice_input)
            
        if sub_choice == 1:
            playlist.sort()
            print("Danh sách đã được sắp xếp theo thứ tự A-Z.")
        elif sub_choice == 2:
            print("--- 3 BÀI HÁT ĐẦU TIÊN ---")
            top_3 = playlist[:3] 
            for i, song in enumerate(top_3, start=1):
                print(f"{i}. {song}")
        else:
            print("Lựa chọn không hợp lệ.")
    elif choice == 5:
        print("Thoát khỏi chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")