from django import forms


class RegistrationForm(forms.Form):
    stude_name = forms.CharField(label='Student Name', max_length=100)
    student_email= forms.CharField( max_length=100, widget=forms.EmailInput())
    student_age = forms.IntegerField(label='Student Age', min_value=1, max_value=100)
    student_gender = forms.CharField(label='Student Gender', max_length=10)
    student_address = forms.CharField(label='Student Address', max_length=10, widget=forms.Textarea())
    student_marks = forms.IntegerField(label ='student marks ')
    studemt_talent = forms.IntegerField(label ='student talent')
    student_street = forms.CharField(max_length =100, label= 'student street')  
    studentis_active= forms.BooleanField()
    student_city = forms.CharField(max_length=100, label='student city')
