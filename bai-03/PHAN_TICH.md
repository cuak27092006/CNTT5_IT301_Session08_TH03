### 1. Input và Output của từng chức năng

**Chức năng 1: Xem danh sách**
- Chọn 1: In toàn bộ danh sách và tổng số khách.
- Chọn 2: In tối đa 3 khách từ vị trí bắt đầu.
- Sai kiểu vị trí: Báo lỗi phải nhập số nguyên.
- Vị trí ngoài khoảng 1 đến n: Báo lỗi vị trí không hợp lệ.
- Menu phụ sai: Báo lựa chọn không hợp lệ.

**Chức năng 2: Khách đặt cọc**
- Nhập mã khách dạng KH và 3 chữ số.
- Hợp lệ: Thêm khách vào cuối danh sách và thông báo vị trí.
- Sai định dạng hoặc trùng mã: In thông báo lỗi tương ứng.

**Chức năng 3: Chèn khách ưu tiên**
- Nhập mã khách và vị trí từ 1 đến n + 1.
- Kiểm tra mã trước, sau đó kiểm tra vị trí.
- Hợp lệ: Chèn khách vào đúng vị trí và thông báo kết quả.
- Mã sai, trùng hoặc vị trí không hợp lệ thì báo lỗi.

**Chức năng 4: Hủy suất**
- Nhập vị trí cần xóa từ 1 đến n.
- Hợp lệ: Xóa khách tại vị trí đó và thông báo mã khách.
- Danh sách trống hoặc vị trí sai thì báo lỗi.

**Menu chính**
- Chọn từ 1 đến 5 để thực hiện chức năng.
- Từ 1 đến 4: Gọi chức năng tương ứng.
- Chọn 5: Thông báo đã lưu danh sách và thoát.
- Nhập sai: Báo lỗi và yêu cầu nhập lại.

### 2. Luồng chương trình

1. Tạo danh sách mẫu từ KH101 đến KH105 bằng `make_list`.
2. Dùng vòng lặp `while True` để hiển thị menu.
3. Nhập lựa chọn và gọi chức năng tương ứng.
4. Chọn 5 thì thoát chương trình.
5. Nếu nhập sai kiểu dữ liệu thì bắt `ValueError`, in lỗi và quay lại menu.

### 3. Sơ đồ con trỏ khi chèn và hủy

- **Chèn đầu:** Node mới trỏ đến head cũ, sau đó cập nhật head. Nếu danh sách rỗng thì tail cũng trỏ vào node mới.
- **Chèn giữa:** Tìm node đứng trước vị trí cần chèn, nối node mới vào giữa hai node.
- **Chèn cuối:** Cho tail cũ trỏ đến node mới rồi cập nhật tail.
- **Hủy cuối:** Tìm node đứng trước tail, cho next của nó bằng None rồi cập nhật tail.
- Nếu danh sách chỉ có một node thì khi xóa, cả head và tail đều bằng None.

### 4. Số node đi qua và Big-O

- `get(k)`: Phải duyệt từ đầu đến vị trí cần tìm, độ phức tạp O(n).
- `insert_at(k)`: Chèn đầu mất O(1), các vị trí khác tối đa O(n).
- `remove_at(k)`: Phải tìm node trước vị trí cần xóa, tối đa O(n).
- `page(k, 3)`: Tìm vị trí bắt đầu rồi lấy tối đa 3 node, độ phức tạp O(n).

### 5. So sánh với Python List khi chèn đầu

- **Python List:** Phải dịch chuyển toàn bộ phần tử sang phải để chèn vào đầu, độ phức tạp O(n).
- **Linked List:** Chỉ cần tạo node mới, nối với head cũ và cập nhật head, độ phức tạp O(1).

Vì vậy, Linked List chèn ở đầu nhanh hơn Python List.