"""Ba hàm tiện ích cho bảng tin (Phần C, AI-2)."""
from bang_tin import NoticeBoard


def remove_all(board, notice_id):
    """Xóa mọi thông báo có mã notice_id; cập nhật head, tail, size."""
    removed = 0
    while board.head is not None and board.head.value == notice_id:
        board.head = board.head.next
        board.size -= 1
        removed += 1

    if board.head is None:
        board.tail = None
        return removed

    prev = board.head
    while prev.next is not None:
        if prev.next.value == notice_id:
            prev.next = prev.next.next
            board.size -= 1
            removed += 1
        else:
            prev = prev.next

    if prev.next is None:
        board.tail = prev
    return removed


def count_with_prefix(board, prefix):
    """Đếm số thông báo có mã bắt đầu bằng prefix."""
    total = 0
    current = board.head
    while current is not None:
        if current.value.startswith(prefix):
            total += 1
        current = current.next
    return total


def oldest(board):
    """Trả mã thông báo cũ nhất; bảng tin rỗng thì trả None."""
    if board.tail is None:
        return None
    return board.tail.value


if __name__ == "__main__":
    print(NoticeBoard().to_text())
