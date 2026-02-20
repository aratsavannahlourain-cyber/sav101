from django.http import HttpResponse
from .models import TextRecord

# /add endpoint
def add_record(request):
    new_record = TextRecord.objects.create(content="Hello from Django!")
    return HttpResponse("Record added successfully!")

# /show endpoint
def show_records(request):
    records = TextRecord.objects.all()
    output = "<h1>Stored Records:</h1>"
    
    for record in records:
        output += f"<p>{record.content}</p>"

    return HttpResponse(output)