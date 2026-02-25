from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('super_user', 'Super User'),  # can manage users but not content
        ('admin', 'Admin'),            # can manage site content
        ('author', 'Author'),          # can create content if permitted
        ('viewer', 'Viewer'),          # read-only
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='viewer')
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    else:
        # ensure a profile exists for existing users
        UserProfile.objects.get_or_create(user=instance)

class Category(models.Model):
    name = models.CharField(max_length=100)
    name_fr = models.CharField(max_length=100, blank=True, verbose_name='Name (French)')
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    description_fr = models.TextField(blank=True, verbose_name='Description (French)')

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

class Project(models.Model):
    STATUS_CHOICES = [
        ('planning', 'Planning'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('on_hold', 'On Hold'),
    ]

    title = models.CharField(max_length=200)
    title_fr = models.CharField(max_length=200, blank=True, verbose_name='Title (French)')
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    description = models.TextField()
    description_fr = models.TextField(blank=True, verbose_name='Description (French)')
    technical_partner = models.CharField(max_length=200, blank=True, verbose_name='Technical Partner')
    technical_partner_fr = models.CharField(max_length=200, blank=True, verbose_name='Technical Partner (French)')
    location = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planning')
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    budget = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    funding = models.CharField(max_length=200, blank=True, verbose_name='Funding Source')
    funding_fr = models.CharField(max_length=200, blank=True, verbose_name='Funding Source (French)')
    featured_image = models.ImageField(upload_to='projects/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='projects/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.project.title} - Image {self.order}"

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    title_fr = models.CharField(max_length=200, blank=True, verbose_name='Title (French)')
    slug = models.SlugField(unique=True)
    author = models.ForeignKey(User, on_delete=models.PROTECT)
    content = models.TextField()
    content_fr = models.TextField(blank=True, verbose_name='Content (French)')
    featured_image = models.ImageField(upload_to='blog/', blank=True, null=True)
    categories = models.ManyToManyField(Category)
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title

class BlogPostImage(models.Model):
    post = models.ForeignKey(BlogPost, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='blog/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.post.title} - Image {self.order}"
