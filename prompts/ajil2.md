AI-ийн нэр, загвар: ChatGPT Codex, GPT-6
Огноо: 2026-12-20

Prompt (raw, specification + code):
validators.py-ийн docstring нь бизнесийн specification, implementation нь шалгах объект. Тестээ одоогийн кодтой тааруулахгүй, specification-ийн дагуу pytest тест бич. Email-д яг нэг @, @-ийн дараа dot, @-ийн өмнө local хэсэг байх, test.com домэйныг хориглох шаардлагыг ялгаж тестэл. Password-ийн weak/medium/strong заагийг бас шалга.

AI хариу (raw):
```python
from validators import is_valid_email, password_strength

def test_email_accepts_single_at_dotted_domain(): assert is_valid_email('a@b.co') is True
def test_email_rejects_missing_at(): assert is_valid_email('abc.com') is False
def test_email_rejects_multiple_at(): assert is_valid_email('a@@b.com') is False
def test_email_rejects_domain_without_dot(): assert is_valid_email('a@localhost') is False
def test_email_rejects_empty_local_part(): assert is_valid_email('@b.com') is False
def test_email_rejects_test_domain(): assert is_valid_email('a@test.com') is False
def test_email_accepts_subdomain_of_test_domain(): assert is_valid_email('a@sub.test.com') is True
def test_password_short_is_weak(): assert password_strength('abc1234')=='weak'
def test_password_long_digits_and_letters_is_strong(): assert password_strength('abc12345')=='strong'
def test_password_long_without_digit_is_medium(): assert password_strength('abcdefgh')=='medium'
def test_password_long_without_letter_is_medium(): assert password_strength('12345678')=='medium'
```

Хүний шийдвэр: засахаас өмнө олон @, dot-гүй domain, хоосон local гэсэн гурван тест унасан; code defect гэж үзээд implementation зассан. `sub.test.com`-г зөвшөөрсөн нь specification зөвхөн яг `test.com` домэйныг хориглосонтой нийцнэ. Том/жижиг үсгийн зохицуулалт тодорхойгүй тул нэмэлт тест зохиогоогүй. Эдгээр кейс tests_ai/test_validators.py-д хадгалагдсан.

Code-only туршилтын prompt ба гаралт results/pytest-ai-code-only.txt болон tests_ai_code_only/test_validators.py-д. Тэр оролт specification өгөөгүй тул одоогийн алдаатай behavior-ийг зөв гэж авсан.
