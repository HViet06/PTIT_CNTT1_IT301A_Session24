# PHÂN TÍCH VÀ THIẾT KẾ: KHUNG GIỜ ĐÔNG CHUYẾN CỦA BE

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp bẫy |
|---|---|---|---|
| Xem số chuyến từng giờ | Danh sách trips | In giờ và số chuyến tương ứng, cuối cùng in Có n giờ | Danh sách rỗng thì có 0 giờ |
| Khung giờ đông nhất | trips, k | Trả giờ bắt đầu và tổng chuyến lớn nhất | k không hợp lệ trả None; bằng nhau chọn khung sớm nhất |
| Khung giờ vắng nhất | trips, k | Trả giờ bắt đầu và tổng chuyến nhỏ nhất | k không hợp lệ trả None; bằng nhau chọn khung sớm nhất |
| Trung bình trượt | trips, k | Danh sách trung bình của từng khung, làm tròn 1 chữ số | k không hợp lệ trả danh sách rỗng |
| Thoát | Lựa chọn 5 | In Tạm biệt! | Chương trình kết thúc |

Dữ liệu mẫu có 24 phần tử, tương ứng với giờ 0 đến giờ 23.

Số giờ k phải là số nguyên từ 1 đến n. Nếu nhập sai, chương trình in:

`Lỗi: Số giờ phải là số nguyên từ 1 đến 24`

## 2. Luồng chương trình

1. Khởi tạo danh sách số chuyến bằng make_trips().
2. Hiển thị menu gồm 5 chức năng.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1, duyệt danh sách và in số chuyến từng giờ.
5. Nếu chọn 2, nhập k, kiểm tra dữ liệu, gọi busiest() và in khung đông nhất.
6. Nếu chọn 3, nhập k, kiểm tra dữ liệu, gọi quietest() và in khung vắng nhất.
7. Nếu chọn 4, nhập k, kiểm tra dữ liệu, gọi moving_average() và in các giá trị trung bình.
8. Nếu chọn 5, in Tạm biệt! và kết thúc.
9. Nếu lựa chọn không hợp lệ, in thông báo lỗi và quay lại menu.
10. Sau mỗi thao tác, tiếp tục hiển thị menu cho đến khi người dùng chọn thoát.

## 3. Các bước và lưu đồ của window_sums

### Các bước thực hiện

- B1: Kiểm tra k. Nếu k nhỏ hơn 1 hoặc lớn hơn số phần tử thì trả về danh sách rỗng.
- B2: Tính tổng của k phần tử đầu tiên.
- B3: Đưa tổng đầu tiên vào danh sách kết quả.
- B4: Trượt cửa sổ sang phải một vị trí.
- B5: Cộng phần tử mới đi vào cửa sổ và trừ phần tử cũ vừa rời khỏi cửa sổ.
- B6: Thêm tổng mới vào danh sách kết quả.
- B7: Lặp lại đến khi không còn cửa sổ nào.
- B8: Trả về danh sách tổng.

### Bảng chạy tay với k = 3

Dữ liệu đầu: [40, 25, 15, 10, 20, 60, ...]

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---:|---:|---:|
| 0h-2h | - | - | 80 |
| 1h-3h | 3h: 10 | 0h: 40 | 50 |
| 2h-4h | 4h: 20 | 1h: 25 | 45 |
| 3h-5h | 5h: 60 | 2h: 15 | 90 |
| 4h-6h | 6h: 180 | 3h: 10 | 260 |

Ví dụ tại khung 1h-3h:

Tổng mới = 80 + 10 - 40 = 50.

### Lưu đồ

```text
          BẮT ĐẦU
              |
       Kiểm tra k hợp lệ?
          /        \
       Không        Có
         |           |
     Trả []     Tính tổng k
         |       phần tử đầu
         |           |
         |      Lưu tổng đầu
         |           |
         |      Còn cửa sổ?
         |       /       \
         |     Có        Không
         |      |           |
         |  Cộng giờ mới   Trả kết quả
         |  Trừ giờ cũ        |
         |      |          KẾT THÚC
         |  Lưu tổng mới
         |      |
         |   Lặp lại
         |
      KẾT THÚC
```

## 4. Số khung và dấu so sánh trong busiest

Với n giờ và khung k giờ:

Số khung = n - k + 1, khi 1 <= k <= n.

Nếu k > n thì không có khung nào vì số giờ cần thiết lớn hơn số giờ dữ liệu đang có.

Ví dụ:
- n = 24, k = 1: có 24 khung.
- n = 24, k = 3: có 22 khung.
- n = 24, k = 24: có 1 khung.
- n = 24, k = 25: có 0 khung.

Trong busiest() sử dụng dấu `>` thay vì `>=`.

Lý do: Khi tổng mới bằng tổng lớn nhất hiện tại, không cập nhật kết quả. Như vậy khung xuất hiện trước được giữ lại.

Ví dụ k = 1:
- Giờ 8 có 510 chuyến.
- Giờ 18 cũng có 510 chuyến.

Kết quả phải là 8h-8h vì giờ 8 xuất hiện trước giờ 18.

Tương tự, quietest() sử dụng dấu `<` để giữ khung có tổng nhỏ nhất xuất hiện sớm nhất.

## 5. Số phép cộng và Big-O

Với n = 300.000 và k = 100.000:

### Cách cũ: Cộng lại từng khung

Có:

300.000 - 100.000 + 1 = 200.001 khung.

Mỗi khung cần cộng 100.000 phần tử.

Số phép cộng xấp xỉ:

200.001 x 100.000 = 20.000.100.000 phép cộng.

Độ phức tạp: O(n x k).

### Cách mới: Cửa sổ trượt

- Cộng k phần tử đầu tiên: 99.999 phép cộng.
- Mỗi bước trượt thực hiện một phép cộng phần tử mới và một phép trừ phần tử cũ.
- Có 200.000 lần trượt.

Tổng khoảng 499.999 phép toán cộng/trừ.

Độ phức tạp: O(n).

### Kết luận

Cửa sổ trượt giảm số phép toán rất lớn so với cách cộng lại từng khung. Thuật toán chỉ cần tính tổng ban đầu một lần, sau đó cập nhật bằng cách thêm giờ mới và bỏ giờ cũ. Bộ nhớ phụ O(n) để lưu danh sách kết quả.