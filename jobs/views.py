from django.shortcuts import render
from .models import Job   # 👈 import Job model
from django.shortcuts import render, get_object_or_404
# Create your views here.

def home(request):
    return render(request, 'home.html')


def home(request):
    jobs = Job.objects.all().order_by('-created_at')  # latest first
    context = {
        'jobs': jobs
    }
    return render(request, 'home.html', context)

def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    context = {
        'job': job
    }
    return render(request, 'job_detail.html', context)


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from applications.models import Application
from .models import Job

@login_required(login_url='login')
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    # Prevent duplicate application
    if Application.objects.filter(user=request.user, job=job).exists():
        return redirect('already_applied', job_id=job.id)

    if request.method == 'POST':
        resume = request.FILES.get('resume')

        Application.objects.create(
            user=request.user,
            job=job,
            resume=resume
        )

        # ✅ REDIRECT after successful submit
        return redirect('application_success', job_id=job.id)

    return render(request, 'apply_job.html', {'job': job})
def application_success(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'application_success.html', {'job': job})


def already_applied(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'already_applied.html', {'job': job})

from django.contrib.auth.decorators import login_required
from applications.models import Application

@login_required(login_url='login')
def my_applications(request):
    applications = Application.objects.filter(user=request.user).select_related('job').order_by('-applied_at')

    return render(request, 'my_applications.html', {
        'applications': applications
    })
