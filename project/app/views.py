from django.shortcuts import render
from .models import *
import json
from django.http import HttpResponse
from django.forms.models import model_to_dict
from django.views.decorators.csrf import csrf_exempt


# CREATE + GET ALL
@csrf_exempt
def all_data(req):
    if req.method == "POST":
        data = req.body
        p_data = json.loads(data)

        n = p_data.get('name')
        a = p_data.get('age')
        c = p_data.get('contact')
        ci = p_data.get('city')

        if 'name' in p_data and 'age' in p_data and 'contact' in p_data and 'city' in p_data:
            Employee.objects.create(
                name=n,
                age=a,
                contact=c,
                city=ci
            )
            p_data = {"msg": "object created successfully"}
            return HttpResponse(json.dumps(p_data), content_type='application/json')

        else:
            if 'name' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill name'}), content_type='application/json')

            if 'age' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill age'}), content_type='application/json')

            if 'contact' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill contact detail'}), content_type='application/json')

            if 'city' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill city'}), content_type='application/json')

    # GET ALL DATA
    data = Employee.objects.all()
    p_data = list(data.values())
    j_data = json.dumps(p_data)

    return HttpResponse(j_data, content_type='application/json')


# SINGLE OBJECT (GET, PUT, PATCH, DELETE)
@csrf_exempt
def single_data(req, pk):
    user = Employee.objects.filter(id=pk)

    if not user:
        return HttpResponse(json.dumps({'msg': 'Enter id not present in our db'}), content_type='application/json')

    # UPDATE (PUT)
    if req.method == 'PUT':
        data = req.body
        p_data = json.loads(data)

        if 'name' in p_data and 'age' in p_data and 'contact' in p_data and 'city' in p_data:
            old_data = Employee.objects.get(id=pk)

            old_data.name = p_data.get('name')
            old_data.age = p_data.get('age')
            old_data.contact = p_data.get('contact')
            old_data.city = p_data.get('city')

            old_data.save()

            return HttpResponse(json.dumps({'msg': 'object updated'}), content_type='application/json')

        else:
            if 'name' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill name'}), content_type='application/json')

            if 'age' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill age'}), content_type='application/json')

            if 'contact' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill contact detail'}), content_type='application/json')

            if 'city' not in p_data:
                return HttpResponse(json.dumps({'msg': 'Please fill city'}), content_type='application/json')

    # PARTIAL UPDATE (PATCH)
    elif req.method == 'PATCH':
        data = req.body
        p_data = json.loads(data)

        old_data = Employee.objects.get(id=pk)

        if p_data.get('name'):
            old_data.name = p_data.get('name')

        if p_data.get('age'):
            old_data.age = p_data.get('age')

        if p_data.get('contact'):
            old_data.contact = p_data.get('contact')

        if p_data.get('city'):
            old_data.city = p_data.get('city')

        old_data.save()

        return HttpResponse(json.dumps({'msg': 'object partially updated'}), content_type='application/json')

    # DELETE
    elif req.method == 'DELETE':
        user = Employee.objects.get(id=pk)
        user.delete()
        return HttpResponse(json.dumps({'msg': 'Object Deleted'}), content_type='application/json')

    # GET SINGLE DATA
    data = Employee.objects.get(id=pk)
    p_data = model_to_dict(data)
    j_data = json.dumps(p_data)

    return HttpResponse(j_data, content_type='application/json')