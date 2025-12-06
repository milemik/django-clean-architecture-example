from django.urls import reverse


def test_foo_init(client) -> None:
    url = reverse("foo:say_foo")
    response = client.get(url)

    assert response.status_code == 200
    assert response.json() == {"content": "test"}
