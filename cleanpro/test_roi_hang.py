"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
import pytest
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG01")
    q.enqueue("DG02")
    q.enqueue("DG03")

    assert q.roi_hang("DG03") is True
    q.enqueue("DG04")

    assert q.dequeue() == "DG01"
    assert q.dequeue() == "DG02"
    assert q.dequeue() == "DG04"
    with pytest.raises(IndexError):
        q.dequeue()


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG01")
    q.enqueue("DG02")

    assert q.roi_hang("DG01") is True
    assert q.dequeue() == "DG02"
    with pytest.raises(IndexError):
        q.dequeue()