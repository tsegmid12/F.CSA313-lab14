"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

def test_u2_duplicate_id_for_another_person():
    assert any("U2" in why for _, why in check_uniqueness(rows_of(row(), row(firstname="Өөр"))))

def test_completeness_missing_is_found():
    from check_staff import check_completeness
    assert check_completeness(rows_of(row(email="")))

def test_completeness_clean_is_accepted():
    from check_staff import check_completeness
    assert check_completeness(rows_of(row())) == []

def test_validity_bad_email_is_found():
    from check_staff import check_validity
    assert check_validity(rows_of(row(email="bad")))

def test_validity_clean_boundary_values_are_accepted():
    from check_staff import check_validity
    assert check_validity(rows_of(row(updated_at="2024-09-01", ext_phone="0000", room="321а"))) == []

def test_consistency_latin_name_is_found():
    from check_staff import check_consistency
    assert check_consistency(rows_of(row(lastname="Baatar")))

def test_consistency_clean_hyphenated_cyrillic_is_accepted():
    from check_staff import check_consistency
    assert check_consistency(rows_of(row(lastname="Бат-Эрдэнэ"))) == []

def test_consistency_non_cyrillic_symbol_is_found():
    from check_staff import check_consistency
    assert check_consistency(rows_of(row(lastname="БатΩ")))

def test_accuracy_mismatched_unit_name_is_found():
    from check_staff import check_accuracy
    assert check_accuracy(rows_of(row(unit_name="Буруу")), {"U01": "Зөв"})

def test_accuracy_matching_reference_is_accepted():
    from check_staff import check_accuracy
    assert check_accuracy(rows_of(row()), {"U01": "Компьютерийн ухааны тэнхим"}) == []

def test_timeliness_old_date_is_found():
    from check_staff import check_timeliness
    assert check_timeliness(rows_of(row(updated_at="2024-08-31")))

def test_timeliness_threshold_date_is_accepted():
    from check_staff import check_timeliness
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []

def test_k_anonymity_singleton_is_returned():
    from check_staff import k_anonymity
    assert k_anonymity(rows_of(row())) == [2]

def test_k_anonymity_repeated_group_is_not_returned():
    from check_staff import k_anonymity
    assert k_anonymity(rows_of(row(), row(staff_id="S10002"))) == []
