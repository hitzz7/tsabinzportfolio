from django.shortcuts import render
from .models import Category, Project, ProjectImage, Video, Contact
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, redirect
from .forms import ContactForm
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    
    
    projects = Project.objects.all()
    return render(request,'Warzone/home.html',{'projects':projects});





def project_list(request):
    videos = Video.objects.all()
    projects = Project.objects.all()
    categories = Category.objects.all()

    context = {
        "videos": videos,
        "projects": projects,
        "categories": categories,
    }

    return render(request, "Warzone/work.html", context)


def category_projects(request, category_id):
    category = Category.objects.get(id=category_id)
    projects = Project.objects.filter(category=category)

    # Prepare a dictionary mapping each project to its images
    projects_with_images = []
    for project in projects:
        images = project.images.all()  # related_name from ProjectImage
        projects_with_images.append({
            "project": project,
            "images": images
        })

    context = {
        "category": category,
        "projects_with_images": projects_with_images
    }
    return render(request, "Warzone/projectdetail.html", context)



def video_list(request):
    videos = Video.objects.all()
    return render(request, "video_list.html", {"videos": videos})

def services(request):
    return render(request, 'Warzone/services.html')
def work(request):
    return render(request, 'Warzone/work.html')
def about(request):
    return render(request, 'Warzone/about.html')

def contact(request):
    return render(request, 'Warzone/contact.html')

def project_showcase(request):
    projects = Project.objects.all()
    return render(request, 'Warzone/project.html', {'projects': projects})

def contactc(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save the form data to the database
            form.save()

            # Get the form data to send in the email
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            mobile = form.cleaned_data['mobile']
            description = form.cleaned_data['description']
            
            # Compose the email content
            subject = f'New Contact Message from {name}'
            message = f"Name: {name}\nEmail: {email}\nPhone: {mobile}\nMessage: {description}"
            recipient_email = 'najus777@gmail.com'  # Replace with the recipient's email address
            
            try:
                # Send the email using Django's send_mail function
                send_mail(subject, message, settings.EMAIL_HOST_USER, [recipient_email])

                # Redirect to success page or any other appropriate page
                return redirect('Warzone:success')  # You can change 'Warzone:success' to your actual success URL
            except Exception as e:
                # Handle any errors that occur while sending the email
                print(f"Error sending email: {e}")
                return render(request, 'Warzone/contact.html', {'form': form, 'error': 'There was an error sending the email. Please try again.'})

    else:
        form = ContactForm()

    return render(request, 'Warzone/contact.html', {'form': form})
def success(request):
    return render(request, 'Warzone/success.html')