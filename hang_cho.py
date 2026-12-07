class RideQueue:
    def __init__(self):
        self._items = []

    # Thêm yêu cầu vào cuối hàng
    def join(self, code):
        self._items.append(code)

    # Phục vụ người đứng đầu hàng
    def serve(self):
        if len(self._items) == 0:
            return None
        return self._items.pop(0)

    # Tìm vị trí của yêu cầu, đếm từ 1
    def position(self, code):
        if code in self._items:
            return self._items.index(code) + 1
        return None

    # Hủy yêu cầu
    def cancel(self, code):
        if code in self._items:
            self._items.remove(code)
            return True
        return False

    # Đếm số yêu cầu đang chờ
    def size(self):
        return len(self._items)

if __name__ == "__main__":
    # Chạy thử chương trình khi chạy trực tiếp tệp này.
    q = RideQueue()

    for code in ("YC01", "YC02", "YC03", "YC04"):
        q.join(code)

    print("Phục vụ:", q.serve(), q.serve())
    print("Vị trí của YC04:", q.position("YC04"))
    print("Vị trí của YC09:", q.position("YC09"))
    print("Hủy YC03:", q.cancel("YC03"), "| hủy YC09:", q.cancel("YC09"))
    print("Phục vụ:", q.serve(), "| tiếp:", q.serve(), "| còn lại:", q.size())
