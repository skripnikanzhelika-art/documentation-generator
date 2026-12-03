import ast
import os
import sys
from jinja2 import Template

# Шаблон для Markdown-файла
MD_TEMPLATE = """# Документация модуля {{ module_name }}

## Функции
{% for func in functions %}
### {{ func.name }}
{{ func.doc }}
{% endfor %}

## Классы
{% for cls in classes %}
### {{ cls.name }}
{{ cls.doc }}
{% if cls.methods %}
**Методы:**
{% for method in cls.methods %}
- {{ method.name }}: {{ method.doc }}
{% endfor %}
{% endif %}
{% endfor %}
"""

def parse_file(filepath):
    if not os.path.exists(filepath):
        print(f"Ошибка: Файл {filepath} не найден.")
        sys.exit(1)
    
    if not filepath.endswith('.py'):
        print("Ошибка: Файл должен иметь расширение .py")
        sys.exit(1)

    with open(filepath, 'r', encoding='utf-8') as f:
        source_code = f.read()

    tree = ast.parse(source_code)
    
    module_name = os.path.basename(filepath).replace('.py', '')
    functions = []
    classes = []

    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            doc = ast.get_docstring(node) or "Описание отсутствует"
            functions.append({"name": node.name, "doc": doc})
        elif isinstance(node, ast.ClassDef):
            doc = ast.get_docstring(node) or "Описание отсутствует"
            methods = []
            for child in node.body:
                if isinstance(child, ast.FunctionDef):
                    m_doc = ast.get_docstring(child) or "Описание отсутствует"
                    methods.append({"name": child.name, "doc": m_doc})
            classes.append({"name": node.name, "doc": doc, "methods": methods})

    return module_name, functions, classes

def generate_markdown(module_name, functions, classes, output_file="documentation.md"):
    template = Template(MD_TEMPLATE)
    result = template.render(
        module_name=module_name, 
        functions=functions, 
        classes=classes
    )
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(result)
    
    print(f"Документация успешно сгенерирована в файл {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Использование: python generator.py <путь_к_файлу.py>")
        sys.exit(1)
    
    filepath = sys.argv[1]
    module_name, functions, classes = parse_file(filepath)
    generate_markdown(module_name, functions, classes)
