class HashTable:
    def __init__(self, size=10):
        # Khởi tạo mảng chính với kích thước cố định
        self.size = size
        self.table = [[] for _ in range(self.size)]  # Mỗi ô là một danh sách liên kết

    def _hash_function(self, key):
        """Tính toán chỉ số từ khóa bằng hàm băm."""
        return hash(key) % self.size

    def insert(self, key, value):
        """
        Thêm một cặp key-value vào bảng băm.
        avarage case: O(1)
        worst case: O(n) -> trùng lặp key
        """
        index = self._hash_function(key)
        # Kiểm tra xem key đã tồn tại trong danh sách liên kết chưa
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value  # Cập nhật giá trị nếu key đã tồn tại
                return
        # Nếu chưa tồn tại, thêm cặp key-value mới
        self.table[index].append([key, value])

    def get(self, key):
        """Truy xuất giá trị dựa trên key."""
        index = self._hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]  # Trả về giá trị nếu tìm thấy key
        return None  # Trả về None nếu không tìm thấy

    def delete(self, key):
        """Xóa một cặp key-value dựa trên key."""
        index = self._hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                self.table[index].remove(pair)
                return True  # Trả về True nếu xóa thành công
        return False  # Trả về False nếu không tìm thấy key

    def display(self):
        """Hiển thị toàn bộ bảng băm."""
        for i, bucket in enumerate(self.table):
            print(f"Index {i}: {bucket}")
