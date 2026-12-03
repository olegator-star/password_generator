import random
import string


def generate_password(length: int = 12) -> str:
    """Сгенерировать случайный пароль заданной длины.

    Пароль состоит из букв верхнего и нижнего регистра, цифр и
    символов пунктуации и гарантированно содержит минимум одну
    заглавную букву, одну строчную букву, одну цифру и один символ.

    Args:
        length: длина пароля, не меньше 4.

    Returns:
        Строка с паролем.

    Raises:
        ValueError: если length меньше 4.
    """
    if length < 4:
        raise ValueError("length должен быть не меньше 4")

    pools = [
        string.ascii_uppercase,
        string.ascii_lowercase,
        string.digits,
        string.punctuation,
    ]

    # по одному обязательному символу из каждой группы
    password = [random.choice(pool) for pool in pools]

    # остальные символы — из общего набора
    all_chars = "".join(pools)
    password.extend(random.choice(all_chars) for _ in range(length - 4))

    random.shuffle(password)
    return "".join(password)


if __name__ == "__main__":
    print(generate_password())
    print(generate_password(16))