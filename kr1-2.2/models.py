from pydantic import BaseModel, field_validator

class User(BaseModel):
    name: str
    age: int

class Feedback(BaseModel):
    name: str
    message: str

    @field_validator('name')
    def name_valid(cls,v):
        if len(v) < 2:
            raise ValueError('Имя должно содержать минимум 2 символа')
    
        if len(v) > 50:
            raise ValueError('Имя должно содержать максимум 50 символов')

        return v

    @field_validator('message')
    def message_valid(cls,v):
        if len(v) < 10:
            raise ValueError('Сообщение должно содержать минимум 10 символов')

        if len(v) > 500:
            raise ValueError('Сообщение должно содержать максимум 500 символов')

        stop_words = ['кринж','рофл','вайб']
        msg_lower = v.lower()

        for word in stop_words:
            if word in msg_lower:
                raise ValueError('Использование недопустимых слов')

        return v