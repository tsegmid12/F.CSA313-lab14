from check_data import check

def test_bad_dataset_reports_each_error_class():
    _, problems=check('users-bad.csv')
    text=' '.join(p for _,p in problems)
    assert 'мужаас гадуур' in text and 'формат буруу' in text and 'давхардсан' in text and 'хоосон талбар' in text

def test_clean_dataset_has_twenty_rows_and_no_problems():
    rows,problems=check('users.csv')
    assert len(rows)==20 and problems==[]
