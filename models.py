from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
import re

# Задание 1.4 - базовая модель User
class User(BaseModel):
    name: str
    id: int

# Задание 1.5 - модель User с возрастом
class UserWithAge(BaseModel):
    name: str
    age: int

# Задание 2.1 - модель Feedback
class Feedback(BaseModel):
    name: str
    message: str

# Задание 2.2 - модель Feedback с валидацией
class FeedbackValidated(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя пользователя от 2 до 50 символов")
    message: str = Field(..., min_length=10, max_length=500, description="Сообщение от 10 до 500 символов")
    
    @field_validator('message')
    @classmethod
    def check_bad_words(cls, v: str) -> str:
        bad_words = ['кринж', 'рофл', 'вайб']
        v_lower = v.lower()
        
        for word in bad_words:
            pattern = r'\b' + re.escape(word) + r'\b'
            if re.search(pattern, v_lower):
                raise ValueError('Использование недопустимых слов')
        
        return v