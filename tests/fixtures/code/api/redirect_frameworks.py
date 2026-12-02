def django_login(request):
    return HttpResponseRedirect(request.GET.get("next"))

def django_move(request):
    return HttpResponsePermanentRedirect(request.GET["to"])

async def fastapi_style(request):
    return RedirectResponse(request.query_params["next"])

async def fastapi_keyword(request):
    return RedirectResponse(url=request.query_params["next"])

def fixed_django(request):
    return HttpResponseRedirect("/home")

def fixed_fastapi(request):
    return RedirectResponse(url="/")

def same_page(request):
    return HttpResponseRedirect(request.path)

async def named_route(request):
    return RedirectResponse(request.url_for("home"))

def django_keyword(request):
    return HttpResponseRedirect(redirect_to=request.GET["next"])

async def status_first(request):
    return RedirectResponse(status_code=302, url=request.query_params["next"])

def view_args(request):
    return redirect("profile", request.GET["id"])

async def fixed_with_status(request):
    return RedirectResponse(url="/", status_code=303)
