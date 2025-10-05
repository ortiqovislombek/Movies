from django.shortcuts import render,redirect,get_object_or_404
from .models import Movie

def home(request):
    data=Movie.objects.all()
    data={
        "Movie":data
    }
    return render(request,'index.html',context=data)

def addmovi(request):
    if request.method=="POST":
        title=request.POST.get('title'),
        desc=request.POST.get('desc'),
        video = request.FILES.get('video')
        ganre=request.POST.get('genre')
        country=request.POST.get('country')
        director=request.POST.get('director')
        year=request.POST.get('year')
        Movie.objects.create(
            title=title,
            desc=desc,
            video=video,
            ganre=ganre,
            country=country,
            director=director,
            year=year,
        )
        return redirect('home')
    return render(request, 'addmovie.html')

def deletemovie(request,id):
    Movie.objects.get(id=id).delete()
    return redirect('home')

def edit_movie(request, id):
    # Tahrirlanayotgan filmni olish
    movie = get_object_or_404(Movie, id=id)

    if request.method == "POST":
        # Formadan kelayotgan ma'lumotlarni olish
        movie.title = request.POST.get("title")
        movie.desc = request.POST.get("desc")
        movie.country = request.POST.get("country")
        movie.director = request.POST.get("director")
        movie.year = request.POST.get("year")
        movie.ganre = request.POST.get("genre")

        # Agar foydalanuvchi yangi video yuklagan bo'lsa
        if request.FILES.get("video"):
            movie.video = request.FILES.get("video")

        # O'zgarishlarni saqlash
        movie.save()

        # Saqlangandan so'ng home sahifaga qaytarish
        return redirect("home")

    # GET so'rovi bo'lsa, formani oldindan to‘ldirib ko‘rsatish
    return render(request, "edit.html", {"movie": movie})