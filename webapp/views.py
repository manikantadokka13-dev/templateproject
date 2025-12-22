from django.shortcuts import render

# Create your views here.
def web(request):
    data={
        'name':"Manikanta",
        'age':21,

    }

    return render(request,'web.html',context=data)


def about(request):
    data={

        'name':'manikanta',
        'age':21

    }
    return render(request,'about.html',context=data)



def content(request):
    data={
        'name':'hero',
        'age':22,
    }

    return render(request, 'content.html', context=data)