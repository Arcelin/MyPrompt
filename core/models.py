from django.db import models
<<<<<<< HEAD
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(null=True, blank=True)
    icon = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "categories"

    def __str__(self):
        return self.name


class Requirement(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    requirement_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "requirements"


class Question(models.Model):
    requirement = models.ForeignKey(Requirement, on_delete=models.CASCADE)
    question_text = models.TextField()
    question_order = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "questions"


class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "answers"


class GeneratedPrompt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    requirement = models.ForeignKey(Requirement, on_delete=models.CASCADE)
    final_prompt = models.TextField()
    ai_response = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "generated_prompts"


class PromptVersion(models.Model):
    generated_prompt = models.ForeignKey(GeneratedPrompt, on_delete=models.CASCADE)
    version_number = models.IntegerField()
    prompt_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "prompt_versions"


class AIModel(models.Model):
    model_name = models.CharField(max_length=100)
    provider = models.CharField(max_length=100, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ai_models"


class PromptScore(models.Model):
    generated_prompt = models.ForeignKey(GeneratedPrompt, on_delete=models.CASCADE)
    ai_model = models.ForeignKey(AIModel, on_delete=models.CASCADE)
    score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    evaluation_notes = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "prompt_scores"


class AIMemory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    context = models.TextField(null=True, blank=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ai_memory"


class PromptSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    answers_json = models.JSONField(null=True, blank=True)
    final_prompt = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "prompt_sessions"
=======


class User(models.Model):
    ROLE_CHOICES = [
        ('user', 'User'),
        ('admin', 'Admin'),
    ]

    SKILL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('pro', 'Pro'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    skill_level = models.CharField(max_length=20, choices=SKILL_CHOICES, null=True, blank=True)
    goal = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "users"

class Category(models.Model):
        name = models.CharField(max_length=100, unique=True)
        description = models.TextField(null=True, blank=True)
        icon = models.CharField(max_length=255, null=True, blank=True)
        created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "categories"

class Requirement(models.Model):
       user = models.ForeignKey(User, on_delete=models.CASCADE)
       category = models.ForeignKey(Category, on_delete=models.CASCADE)
       requirement_text = models.TextField()
       created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "requirements"

class Question(models.Model):
      requirement = models.ForeignKey(Requirement, on_delete=models.CASCADE)
      question_text = models.TextField()
      question_order = models.IntegerField(null=True, blank=True)
      created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "questions"

class Answer(models.Model):
     question = models.ForeignKey(Question, on_delete=models.CASCADE)
     answer_text = models.TextField()
     created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "answers"   

class GeneratedPrompt(models.Model):
     user = models.ForeignKey(User, on_delete=models.CASCADE)
     requirement = models.ForeignKey(Requirement, on_delete=models.CASCADE)
     final_prompt = models.TextField()
     ai_response = models.TextField(null=True, blank=True)
     created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "generated_prompts"     

class PromptVersion(models.Model):
     generated_prompt = models.ForeignKey(GeneratedPrompt, on_delete=models.CASCADE)
     version_number = models.IntegerField()
     prompt_text = models.TextField()
     created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "prompt_versions" 

class AIModel(models.Model):
     model_name = models.CharField(max_length=100)
     provider = models.CharField(max_length=100, null=True, blank=True)
     is_active = models.BooleanField(default=True)
     created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "ai_models"  

class PromptScore(models.Model):
     generated_prompt = models.ForeignKey(GeneratedPrompt, on_delete=models.CASCADE)
     ai_model = models.ForeignKey(AIModel, on_delete=models.CASCADE)
     score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
     evaluation_notes = models.TextField(null=True, blank=True)
     created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "prompt_scores" 

class AIMemory(models.Model):
     user = models.ForeignKey(User, on_delete=models.CASCADE)
     context = models.TextField(null=True, blank=True)
     last_updated = models.DateTimeField(auto_now=True)

class Meta:
        db_table = "ai_memory"  

class PromptSession(models.Model):
     user = models.ForeignKey(User, on_delete=models.CASCADE)
     category = models.ForeignKey(Category, on_delete=models.CASCADE)
     answers_json = models.JSONField(null=True, blank=True)
     final_prompt = models.TextField(null=True, blank=True)
     created_at = models.DateTimeField(auto_now_add=True)

class Meta:
        db_table = "prompt_sessions" 
>>>>>>> 3b6fd875cd38764f78bd24ad4b7d02db500069e0
