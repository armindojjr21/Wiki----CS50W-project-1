from django.shortcuts import render, redirect
from django.http import HttpResponseNotFound

from markdown2 import markdown

from random import choice

from . import util


def index(request):
    list = util.list_entries()
    return render(request, "encyclopedia/index.html", {
        "entries": list,
        "pick":choice(list)
    })

def entry(request, title):
    if util.get_entry(title) == None:
        return HttpResponseNotFound()
    
    list = util.list_entries()
    html = markdown(util.get_entry(title))
    return render(request, "encyclopedia/entry.html", {
            'entry':html,
            'title':title,
            'pick':choice(list)
         })

def search(request):
    if request.method == 'POST':
        query = request.POST['q']
        print(query)
        entries = util.list_entries()
        results = []

        for entry in entries:

            if query.lower() == entry.lower():
                return redirect(f'/wiki/{entry}/')
            
            if query.lower() in entry.lower():
                results.append(entry)

        list = util.list_entries()
        return render(request, 'encyclopedia/search_results.html', {
            'results':results,
            'pick':choice(list)
            })
    

def create_page(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']

        
        for t in util.list_entries():
            if title.lower() == t.lower():
                return util.apology(request, "Sorry, this entry is already existent!", 409)
                
        util.save_entry(title, content)
            
        return redirect(f'/wiki/{title}/')
    else:
        list = util.list_entries()
        return render(request, 'encyclopedia/create_form.html', {
            'pick':choice(list)
        }) 
    
def edit_page(request, title):
    if request.method == 'POST':
        content = request.POST['content']

        util.save_entry(title, content)

        return redirect(f'/wiki/{title}/')
    
    else:
        content = util.get_entry(title)
        list = util.list_entries()
        return render(request, "encyclopedia/edit_page.html", {
            "content":content,
            "title":title,
            'pick':choice(list)
        })
    

