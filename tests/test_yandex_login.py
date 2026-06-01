import pytest

from task_3.yandex_login import yandex_auth_by_phone

@pytest.mark.parametrize(
    "phone, timeout, expected_result",
    (
        ('9033422567', 5, 'Success'),
        ('111111111111', 5, 'Error phone number'),
        ('9999999999', 5, 'No Account Exist'),
        ('daadd24322', 5, 'In phone must be only digit symbols'),
    )
)

def test_yandex_auth_by_phone_with_params(phone, timeout, expected_result):
    assert yandex_auth_by_phone(phone, timeout) == expected_result