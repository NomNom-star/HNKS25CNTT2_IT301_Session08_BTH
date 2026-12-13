"""Bảng tin thông báo khóa học của Rikkei Learn (bài thực hành về nhà, Session 08).

Thông báo mới nhất đứng đầu (head), cũ nhất đứng cuối (tail).
Chạy thử: python bang_tin.py
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value          # mã thông báo, ví dụ "TB101"
        self.next = next


class NoticeBoard:
    """Danh sách liên kết đơn có head, tail và size (số thông báo đang hiện)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def post(board, notice_id):
    """Đăng thông báo mới lên đầu bảng tin trong O(1)."""
    node = Node(notice_id, board.head)
    board.head = node
    if board.tail is None:
        board.tail = node
    board.size += 1


def latest(board, k):
    """Trả list mã của tối đa k thông báo đầu bảng tin, theo thứ tự; không làm đổi bảng tin."""
    result = []
    current = board.head
    while current is not None and len(result) < k:
        result.append(current.value)
        current = current.next
    return result


def pin(board, notice_id):
    """Ghim thông báo đầu tiên có mã notice_id lên đầu bảng tin."""
    if board.head is None:
        return False

    if board.head.value == notice_id:
        return True

    prev = board.head
    current = board.head.next
    while current is not None:
        if current.value == notice_id:
            prev.next = current.next
            if current is board.tail:
                board.tail = prev
            current.next = board.head
            board.head = current
            return True
        prev = current
        current = current.next

    return False


def archive_old(board, keep):
    """Giữ lại keep thông báo đầu bảng tin, cắt phần còn lại."""
    removed = []
    if keep >= board.size:
        return removed

    if keep <= 0:
        current = board.head
        while current is not None:
            removed.append(current.value)
            current = current.next
        board.head = None
        board.tail = None
        board.size = 0
        return removed

    current = board.head
    count = 1
    while count < keep:
        current = current.next
        count += 1

    removed_node = current.next
    current.next = None
    board.tail = current
    while removed_node is not None:
        removed.append(removed_node.value)
        removed_node = removed_node.next

    board.size = keep
    return removed


# Phần B: ghi Big-O thời gian dạng "O(1)", "O(n)", "O(n²)" (hoặc "O(n^2)"), n là số thông báo trên bảng tin.
ANSWERS = {
    "post": "O(1)",
    "pin_xau_nhat": "O(n)",
    "archive_old": "O(n)",
    "list_post_dau": "O(n)",
}


if __name__ == "__main__":
    board = NoticeBoard()
    for nid in ["TB101", "TB102", "TB103", "TB104", "TB105"]:
        post(board, nid)
    print(board.to_text(), "| size:", board.size)
    print("3 tin mới nhất:", latest(board, 3))
    print("ghim TB101:", pin(board, "TB101"), "|", board.to_text(), "| tail:", board.tail.value)
    print("lưu trữ:", archive_old(board, 2), "|", board.to_text(), "| size:", board.size)
