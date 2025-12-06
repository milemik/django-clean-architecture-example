from django.urls import path
from interface.web.foo.views import say_foo_view


app_name = "foo"

urlpatterns = [
    path("", say_foo_view, name="say_foo"),
]
