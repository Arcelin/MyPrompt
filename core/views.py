<<<<<<< HEAD
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


from .models import Answer, GeneratedPrompt, User 
from .models import Requirement, Category, Question, AIMemory, PromptSession
from .serializers import GenerateQuestionsSerializer


def save_ai_memory(user, context):
    AIMemory.objects.create(
        user=user,
        context=context
    )

def save_prompt_session(user, category, answers_json, final_prompt):
    PromptSession.objects.create(
        user=user,
        category=category,
        answers_json=answers_json,
        final_prompt=final_prompt
    )

@api_view(['POST'])
def generate_prompt_api(request):

    user_id = request.data.get('user_id')
    requirement_id = request.data.get('requirement_id')

    user = User.objects.get(id=user_id)
    requirement = Requirement.objects.get(id=requirement_id)

    answers = Answer.objects.filter(question__requirement=requirement)

    prompt_text = f"Create a technical solution for: {requirement.requirement_text}\n\n"

    for answer in answers:
        prompt_text += f"- {answer.answer_text}\n"

    generated_prompt = GeneratedPrompt.objects.create(
        user=user,
        requirement=requirement,
        final_prompt=prompt_text
    )

    return Response({
        "status": "success",
        "prompt_id": generated_prompt.id,
        "final_prompt": prompt_text
    })
def submit_answers_api(request):

    question_id = request.data.get('question_id')
    answer_text = request.data.get('answer_text')

    question = Question.objects.get(id=question_id)

    answer = Answer.objects.create(
        question=question,
        answer_text=answer_text
    )

    return Response({
        "status": "success",
        "answer_id": answer.id
    })
=======
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Requirement, Question, User, Category

@api_view(['POST'])
def generate_questions_api(request):
    """
Generate clarification questions based on user requirement.
Required fields:
- requirement (string)
- user_id (int)
- category_id (int)
"""
    requirement_text = request.data.get('requirement')
    user_id = request.data.get('user_id')
    category_id = request.data.get('category_id')

    # Validate inputs
    if not requirement_text or not user_id or not category_id:
        return Response({
            "status": "error",
            "message": "requirement, user_id and category_id are required"
        }, status=400)

    user = User.objects.get(id=user_id)
    category = Category.objects.get(id=category_id)

    requirement = Requirement.objects.create(
        user=user,
        category=category,
        requirement_text=requirement_text
    )

    generated_questions = [
        "What authentication method should be used?",
        "Should the system support multiple user roles?",
        "What scalability level is expected?",
        "Should version control be included?",
        "What database optimization is required?"
    ]

    saved_questions = []

    for index, question_text in enumerate(generated_questions):
        q = Question.objects.create(
            requirement=requirement,
            question_text=question_text,
            question_order=index + 1
        )
        saved_questions.append({
            "id": q.id,
            "question": q.question_text,
            "order": q.question_order
        })

    return Response({
        "status": "success",
        "message": "Questions generated successfully",
        "requirement_id": requirement.id,
        "requirement_text": requirement.requirement_text,
        "questions": saved_questions
    })
    from rest_framework.decorators import api_view
    from rest_framework.response import Response
    from rest_framework import status
from .serializers import GenerateQuestionsSerializer
from rest_framework import status


@api_view(['POST'])
>>>>>>> 3b6fd875cd38764f78bd24ad4b7d02db500069e0
def generate_questions_api(request):
    serializer = GenerateQuestionsSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    requirement_text = serializer.validated_data['requirement']
    user_id = serializer.validated_data['user_id']
    category_id = serializer.validated_data['category_id']

<<<<<<< HEAD
    

    user = get_object_or_404(User, id=user_id)
=======
    user = User.objects.get(id=user_id)
>>>>>>> 3b6fd875cd38764f78bd24ad4b7d02db500069e0
    category = Category.objects.get(id=category_id)

    requirement = Requirement.objects.create(
        user=user,
        category=category,
        requirement_text=requirement_text
    )

    generated_questions = [
        "What authentication method should be used?",
        "Should the system support multiple user roles?",
        "What scalability level is expected?",
        "Should version control be included?",
        "What database optimization is required?"
    ]

    saved_questions = []

    for index, question_text in enumerate(generated_questions):
        q = Question.objects.create(
            requirement=requirement,
            question_text=question_text,
            question_order=index + 1
        )

        saved_questions.append({
            "id": q.id,
            "question": q.question_text,
            "order": q.question_order
        })
<<<<<<< HEAD
        answers_json = {
    "authentication": "JWT",
    "database": "PostgreSQL",
    "roles": "Admin and User"
}
        save_ai_memory(
        user,
        f"Requirement: {requirement_text}\nQuestions: {generated_questions}"
)
        final_prompt = f"""
Requirement: {requirement_text}

Authentication: JWT
Database: PostgreSQL
User Roles: Admin and User
"""
    save_prompt_session(
    user,
    category,
    answers_json,
    final_prompt
)
=======
>>>>>>> 3b6fd875cd38764f78bd24ad4b7d02db500069e0

    return Response({
        "status": "success",
        "requirement_id": requirement.id,
        "questions": saved_questions
    })