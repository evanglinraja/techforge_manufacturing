from django.shortcuts import render, redirect,get_object_or_404
from .models import Part
from .forms import partform

def part_list(request):
    parts= Part.objects.all()
    return render(request, 'part/part_list.html', {'parts': parts})

def part_create(request):
    if request.method == 'POST':
        form= partform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('part_list')
    else:
        form= partform()
    return render(request, 'part/part_form.html', {'form': form})

def part_update(request, pk):
    part_instance = get_object_or_404(Part, pk=pk)
    if request.method == 'POST':
        form = partform(request.POST, instance=part_instance)
        if form.is_valid():
            form.save()
            return redirect('part_list')
    else:
        form = partform(instance=part_instance)
    return render(request, 'part/part_form.html', {'form': form})

def part_delete(request, pk):
    part_instance = get_object_or_404(Part, pk=pk)
    part_instance.delete()
    return redirect('part_list')
