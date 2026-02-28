from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from jobs.models import Job
from .models import Application

@login_required
def apply_job(request, job_id):
    if request.user.role != 'seeker':
        return redirect('job_list')

    job = get_object_or_404(Job, id=job_id)
    Application.objects.get_or_create(user=request.user, job=job)

    return redirect('job_list')