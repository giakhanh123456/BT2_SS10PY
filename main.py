playlists = ["Shape of You", "Blinding Lights", "Perfect"]

while True:
    print("========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("==================================================")
    choice = int(input("Nhập lựa chọn của bạn: "))

    if choice == 1:
        print("--- THÊM BÀI HÁT ---")
        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí cụ thể")
        nested_choice = int(input("Nhập lựa chọn: "))
        
        song_inp = input("Nhập tên bài hát: ").strip() 
        
        if nested_choice == 2:
            idx_ins = int(input("Nhập vị trí muốn chèn (bắt đầu từ vị trí số 0): "))
            if 0 <= idx_ins <= len(playlists):
                playlists.insert(idx_ins, song_inp)
                print(f"Đã chèn bài hát '{song_inp}' vào vị trí {idx_ins}.")
            else:
                print("Vị trí chèn không hợp lệ!")
        else:
            playlists.append(song_inp)
            print(f"Đã thêm bài hát '{song_inp}' vào cuối danh sách.")

    elif choice == 2:
        print("--- DANH SÁCH PHÁT ---")
        if not playlists:
            print("Danh sách phát hiện tại đang trống.")
        else:
            for i, song in enumerate(playlists):
                print(f"{i + 1}. {song}")
        print(f"Tổng số bài hát: {len(playlists)}")

    elif choice == 3:
        print("--- XOÁ BÀI HÁT ---")
        if not playlists:
            print("Danh sách trống, không có bài hát để xóa!")
            continue
            
        print("1. Xóa theo tên bài hát")
        print("2. Xóa theo số thứ tự")
        nested_choice = int(input("Nhập lựa chọn: "))
        
        if nested_choice == 1:
            song_inp = input("Nhập tên bài hát cần xóa: ").strip()
            if song_inp in playlists:
                playlists.remove(song_inp)
                print(f"Đã xóa bài hát '{song_inp}' thành công.")
            else:
                print("Không tìm thấy bài hát")
                
        elif nested_choice == 2:
            song_inp = int(input("Nhập số thứ tự bài hát cần xóa: "))
            if 1 <= song_inp <= len(playlists):
                removed_song = playlists.pop(song_inp - 1)
                print(f"Đã xóa bài hát '{removed_song}' thành công.")
            else:
                print("Số thứ tự không hợp lệ!")

    elif choice == 4:
        print("--- SẮP XẾP VÀ TRÍCH XUẤT ---")
        if not playlists:
            print("Danh sách trống, không thể thực hiện sắp xếp hay trích xuất!")
            continue
            
        print("1. Sắp xếp danh sách phát theo thứ tự A-Z")
        print("2. Trích xuất top 3 bài hát đầu tiên")
        nested_choice = int(input("Nhập lựa chọn: "))
        
        if nested_choice == 1:
            playlists.sort()
            print("Đã sắp xếp danh sách phát theo thứ tự từ A đến Z.")
            
        elif nested_choice == 2:
            print("--- TOP 3 BÀI HÁT ĐẦU TIÊN ---")
            top_songs = playlists[:3]
            for i, song in enumerate(top_songs):
                print(f"{i + 1}. {song}")

    elif choice == 5:
        print("Thoát chương trình. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")