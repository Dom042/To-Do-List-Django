from django.shortcuts import render, redirect, get_object_or_404
from .models import Item

# Create your views here.
def home(request):

    items = Item.objects.all().order_by("-date")

    context = {
        "items" : items,
    }

    return render(request, 'index.html', context)


def add_items(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        item = Item.objects.create(title=title, description=description)

        return redirect("home")

    return render(request, "add_element.html")


def edit_item(request, id):

    item = Item.objects.get(id=id)

    context = {"item": item}

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        item.title = title
        item.description = description
        item.save()

        return redirect("home")

    return render(request, "edit_element.html", context)


def delete_item(request, id):
    item = get_object_or_404(Item, id=id)
    item.delete()
    return redirect("home")
