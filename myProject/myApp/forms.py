from django import forms
class AddExpense(forms.Form):
    category = forms.CharField(max_length=100, label="category")
    amount = forms.DecimalField(max_digits=10, decimal_places=2, label="amount")
class FilterByCategory(forms.Form):
    category = forms.CharField(max_length=50, label="Category")
class FilterByDate(forms.Form):
    date = forms.DateField(label="Date" , input_formats=any)