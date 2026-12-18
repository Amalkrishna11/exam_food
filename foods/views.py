
from django.shortcuts import render, redirect, get_object_or_404
from .models import Food
from .forms import FoodForm


def food_list(request):
    foods = Food.objects.all()
    return render(request, 'foods/food_list.html', {'foods': foods})


def food_create(request):
    form = FoodForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('food_list')

    return render(request, 'foods/food_form.html', {'form': form})


def food_details(request, pk):
    food = get_object_or_404(Food, pk=pk)
    return render(request, 'foods/food_details.html', {'food': food})


def food_update(request, pk):
    food = get_object_or_404(Food, pk=pk)
    form = FoodForm(request.POST or None, instance=food)

    if form.is_valid():
        form.save()
        return redirect('food_list')

    return render(request, 'foods/food_form.html', {'form': form})


def food_delete(request, pk):
    food = get_object_or_404(Food, pk=pk)

    if request.method == 'POST':
        food.delete()
        return redirect('food_list')

    return render(request, 'foods/food_confirm_delete.html', {'food': food})
