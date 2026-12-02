SESSION_COOKIE_SECURE = False
SESSION_COOKIE_HTTPONLY = False
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = True
app.config["SESSION_COOKIE_SECURE"] = False
app.config.update(SESSION_COOKIE_HTTPONLY=False)
resp.set_cookie("sid", sid, secure=False)
CSRF_COOKIE_HTTPONLY = False
CSRF_COOKIE_SECURE = not DEBUG
app.config.from_mapping({"SESSION_COOKIE_SECURE": False})
if SESSION_COOKIE_SECURE == False:
    pass
