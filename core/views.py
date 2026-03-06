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
def generate_questions_api(request):
    serializer = GenerateQuestionsSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    requirement_text = serializer.validated_data['requirement']
    user_id = serializer.validated_data['user_id']
    category_id = serializer.validated_data['category_id']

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
        "requirement_id": requirement.id,
        "questions": saved_questions
    })