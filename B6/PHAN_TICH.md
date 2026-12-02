# Bài 6 - Sổ quỹ Circle K: phân tích và thiết kế

## 1. Input / Output

| Chức năng | Nhập vào | In ra khi hợp lệ | Các trường hợp báo lỗi |
|---|---|---|---|
| 1. Xem sổ | Chọn 1 (toàn bộ) hoặc 2 (k giao dịch gần nhất, nhập k) | Cách 1: mỗi dòng dạng GD001 / THU / 450.000đ kèm số dư sau giao dịch đó. Cách 2: k dòng cuối, dòng mới nhất in trước | k không phải số nguyên dương: "Lỗi: Số giao dịch phải là số nguyên dương". Chọn sai menu phụ: "Lựa chọn không hợp lệ." |
| 2. Ghi giao dịch | Loại (THU hoặc CHI, gõ chữ thường cũng được) và số tiền | "Đã ghi GD007. Số dư: ..." (mã tự tăng) | Loại sai, số tiền là 0 / âm / số thực / chữ, hoặc chi nhiều hơn số dư thì báo lỗi, sổ không bị đổi. Chi đúng bằng số dư thì vẫn được |
| 3. Báo cáo | Chọn 1 hoặc 2 | Cách 1: tổng thu, tổng chi, số dư. Cách 2: top 3 khoản chi lớn nhất | Chưa có khoản chi nào thì in "Chưa có khoản chi nào." |
| 4. Đo hiệu năng | Không | Bảng n, thời gian tính số dư (ms), getsizeof của list sổ (byte) | Không có |
| 5. Thoát | Không | "Chốt ca với số dư ... Tạm biệt!" | Gõ lựa chọn khác 1 đến 5 thì báo không hợp lệ rồi hỏi lại |

## 2. Luồng chạy

chạy chương trình với vòng lặp while vô hạn khi chưa chọn option 5, khi ghi giao dịch thì kiểm tra theo thứ tự: loại (thu or chi) => số tiền => enough tiền ko , nếu cả 3 valid thì approved vô sổ => ko bị lọc dính dữ liệu sai làm hỏng sổ; còn với top các khoảng chi thì lọc loại (CHI) ra 1 list ms , r dùng sorted để vẫn giữ thứ tự trong sổ và sổ gốc unchange

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng/trừ | Big-O | Với 40.000 giao dịch |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | n = n(n+1)/2 | O(n^2) | 800.020.000 phép tính  |
| Một lượt duyệt | n | O(n) | 40.000 phép tính |

## 4. Số đo

Máy đo: Python 3.14.5

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 0,82 | 173.016 |
| 40.000 | 1,84 (x2,1) | 351.064 |
| 80.000 | 3,81 (x2,1) | 711.960 |

- Nhận xét: 
- n tăng gấp đôi thì thời gian cũng tăng khoảng gấp đôi, nên balance là O(n). Nếu là O(n^2) thì phải thấy x4
- Kích thước list cũng tăng khoảng 2 lần vì Python cấp phát dư chỗ cho append
- Dữ liệu bấm chạy mỗi lần 1 khác nhưng nó cũng sẽ sai số trong khoảng tối đa 0,3 nên ko ảnh hưởng quá lớn đều sẽ là khoảng gấp đôi
