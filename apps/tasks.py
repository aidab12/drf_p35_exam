from django.tasks import task
from django.core.cache import cache


def register_key(phone):
    return f'register:{phone}'

@task
def send_sms_code(phone, code):
    is_new_request = cache.add(phone, "locked", timeout=60)

    if is_new_request:
        print(f"Отправляем SMS на номер {phone}: {code}")
    else:
        print("Слишком рано! Попробуйте через минуту.")

