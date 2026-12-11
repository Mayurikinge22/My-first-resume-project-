from django.shortcuts import render


def home(request):
    return render(request, 'index.html')


def gen_resume(request):
    if request.method == 'POST':
        data = request.POST.dict()
        data.pop('csrfmiddlewaretoken', None)
        return render(request, 'resume.html', data)
    return render(request, 'index.html')
