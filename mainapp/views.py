from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template import loader
from .models import County, University  # <--- AICI AM ADAUGAT University
from django.db.models import Q
import spacy
from sentence_transformers import SentenceTransformer, util

def test(request):
    template = loader.get_template('test.html')
    return HttpResponse(template.render())

def all_counties(request):
    
    # 1. Începe cu toate județele
    queryset = County.objects.all()

    # 2. CĂUTARE (Search)
    search_query = request.GET.get('search', None)
    if search_query:
        queryset = queryset.filter(name__icontains=search_query)

    # 3. FILTRARE (Filter)
    # Folosim try/except ca să prindem erori dacă cineva scrie ?min_salary=abc
    try:
        # Filtre Salariu
        min_salary = request.GET.get('min_salary', None)
        if min_salary:
            queryset = queryset.filter(average_salary__gte=min_salary)
            
        max_salary = request.GET.get('max_salary', None)
        if max_salary:
            queryset = queryset.filter(average_salary__lte=max_salary)

        # Filtre Șomaj
        min_unemployment = request.GET.get('min_unemployment', None)
        if min_unemployment:
            queryset = queryset.filter(unemployment_rate__gte=min_unemployment)
            
        max_unemployment = request.GET.get('max_unemployment', None)
        if max_unemployment:
            queryset = queryset.filter(unemployment_rate__lte=max_unemployment)

        # Filtru Studenți
        min_students = request.GET.get('min_students', None)
        if min_students:
            queryset = queryset.filter(student_no__gte=min_students)
            
    except ValueError:
        # Dacă un filtru nu e un număr valid, pur și simplu ignoră filtrul
        pass 

    # 4. SORTARE (Sort)
    # Valoarea implicită este 'name' (A-Z)
    sort_by = request.GET.get('sort', 'name')

    if sort_by == 'name_desc':
        queryset = queryset.order_by('-name')
    elif sort_by == 'salary_desc':
        queryset = queryset.order_by('-average_salary')
    elif sort_by == 'salary_asc':
        queryset = queryset.order_by('average_salary')
    elif sort_by == 'unemployment_desc':
        queryset = queryset.order_by('-unemployment_rate')
    elif sort_by == 'unemployment_asc':
        queryset = queryset.order_by('unemployment_rate')
    elif sort_by == 'students_desc':
        queryset = queryset.order_by('-student_no')
    elif sort_by == 'students_asc':
        queryset = queryset.order_by('student_no')
    else:
        # Cazul implicit (dacă sort_by e 'name' sau orice altceva)
        queryset = queryset.order_by('name')

    # 5. Trimite datele la template
    template = loader.get_template('all_counties.html')
    context = {
        'counties': queryset,
        'request': request, # Necesar pt a menține starea filtrelor în HTML
    }
    return HttpResponse(template.render(context, request))

def bihor(request):
    template = loader.get_template('county_bihor.html')
    return HttpResponse(template.render())

def details(request,id):
    mycounty = County.objects.get(id=id)
    template = loader.get_template('county_details.html')
    context = {
        'mycounty' : mycounty,
    }
    return HttpResponse(template.render(context, request))


def all_universities(request):
    universities_list = University.objects.all()
    
    search_query = request.GET.get('q') 
    
    if search_query:
    
        universities_list = universities_list.filter(
            Q(name__icontains=search_query) |             
            Q(county__name__icontains=search_query)       
        )

    template = loader.get_template('all_universities.html')
    context = {
        'universities': universities_list,
    }
    return HttpResponse(template.render(context, request))


def university_details(request, id):  
    uni = get_object_or_404(University, pk=id)
    faculties = uni.faculties.all()  # Get all faculties for this university
    
    template = loader.get_template('university_details.html')
    context = {
        'university': uni,
        'faculties': faculties,
    }
    return HttpResponse(template.render(context, request))

model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
SIMILARITY_THRESHOLD = 0.55
def semantic_match(passion, major, threshold=SIMILARITY_THRESHOLD):
    emb_passion = model.encode(passion, convert_to_tensor=True)
    emb_major = model.encode(major, convert_to_tensor=True)
    sim = util.cos_sim(emb_passion, emb_major).item()
    return sim >= threshold

def find_university(request):
    counties = County.objects.all()
    universities = []
    passions = []

    if request.method == 'POST':
        county_id = request.POST.get('county')
        passion_input = request.POST.get('passions')

        if county_id and passion_input:
            county = get_object_or_404(County, pk=county_id)
            passions = [p.strip().lower() for p in passion_input.split(',') if p.strip()]
            unis_in_county = University.objects.filter(county=county)

            for uni in unis_in_county:
                faculties_with_matches = []
                for faculty in uni.faculties.all():
                    matching_majors = []
                    for major in faculty.majors.split(','):
                        major_str = major.strip().lower()
                        for passion in passions:
                            if semantic_match(passion, major_str):
                                matching_majors.append(major.strip())
                                break
                    if matching_majors:
                        faculties_with_matches.append({
                            'name': faculty.name,
                            'matching_majors': matching_majors
                        })

                if faculties_with_matches:
                    universities.append({
                        'university': uni,
                        'faculties': faculties_with_matches
                    })

    template = loader.get_template('find_university.html')
    context = {
        'counties': counties,
        'universities': universities,
        'passions': ', '.join(passions) if passions else '',
    }
    return HttpResponse(template.render(context, request))