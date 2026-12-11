from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    summary = models.CharField(max_length=300)
    business_problem = models.TextField()
    category = models.CharField(max_length=100)
    tools_used = models.TextField()
    key_features = models.TextField()
    contribution = models.TextField()
    challenges = models.TextField()
    lessons_learned = models.TextField()
    image = models.ImageField(
        upload_to='projects/', blank=True
    )
    github_link = models.URLField(blank=True)
    demo_link = models.URLField(blank=True)

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField(max_length=5000)
    received_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject
