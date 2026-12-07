## 1. Phân tích lỗi

### a. Chạy tay kịch bản với mã cũ

Ban đầu hàng chờ rỗng: []

| Thao tác | Hàng chờ |
|---|---|
| join("YC01") | [YC01] |
| join("YC02") | [YC01, YC02] |
| join("YC03") | [YC01, YC02, YC03] |
| join("YC04") | [YC01, YC02, YC03, YC04] |
| serve() | [YC01, YC02, YC03] |
| serve() | [YC01, YC02] |

Kết quả phục vụ là YC04 và YC03.

Nguyên nhân: Mã cũ sử dụng pop(), lấy phần tử cuối danh sách nên người đến sau lại được phục vụ trước.

Sau đó chương trình gọi position("YC04").

Do YC04 đã bị phục vụ và không còn trong hàng nên index() báo lỗi ValueError. Chương trình dừng tại đây.

### b. Sửa hàm serve()

Sử dụng:

```python
def serve(self):
    if len(self._items) == 0:
        return None
    return self._items.pop(0)
```

pop(0) lấy phần tử đầu tiên trong danh sách, đúng với quy định ai đến trước được phục vụ trước.

Độ phức tạp: O(n), vì sau khi xóa phần tử đầu tiên, các phần tử còn lại phải dịch sang trái.

- Với 300 người: cần dịch tối đa 299 phần tử.
- Với 200.000 người: cần dịch tối đa 199.999 phần tử.

Số lượng càng lớn thì thao tác càng tốn thời gian.

### c. Sửa hàm position()

Mã cũ:

```python
return self._items.index(code)
```

Nguyên nhân trả về số nhỏ hơn thực tế một đơn vị vì index() đếm vị trí từ 0, trong khi số thứ tự của hành khách bắt đầu từ 1.

Cách sửa:

```python
def position(self, code):
    if code in self._items:
        return self._items.index(code) + 1
    return None
```

Nếu mã không tồn tại trong hàng, hàm trả về None để tránh lỗi ValueError.

Độ phức tạp: O(n) trong trường hợp xấu nhất vì phải kiểm tra toàn bộ danh sách.

### d. Sửa hàm cancel()

Mã cũ:

```python
self._items.remove(code)
return True
```

Nguyên nhân: remove() báo lỗi ValueError nếu mã cần hủy không tồn tại trong danh sách.

Cách sửa:

```python
def cancel(self, code):
    if code in self._items:
        self._items.remove(code)
        return True
    return False
```

Nếu tìm thấy mã thì xóa và trả về True. Nếu không tìm thấy thì trả về False.

Độ phức tạp: O(n) trong trường hợp xấu nhất vì cần tìm mã trong danh sách.

## 2. Bốn bộ dữ liệu kiểm thử

### Test 1: Hàng chờ rỗng

- Dữ liệu: []
- serve() mong đợi: None
- position("YC01") mong đợi: None
- cancel("YC01") mong đợi: False
- size() mong đợi: 0

### Test 2: Hủy mã không tồn tại

- Dữ liệu: [YC01, YC02, YC03]
- cancel("YC09") mong đợi: False
- Hàng chờ sau khi hủy: [YC01, YC02, YC03]

### Test 3: Tìm mã đứng đầu

- Dữ liệu: [YC01, YC02, YC03]
- position("YC01") mong đợi: 1
- serve() mong đợi: YC01

### Test 4: Tìm và hủy mã đứng cuối

- Dữ liệu: [YC01, YC02, YC03]
- position("YC03") mong đợi: 3
- cancel("YC03") mong đợi: True
- Hàng chờ sau khi hủy: [YC01, YC02]

## 3. Kết luận

Đã sửa các lỗi trong lớp RideQueue:

- Sử dụng pop(0) để phục vụ đúng thứ tự.
- Kiểm tra hàng rỗng trước khi phục vụ.
- Cộng thêm 1 khi trả về vị trí.
- Kiểm tra mã tồn tại trước khi tìm hoặc hủy.
- Trả về None và False khi không tìm thấy mã.

Các thao tác position(), cancel() và serve() đều có độ phức tạp O(n) trong trường hợp xấu nhất.