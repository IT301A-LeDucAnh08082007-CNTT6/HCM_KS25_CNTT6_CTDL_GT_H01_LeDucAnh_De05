"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục glowhair: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("KH01")
    q.enqueue("KH02")
    q.enqueue("KH03")

    assert q.roi_hang("KH03") is True
    assert q.to_list() == ["KH01", "KH02"]
    assert q.size() == 2

    q.enqueue("KH04")
    assert q.to_list() == ["KH01", "KH02", "KH04"]
    assert q.size() == 3
    assert q.dequeue() == "KH01"
    assert q.dequeue() == "KH02"
    assert q.dequeue() == "KH04"


def test_roi_khach_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("KH01")
    q.enqueue("KH02")

    assert q.roi_hang("KH01") is True
    assert q.to_list() == ["KH02"]
    assert q.size() == 1
    assert q.dequeue() == "KH02"
