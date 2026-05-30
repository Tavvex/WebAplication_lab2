from flask import Flask, render_template, request, make_response

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

@app.route('/')
def index():
    """Главная страница со ссылками на все разделы"""
    return render_template('index.html')

# === Часть 1. Отображение данных запроса ===

@app.route('/url-params')
def url_params():
    """Страница с отображением параметров URL"""
    # request.args содержит все параметры из URL (то, что после ?)
    params = request.args
    return render_template('url_params.html', params=params)

@app.route('/headers')
def headers():
    """Страница с отображением заголовков запроса"""
    # request.headers содержит все HTTP заголовки
    headers = dict(request.headers)
    return render_template('headers.html', headers=headers)

@app.route('/cookies')
def cookies():
    """Страница с отображением cookie"""
    # request.cookies содержит все cookie, отправленные браузером
    cookies = dict(request.cookies)
    return render_template('cookies.html', cookies=cookies)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Страница с формой авторизации и отображением введенных данных"""
    if request.method == 'POST':
        # Получаем данные из формы
        username = request.form.get('username')
        password = request.form.get('password')
        remember = request.form.get('remember') == 'on'
        
        # Передаем данные обратно в шаблон для отображения
        return render_template('login.html', 
                             username=username, 
                             password=password,
                             remember=remember,
                             submitted=True)
    
    # GET запрос - просто показываем форму
    return render_template('login.html', submitted=False)

# === Часть 2. Форма с обработкой ошибок ===

def validate_phone(phone):
    """
    Валидация номера телефона
    Возвращает (is_valid, error_message, cleaned_phone)
    """
    # Допустимые символы: цифры, пробелы, (), -, ., +
    allowed_chars = set('0123456789 ()-.+')
    
    # Проверяем на недопустимые символы
    for char in phone:
        if char not in allowed_chars:
            return False, 'Недопустимый ввод. В номере телефона встречаются недопустимые символы.', None
    
    # Извлекаем только цифры
    digits = ''.join([c for c in phone if c.isdigit()])
    
    # Проверяем количество цифр
    if len(digits) < 10 or len(digits) > 11:
        return False, 'Недопустимый ввод. Неверное количество цифр.', None
    
    # Проверка на 11 цифр (должен начинаться с 7 или 8)
    if len(digits) == 11:
        if digits[0] not in ['7', '8']:
            return False, 'Недопустимый ввод. Неверное количество цифр.', None
    
    return True, '', digits

def format_phone(digits):
    """
    Форматирует номер в формат 8-***-***-**-**
    """
    if len(digits) == 11:
        # Если 11 цифр и начинается с 7 или 8, меняем первую на 8
        if digits[0] in ['7', '8']:
            digits = '8' + digits[1:]
    else:
        # Если 10 цифр, добавляем 8 в начало
        digits = '8' + digits
    
    # Форматируем: 8-123-456-78-90
    return f"{digits[0]}-{digits[1:4]}-{digits[4:7]}-{digits[7:9]}-{digits[9:11]}"

@app.route('/phone', methods=['GET', 'POST'])
def phone():
    """Страница с формой для ввода номера телефона"""
    result = None
    error = None
    phone_value = ''
    
    if request.method == 'POST':
        phone_value = request.form.get('phone', '')
        is_valid, error_msg, digits = validate_phone(phone_value)
        
        if is_valid:
            # Форматируем номер
            result = format_phone(digits)
        else:
            error = error_msg
    
    return render_template('phone.html', 
                         result=result, 
                         error=error, 
                         phone_value=phone_value)

if __name__ == '__main__':
    app.run(debug=True)