import random
import secrets
import string

reset_token = "".join(random.choices(string.ascii_letters, k=32))
otp = random.randrange(100000, 999999)
api_key = "".join(random.sample(string.ascii_letters, 20))
session_id = random.getrandbits(128)
old_token = random.choice(words)
safe_token = secrets.choice(words)
system_token = "".join(random.SystemRandom().choice(chars) for _ in range(32))
password_length = random.randint(8, 16)
session_timeout = random.randrange(60, 120)
csrf_token = "".join(random.choices (chars, k=32))
tokenCount = random.randint(1, 5)
