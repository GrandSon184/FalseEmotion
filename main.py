Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import random
... ideas = [
...     "Написать книгу",
...     "Создать мобильное приложение для заметок",
...     "Открыть онлайн-курс по программированию",
...     "Автоматизировать учёт расходов",
...     "Сделать Telegram-бота для погоды"
... ]
... def main():
...     idea = random.choice(ideas)
...     print(f"Ваша идея: {idea}")
... if __name__ == "__main__":
...     main()
... 
