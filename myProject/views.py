from django.shortcuts import render , redirect
from myApp.models import *


def HomePage(request):

    return render(request, "HomePage.html")





def ProductPage(req):
    if req.method=="POST":
        pname=req.POST.get("pName")
        pdes=req.POST.get("pDescription")
        Price=req.POST.get("pPrice")
        Date=req.POST.get("pdate")

        pDetails=ProductModel(
            name=pname,
            description=pdes,
            price=Price,
            created_at=Date,
        )
        pDetails.save()
        return redirect("ProductPage")
    
    productData=ProductModel.objects.all()

    context={
        'allproduct': productData
    }

    return render(req, "ProductPage.html", context)


def EditProduct(req,myid):
    pdata=ProductModel.objects.filter(id=myid)

    context={
        'pdetails':pdata
    }



    return render(req, "EditProductPage.html", context)


def DeleteProduct(req,myid):
    delProduct=ProductModel.objects.get(id=myid)

    delProduct.delete()

    return redirect("ProductPage")


def UpdateProduct(req):
    if req.method=="POST":
        myid=req.POST.get("pID")
        pname=req.POST.get("pName")
        pdes=req.POST.get("pDescription")
        Price=req.POST.get("pPrice")
        Date=req.POST.get("pdate")

        pDetails=ProductModel(
            id=myid,
            name=pname,
            description=pdes,
            price=Price,
            created_at=Date,
        )
        pDetails.save()
        return redirect("ProductPage")



def EventPage(req):
    if req.method=="POST":
        ename=req.POST.get("eName")
        location=req.POST.get("eLocation")
        des=req.POST.get("eDescription")
        date=req.POST.get("edate")

        edata=EventModel(
            name=ename,
            location=location,
            description=des,
            date=date,
        )
        edata.save()
        return redirect("EventPage")
    
    edata=EventModel.objects.all()

    context={
        'evendata':edata
    }

    return render(req, "EventPage.html", context)


def EditEvent(req,myid):

    return render(req, "EditEventPage.html")


def DeleteEvent(req,myid):

    delEvent=EventModel.objects.get(id=myid)
    delEvent.delete()

    return redirect("EventPage")




def ReviewPage(req):

    return render(req, "ReviewPage.html")