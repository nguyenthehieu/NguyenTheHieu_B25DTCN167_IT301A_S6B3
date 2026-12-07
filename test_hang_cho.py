from hang_cho import RideQueue

# Kiểm tra hàng chờ mới tạo.
print("Muc 1: Hang cho rong")
q = RideQueue()
assert q.size() == 0
assert q.serve() == None
print("OK")

# Kiểm tra thêm yêu cầu và phục vụ theo thứ tự
print("Muc 2: Them va phuc vu")
q.join("YC01")
q.join("YC02")
assert q.size() == 2
assert q.serve() == "YC01"
assert q.serve() == "YC02"
assert q.size() == 0
print("OK")

# Kiểm tra tìm vị trí yêu cầu
print("Muc 3: Tim vi tri")
q.join("YC03")
q.join("YC04")
assert q.position("YC03") == 1
assert q.position("YC04") == 2
assert q.position("YC09") == None
print("OK")

# Kiểm tra hủy yêu cầu
print("Muc 4: Huy yeu cau")
assert q.cancel("YC03") == True
assert q.cancel("YC09") == False
assert q.size() == 1
assert q.serve() == "YC04"
print("OK")

print("\nDa hoan thanh cac muc kiem tra.")