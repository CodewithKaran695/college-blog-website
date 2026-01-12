from django import forms

from  .models import Feed_Post
from .models import Comments
class PostForm(forms.ModelForm):
    class Meta:
        model = Feed_Post
        fields = ['content','post_image']


    def __init__(self, *args, **kwargs):
        super(PostForm, self).__init__(*args, **kwargs)
        
        # Add Tailwind classes to content field (textarea)
        self.fields['content'].widget.attrs.update({
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition duration-200 resize-none',
            'placeholder': 'Write your story...',
            'rows': '12'
        })
        
        # Customize label
        self.fields['content'].label = 'Content'


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = ['text']


        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none transition duration-200',
                'rows': 4,
                'placeholder': 'Share your thoughts...'
            })
        }
        labels = {
            'text': ''
        }