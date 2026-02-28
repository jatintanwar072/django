from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Job
from .forms import JobForm

def job_list(request):
    jobs = Job.objects.all()

    location = request.GET.get('location')
    category = request.GET.get('category')

    if location:
        jobs = jobs.filter(location__icontains=location)
    if category:
        jobs = jobs.filter(category__icontains=category)

    return render(request, 'jobs/job_list.html', {'jobs': jobs})

@login_required
def post_job(request):
    if request.user.role != 'employer':
        return redirect('job_list')

    form = JobForm(request.POST or None)
    if form.is_valid():
        job = form.save(commit=False)
        job.posted_by = request.user
        job.save()
        return redirect('job_list')

    return render(request, 'jobs/post_job.html', {'form': form})