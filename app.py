from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from typing import List
import models
application = FastAPI(title="Контрольная работа №1", 
                      description="Технологии разработки серверных приложений")

feedbacks_list = []
feedbacks_validated_list = []
# 1.4 Экземпляр пользователя
user_instance = models.User(name="Крестин Кирилл", id=1)

# 1.1
@application.get("/")
async def root():
    """
    Задание 1.1: Корневой маршрут
    """
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# 1.2
@application.get("/html")
async def get_html():
    """
    Задание 1.2: Возвращает HTML страницу
    """
    return FileResponse("index.html")

#1.3
@application.post("/calculate")
async def calculate(num1: float, num2: float):
    """
    Задание 1.3: POST запрос для суммирования двух чисел
    Пример: /calculate?num1=5&num2=10
    """
    result = num1 + num2
    return {"result": result}

# 1.4
@application.get("/users")
async def get_user():
    """
    Задание 1.4: Возвращает данные пользователя
    """
    return user_instance

# 1.5
@application.post("/user")
async def check_user_age(user: models.UserWithAge):
    """
    Задание 1.5: Проверяет, является ли пользователь совершеннолетним
    """
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# 2.1
@application.post("/feedback")
async def submit_feedback(feedback: models.Feedback):
    """
    Задание 2.1: Принимает отзывы и сохраняет их
    """
    feedbacks_list.append(feedback)
    
    return {
        "message": f"Feedback received. Thank you, {feedback.name}."
    }

@application.get("/feedbacks")
async def get_all_feedbacks():
    """
    Дополнительный маршрут для просмотра всех отзывов
    """
    return {"feedbacks": feedbacks_list, "count": len(feedbacks_list)}

# 2.2
@application.post("/feedback/v2", response_model=dict)
async def submit_feedback_validated(feedback: models.FeedbackValidated):
    """
    Задание 2.2: Валидированный отзыв с проверкой недопустимых слов
    """
    # Сохраняем отзыв в отдельный список
    feedbacks_validated_list.append(feedback)
    
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }

@application.get("/feedback/v2")
async def get_validated_feedbacks():
    """
    Дополнительный маршрут для просмотра всех валидированных отзывов
    """
    return {"feedbacks": feedbacks_validated_list, "count": len(feedbacks_validated_list)}

# Точка входа для запуска через python app.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:application", host="0.0.0.0", port=8000, reload=True)