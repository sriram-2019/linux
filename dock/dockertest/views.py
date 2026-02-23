from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.utils import timezone


def home(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "dockertest/home.html",
        {
            "title": "Hello, Django",
            "subtitle": "A clean, modern Hello World page running in Docker.",
            "now": timezone.now(),
        },
    )
