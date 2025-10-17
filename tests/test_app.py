from app.app import area

def test_area_basic():
    assert area(5) == 25.0

# Student ID last two digits: 64 -> perfect square (8*8)
def test_area_student_id_64():
    # ID: 100959264 -> k=64, side=8
    k = 64
    side = 8
    assert area(side) == k
