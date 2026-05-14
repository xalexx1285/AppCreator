from app.core.security import get_password_hash, verify_password


def test_get_password_hash_does_not_store_plaintext_password():
    password = "correct-horse-battery-staple"

    password_hash = get_password_hash(password)

    assert password_hash != password
    assert isinstance(password_hash, str)
    assert len(password_hash) > 0


def test_verify_password_accepts_matching_password():
    password = "correct-horse-battery-staple"
    password_hash = get_password_hash(password)

    assert verify_password(password, password_hash) is True


def test_verify_password_rejects_wrong_password():
    password_hash = get_password_hash("correct-horse-battery-staple")

    assert verify_password("wrong-password", password_hash) is False


def test_get_password_hash_uses_unique_salts():
    password = "correct-horse-battery-staple"

    first_hash = get_password_hash(password)
    second_hash = get_password_hash(password)

    assert first_hash != second_hash
    assert verify_password(password, first_hash) is True
    assert verify_password(password, second_hash) is True
