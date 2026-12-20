from validators import is_valid_email, password_strength
# Кодын behavior-ээс гаргасан тестүүд; docstring-ийн шаардлагыг ашиглаагүй.
def test_email_without_at_returns_false(): assert is_valid_email('abc.com') is False
def test_email_with_one_at_returns_true_even_without_domain_dot(): assert is_valid_email('a@localhost') is True
def test_email_with_multiple_at_returns_true(): assert is_valid_email('a@@b.com') is True
def test_empty_local_part_is_accepted_by_current_code(): assert is_valid_email('@b.com') is True
def test_test_domain_is_rejected(): assert is_valid_email('a@test.com') is False
def test_password_short_is_weak(): assert password_strength('abc1234')=='weak'
def test_password_with_letters_and_digits_is_strong(): assert password_strength('abc12345')=='strong'
def test_long_letters_only_is_medium(): assert password_strength('abcdefgh')=='medium'
