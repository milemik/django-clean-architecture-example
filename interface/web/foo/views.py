from django.http import HttpRequest, HttpResponse, JsonResponse


def say_foo_view(request: HttpRequest) -> HttpResponse:
    content = "test"
    return JsonResponse({"content": content})
