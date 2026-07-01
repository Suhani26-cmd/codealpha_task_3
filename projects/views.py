from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from .forms import TaskForm

def dashboard(request):

    context = {

        "total_projects": 8,
        "active_projects": 5,
        "completed_tasks": 42,
        "team_members": 12,

        "projects":[

            {
                "name":"E-Commerce Website",
                "progress":90,
                "status":"Completed"
            },

            {
                "name":"Hospital Management",
                "progress":65,
                "status":"In Progress"
            },

            {
                "name":"Student Portal",
                "progress":35,
                "status":"Pending"
            }

        ],

        "tasks":[

            {
                "title":"Design Login Page",
                "priority":"High",
                "status":"In Progress"
            },

            {
                "title":"Connect Database",
                "priority":"Medium",
                "status":"Pending"
            },

            {
                "title":"Deploy Website",
                "priority":"Low",
                "status":"Completed"
            }

        ]

    }

    return render(request,"dashboard.html",context)

from .models import Project, Board
from .forms import ProjectForm
from django.contrib.auth.decorators import login_required

@login_required
def create_project(request):

    if request.method == "POST":

        form = ProjectForm(request.POST)

        if form.is_valid():

            project = form.save(commit=False)

            project.owner = request.user

            project.save()

            return redirect("project_list")

    else:

        form = ProjectForm()

    return render(request,
                  "create_project.html",
                  {"form":form})

@login_required
def project_list(request):

    projects = Project.objects.filter(owner=request.user)

    return render(request,
                  "project_list.html",
                  {"projects":projects})

@login_required
def project_detail(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    context = {
        "project": project,
        "progress": 70,
        "total_tasks": 15,
        "completed_tasks": 10,
        "pending_tasks": 5,
    }

    return render(
        request,
        "project_detail.html",
        context
    )

@login_required
def boards(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id,
        owner=request.user
    )

    default_boards = [

        "To Do",

        "In Progress",

        "Done"

    ]

    for name in default_boards:

        Board.objects.get_or_create(

            project=project,

            title=name

        )

    boards = Board.objects.filter(project=project)

    return render(

        request,

        "boards.html",

        {

            "project":project,

            "boards":boards

        }

    )

def create_task(request, project_id):

    project = get_object_or_404(Project, id=project_id)

    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            return redirect("boards", project_id=project.id)

    else:
        form = TaskForm()

    return render(request, "create_task.html", {
        "form": form,
        "project": project
    })