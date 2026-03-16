from django.contrib import admin
from .models import (
    User,
    Category,
    Requirement,
    Question,
    Answer,
    GeneratedPrompt,
    PromptVersion,
    AIModel,
    PromptScore,
    AIMemory,
    PromptSession
)

<<<<<<< HEAD

=======
admin.site.register(User)
>>>>>>> 3b6fd875cd38764f78bd24ad4b7d02db500069e0
admin.site.register(Category)
admin.site.register(Requirement)
admin.site.register(Question)
admin.site.register(Answer)
admin.site.register(GeneratedPrompt)
admin.site.register(PromptVersion)
admin.site.register(AIModel)
admin.site.register(PromptScore)
admin.site.register(AIMemory)
admin.site.register(PromptSession)