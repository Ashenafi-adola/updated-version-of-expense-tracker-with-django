from django.shortcuts import render
from django.http import HttpResponse ,HttpResponseRedirect
from .models import Expense
from .forms import AddExpense, FilterByCategory, FilterByDate
from datetime import date

# Create your views here.

def View(response):
    ex = Expense.objects
    total = 0
    for j in ex.all():
        total += j.amount
    
    return render(response, 'myApp/view.html',{ "ex":ex,"total":total})

def home(response):
    return render(response, 'myApp/home.html', {})

def Filter(response):
    ex = Expense.objects
    total = 0
    for j in ex.all():
        total += j.amount
    if response.POST.get("Filter"):
        cate = response.POST.get("filter")
        dat = response.POST.get("filter")
        if len(cate) > 3 :
            ex = ex.filter(category=cate) or ex.filter(Date=dat)
            total = 0
            for j in ex.all():
                total += j.amount
    return render(response, 'myApp/filter.html',{ "ex":ex,"total":total})
def Add(response):
    status = ""
    if response.method == "POST":
        print(response.POST)
        if response.POST.get("Save"):
            cate = response.POST.get("category")
            amnt = response.POST.get("amount")
            Date = date.today()
            if len(cate) > 3 and amnt.isdigit():
                a = Expense(category = cate, amount = amnt , Date = Date)
                a.save()
                status = "Expense added successfully"
    return render(response, 'myApp/add.html',{"status": status})