def add(a, b):
    """Складывает два числа и возвращает результат."""
    return a + b

def subtract(a, b):
    """Вычитает второе число из первого."""
    return a - b

def multiply(a, b):
    """Умножает два числа."""
    return a * b

def divide(a, b):
    """Делит первое число на второе. Вызывает ошибку при делении на ноль."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b

def undocumented_function(x):
    # У этой функции нет docstring, чтобы проверить работу заглушки
    return x * 2

class Calculator:
    """Простой калькулятор для выполнения базовых арифметических операций."""
    
    def __init__(self):
        """Инициализирует калькулятор."""
        self.history = []
        
    def calculate(self, operation, a, b):
        """Выполняет указанную операцию и сохраняет результат в историю."""
        if operation == 'add':
            result = add(a, b)
        elif operation == 'subtract':
            result = subtract(a, b)
        elif operation == 'multiply':
            result = multiply(a, b)
        elif operation == 'divide':
            result = divide(a, b)
        else:
            raise ValueError(f"Неизвестная операция: {operation}")
        
        self.history.append(result)
        return result

class HistoryManager:
    """Класс для управления историей вычислений (без docstring у методов)."""
    
    def __init__(self):
        self.records = []
        
    def add_record(self, record):
        # Нет docstring
        self.records.append(record)
        
    def clear_history(self):
        # Нет docstring
        self.records.clear()
