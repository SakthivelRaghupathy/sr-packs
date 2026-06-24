from sr_packs.generators import (
    generate_otp,
    generate_password,
    generate_api_key
)


def test_generate_otp():
    otp = generate_otp()

    assert len(otp) == 6
    assert otp.isdigit()


def test_generate_password():
    password = generate_password()

    assert len(password) >= 12


def test_generate_api_key():
    api_key = generate_api_key()

    assert len(api_key) == 32