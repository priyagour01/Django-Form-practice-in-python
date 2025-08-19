from django import forms
from .models import *
import re
from django.core.exceptions import ValidationError

# class Registration(forms.Form):
#     name =forms.CharField(max_length=50)
#     email = forms.EmailField()
#     contact = forms.IntegerField()
#     image = forms.ImageField()
#     resume = forms.FileField()

class Registration(forms.ModelForm):
    class Meta:
        model =Student
        fields = '__all__' 

    def clean(self):
        print(super().clean())
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        email = cleaned_data.get('email')
        contact = cleaned_data.get('contact')
        image = cleaned_data.get('image')
        resume = cleaned_data.get('resume')
        print(name,email,contact,image,resume)
        
        # name ke liye
        if not name:
           self.add_error('name', "name not empty.")

        elif not (len(name)>=3 and len(name)<=20):
            self.add_error('name','name should be between 3 and 20 letters.')

        # email ke liye
        if not email:
            self.add_error('email' , "email no empty.")

        elif email and not email.lower().endswith(('@gmail.com', '@yahoo.com')):
            self.add_error('email', "Only gmail and yahoo addresses are allowed.") 

        # contact ke liye
        if not contact:
            self.add_error('contact', 'contact is required') 

        elif len(str(contact)) !=10:
            self.add_error('contact' , 'contact must be 10 digit.')
        
        # if not contact:
        #     self.add_error('contact',"contact no empty.")

        # elif contact and not re.match(r'^\d{10}$', str(contact)):
        #     self.add_error('contact', "Contact must be a 10-digit number.")    

        #Image ke liye
        if image:
            if image.size > 2 * 1024 * 1024:
                self.add_error('image', "Image size should not exceed 2MB.")

            elif not image.name.lower().endswith(('.jpeg','.jpg', '.png')):
                self.add_error('image', "Image must be either .jpeg or .png.")

        # document ke liye
        if resume:
            if resume.size > 20 * 1024 * 1024:
                self.add_error('image', "Image size should not exceed 20MB.")
                
            elif resume and not resume.name.lower().endswith(('.pdf', '.doc', '.docx')):
                self.add_error('file', "Only PDF, DOC, and DOCX files are allowed.")    

            

              

       

