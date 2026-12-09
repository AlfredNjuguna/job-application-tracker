from django.shortcuts import render, redirect, get_object_or_404
from .models import Application
from .forms import ApplicationForm
from django.db.models import Q
from django.core.paginator import Paginator

def index(request):
    query = request.GET.get('q')
    selected_status = request.GET.get('status')
    applications = Application.objects.all()

    if query:
        applications = applications.filter(Q(company__icontains=query) | Q(title__icontains=query))

    if selected_status:
        applications = applications.filter(status=selected_status)

    paginator = Paginator(applications, 5)
    page_obj = paginator.get_page(request.GET.get('page'))    

    return render(request, 'applications/index.html', {'applications':applications, 'query':query, 
                                                       'statuses':Application.Status.choices, 'selected_status':selected_status,
                                                       'total_applications':Application.objects.count(),
                                                       'applied':Application.objects.filter(status='applied').count(),
                                                       'interview':Application.objects.filter(status='interview').count(),
                                                       'offered':Application.objects.filter(status='offered').count(),
                                                       'rejected':Application.objects.filter(status='rejected').count(),
                                                       'applications':page_obj})

def add_application(request):

    if request.method == 'POST':
        form = ApplicationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('applications:index')

    else:
        form = ApplicationForm()        

    return render(request, 'applications/add_application.html', {'form':form})  

def edit_application(request, application_id):
    application = get_object_or_404(Application, id=application_id)

    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=application)  

        if form.is_valid():
            form.save()
            return redirect('applications:index')

    else:
        form = ApplicationForm(instance=application)

    return render(request, 'applications/edit_application.html', {'application':application, 'form':form} ) 

def delete_application(request, application_id):
    application = get_object_or_404(Application, pk=application_id)

    if request.method == 'POST':
        application.delete()
        return redirect('applications:index')

    return render(request, 'applications/delete_application.html', {'application':application})