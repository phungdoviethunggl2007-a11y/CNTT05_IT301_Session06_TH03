
# Phân tích và thiết kế: Dọn đơn Pharmacity

## 1. Input / Output
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh sách | Không cần nhập | Hiển thị mã đơn, trạng thái, số tiền và tổng số đơn | `Chưa có đơn nào.` nếu danh sách rỗng |
| Nhận đơn | Mã đơn (chuỗi), số tiền (chuỗi) | `Đã nhận đơn thành công.` | `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`; `Lỗi: Số tiền phải là số nguyên dương` |
| Hủy đơn | Mã đơn (chuỗi) | `Đã hủy n đơn.` | `Lỗi: Không có đơn PCxxxx đang chờ` |
| Dọn đơn hủy | Lựa chọn (chuỗi) | `Đã bỏ n đơn hủy. Còn m đơn.` | `Lựa chọn không hợp lệ.` |
| Gộp đơn trùng | Lựa chọn (chuỗi) | `Đã gộp n đơn trùng. Còn m đơn.` | `Lựa chọn không hợp lệ.` |
| Đảo danh sách | Lựa chọn (chuỗi) | `Đã đảo thứ tự danh sách.` | `Lựa chọn không hợp lệ.` |
| Thoát | Lựa chọn (chuỗi) | `Đã chốt danh sách đơn. Tạm biệt!` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình
```text
BẮT ĐẦU
   |
   v
Khởi tạo danh sách đơn
   |
   v
Hiển thị menu chính
   |
   v
Nhập lựa chọn
   |
   +---- 1: Xem danh sách đơn
   |
   +---- 2: Nhận đơn
   |        |
   |        v
   |    Kiểm tra mã và số tiền
   |        |
   |        v
   |    Thêm đơn mới nếu hợp lệ
   |
   +---- 3: Hủy đơn
   |        |
   |        v
   |    Tìm đơn đang chờ
   |        |
   |        v
   |    Chuyển trạng thái MOI thành HUY
   |
   +---- 4: Dọn danh sách
   |        |
   |        +---- 1: Bỏ đơn HUY
   |        +---- 2: Gộp đơn trùng liền nhau
   |        +---- 3: Đảo thứ tự
   |
   +---- 5: Thoát chương trình
            |
            v
          KẾT THÚC
```

## 3. Chạy tay compact()
**Danh sách ban đầu:**
| Chỉ số | Mã đơn | Trạng thái |
|---:|---|---|
| 0 | PC1001 | MOI |
| 1 | PC1002 | HUY |
| 2 | PC1003 | MOI |
| 3 | PC1003 | MOI |
| 4 | PC1004 | HUY |
| 5 | PC1005 | MOI |
| 6 | PC1005 | MOI |
| 7 | PC1005 | MOI |
| 8 | PC1006 | MOI |
**Bảng chạy tay:**
| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---:|---:|---|---:|
| 0 | 0 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 | 1 | Không đổi | 0 |
| 2 | 1 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 3 | 2 | Không đổi | 0 |
| 4 | 3 | Không đổi | 0 |
| 5 | 3 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006 | 2 |
| 6 | 4 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006 | 2 |
| 7 | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006 | 2 |
| 8 | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004 | 2 |

**Kết quả:** 7 đơn MOI ở đầu, 2 đơn HUY ở cuối. Thứ tự các đơn trong từng nhóm được giữ nguyên.
## 4. remove trong vòng lặp và dồn tại chỗ
| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Có thể phải dịch nhiều phần tử sau mỗi lần xóa; trường hợp xấu nhất tổng cộng O(n²) | O(n²) |
| Dồn tại chỗ | Mỗi phần tử được duyệt một lần, chỉ ghi lại vị trí cần thiết | O(n) |
### Kết luận
- Dùng remove() trong vòng lặp có thể làm chương trình chậm khi danh sách lớn.
- Dồn tại chỗ chỉ cần một lượt duyệt, không tạo danh sách mới.
- Với 200.000 đơn, dồn tại chỗ hiệu quả hơn đáng kể.
