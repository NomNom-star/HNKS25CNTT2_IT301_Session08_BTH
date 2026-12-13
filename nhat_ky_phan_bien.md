# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ........................................  Mã sinh viên: ........................

## Kết quả phản biện

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI ban đầu | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Hai phần tử khớp liền nhau; phần tử khớp ở cuối; mọi node đều khớp | `test_em_remove_all_adjacent_at_tail_updates_tail_and_size`, `test_em_remove_all_every_node` | Đỏ: pytest báo `assert 2 == 3` ở `test_em_remove_all_adjacent_at_tail_updates_tail_and_size`; bản AI bỏ sót phần tử khớp liền kề do vẫn dịch `prev` sau khi xóa. Test xóa mọi node đều khớp vẫn xanh. Với bộ 8 test, bản AI ban đầu có **2 failed, 6 passed** (lỗi còn lại là `oldest` trên bảng rỗng). | **Sửa** | Chỉ dịch `prev` khi node kế tiếp không bị xóa; sau vòng lặp cập nhật `tail` về node cuối còn lại. | Xanh |
| `count_with_prefix` | Bảng rỗng, prefix rỗng, không có phần tử khớp | `test_count_with_prefix` (có sẵn), `test_em_count_with_prefix_empty_prefix_and_no_match` | Xanh: hàm duyệt từ `head`, không thay đổi bảng và đếm đúng cả prefix rỗng. | **Giữ** | Không phát hiện lỗi; không cần sửa. | Xanh |
| `oldest` | Bảng có dữ liệu và bảng rỗng | `test_oldest` (có sẵn), `test_em_oldest_empty_board` | Đỏ: pytest báo `AttributeError: 'NoneType' object has no attribute 'value'` ở `test_em_oldest_empty_board`, vì bảng rỗng có `tail is None`. | **Sửa** | Kiểm tra `board.tail is None` trước; nếu đúng trả `None`, nếu không trả `board.tail.value`. | Xanh |

## Kết quả kiểm thử cuối cùng

`python -m pytest -q test_ai_bang_tin.py`: **8 passed** (4 test có sẵn và 4 test `test_em_`).

`python -m pytest -q test_bang_tin.py`: **8 passed**.

`python -m pytest -q`: **16 passed**.

## Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Bốn test ban đầu chưa kiểm tra các trường hợp xóa những phần tử khớp liền nhau ở cuối danh sách và gọi `oldest()` trên bảng rỗng. Vì vậy chúng chưa phát hiện lỗi cập nhật `tail`, bỏ sót node khi xóa liên tiếp và lỗi truy cập `None.value`.

## Câu lệnh đã gửi AI và chỗ em không đồng ý

- Câu lệnh: “Hãy viết ba hàm `remove_all`, `count_with_prefix`, `oldest` cho danh sách liên kết đơn có `head`, `tail`, `size`; xóa mọi node trùng mã và cập nhật đúng các con trỏ, trả `None` nếu bảng rỗng.”
- Chỗ không đồng ý và bằng chứng: Không đồng ý với khẳng định các test AI đều xanh là đủ để kết luận đúng. Test `test_em_remove_all_adjacent_at_tail_updates_tail_and_size` làm lộ việc bỏ sót node trùng liên tiếp và sai `tail`; `test_em_oldest_empty_board` làm lộ lỗi khi bảng rỗng. Em giữ `count_with_prefix` vì các trường hợp kiểm tra đều đúng.
