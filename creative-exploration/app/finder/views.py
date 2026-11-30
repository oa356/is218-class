from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from .models import Bookmark, Service
from .search import lookup


class DisplayNameForm(forms.Form):
    display_name = forms.CharField(max_length=150)


def finder_view_mode(params):
    return "categories" if params.get("view") == "categories" else "search"


def finder_url(view_mode, query=None):
    params = {}
    if view_mode == "categories":
        params["view"] = view_mode
    if query is not None:
        params["q"] = query
    return reverse("home", query=params)


def signup(request):
    form = UserCreationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("login")
    return render(request, "form.html", {"form": form, "heading": "Create account"})


@never_cache
@login_required
def account(request):
    form = DisplayNameForm(
        request.POST if request.method == "POST" else None,
        initial={"display_name": request.user.first_name},
    )
    if request.method == "POST" and form.is_valid():
        request.user.first_name = form.cleaned_data["display_name"]
        request.user.save(update_fields=["first_name"])
        return redirect("home")
    return render(request, "form.html", {"form": form, "heading": "Edit display name"})


@never_cache
@login_required
def home(request):
    searched = "q" in request.GET
    query = request.GET.get("q", "")[:100]
    view_mode = finder_view_mode(request.GET)
    label, results = lookup(query, Service.objects.order_by("name"))
    saved = (
        Bookmark.objects.filter(owner=request.user)
        .select_related("service")
        .order_by("-saved", "-pk")
    )

    grouped = {}
    if view_mode == "categories":
        resources = results if searched else Service.objects.order_by("category", "name")
        for service in resources:
            grouped.setdefault(service.category, []).append(service)

    return render(request, "home.html", {
        "query": query,
        "searched": searched,
        "label": label,
        "results": results,
        "saved": saved,
        "view_mode": view_mode,
        "resource_groups": [
            {"category": category, "resources": resources}
            for category, resources in grouped.items()
        ],
        "search_url": finder_url("search", query if searched else None),
        "categories_url": finder_url("categories", query if searched else None),
    })


@never_cache
@login_required(redirect_field_name=None)
@require_POST
def save(request, pk):
    service = get_object_or_404(Service, pk=pk)
    _, created = Bookmark.objects.get_or_create(owner=request.user, service=service)
    if created:
        messages.success(request, f"{service.name} saved.")
    else:
        messages.info(request, f"{service.name} is already in your bookmarks.")

    query = request.POST.get("q")
    if query is not None:
        query = query[:100]
    return redirect(finder_url(finder_view_mode(request.POST), query))
