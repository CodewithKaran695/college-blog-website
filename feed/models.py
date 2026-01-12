from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Feed_Post(models.Model):
    author = models.ForeignKey(User,on_delete=models.CASCADE,related_name='posts')
    content = models.TextField(max_length=500)
    post_image = models.ImageField(
        upload_to='post_images/',
        
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.author.username} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"


class Comments(models.Model):
    post =models.ForeignKey(Feed_Post,on_delete=models.CASCADE,related_name='comments')
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.user.username} - {self.text[:20]}"
    

class Like(models.Model):
    post = models.ForeignKey(
        Feed_Post,
        on_delete=models.CASCADE,
        related_name='likes'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('post', 'user')

    def __str__(self):
        return f"{self.user.username} likes post {self.post.id}"