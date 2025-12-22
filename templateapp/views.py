from django.shortcuts import render
# from django.http import HttpRequest

def movies(request):
    
    
    data = {
        'name':'manikanta',
        "age":18,
    }
    # if  'age' >= 18:
    #     print("you can apply the passport")
    # else:
    #     print("you can not apply the passport")


    return render(request,'passport.html', context=data)




# Create your views here.
