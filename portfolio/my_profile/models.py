from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=200)


    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Проєкт"
        verbose_name_plural = "Проєкти"


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=200)
    category = models.CharField(null=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    views = models.IntegerField(default=0)
    likes = models.IntegerField(default=0)

    def __str__(self):
        return (f"Пост - {self.title}"
                f"Опис - {self.description}")

    class Meta:
        verbose_name = "Пост"
        verbose_name_plural = "Пости"


class Services(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    project_name = models.CharField(max_length=200)
    budjet = models.IntegerField(default=0)
    description = models.TextField(max_length=200)

    def __str__(self):
        return (f"Ім'я- {self.name}"
                f"Назва проєкту - {self.project_name}"
                f"Опис - {self.description}")


    class Meta:
        verbose_name = "Ваше замовлення"
        verbose_name_plural = "Ваші замовлення"
