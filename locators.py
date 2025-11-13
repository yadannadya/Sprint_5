from selenium.webdriver.common.by import By


button_account = (By.XPATH, ".//p[text()='Личный Кабинет']/parent::a") # Кнопка Личный кабинен в шапке страницы
recover_password = (By.LINK_TEXT, "Восстановить пароль") # Ссылка на форму Восстановления пароля
link_registration = (By.LINK_TEXT, "Зарегистрироваться") # Ссылка на форму Регистрации
link_login = (By.LINK_TEXT, "Войти") # Ссылка на форму Входа
button_login_in_acc = (By.XPATH, ".//button[text()='Войти в аккаунт']") # Кнопка Вход с начальной страницы
button_login = (By.XPATH, ".//button[text()='Войти']") # Кнопка Вход на странице личного кабинета
button_registration = (By.XPATH, ".//button[text()='Зарегистрироваться']") # Кнопка Зарегистрироваться
name_input = (By.XPATH, ".//label[text()='Имя']/following-sibling::input") # Поле ввода Имени
email_input_reg = (By.XPATH, ".//label[text()='Email']/following-sibling::input") # Поле ввода Email для регистрации
email_input = (By.XPATH, ".//input[@name= 'name']") # Поле ввода Email  для входа
password_input = (By.XPATH, ".//input[@name= 'Пароль']") # Поле ввода пароля 
button_logout = (By.XPATH, ".//button[text()='Выход']") # Кнопка Выход

error_password = (By.XPATH, ".//div[@class='input pr-6 pl-6 input_type_password input_size_default input_status_error']") # Ошибка длины пароля
button_check = (By.XPATH, ".//button[text()='Оформить заказ']") # Кнопка Оформить заказ


link_constructor = (By.XPATH, ".//p[text()='Конструктор']/parent::a") # Кнопка Конструктор 
link_logo = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']/a") # Ссылка в Логотипе


button_sauce = (By.XPATH, ".//span[text()='Соусы']") # Кнопка перехода к Соусам
button_bread = (By.XPATH, ".//span[text()='Булки']")# Кнопка перехода к Булкам
button_filling = (By.XPATH, ".//span[text()='Начинки']") # Кнопка перехода к Начинкам

h2_sauce = (By.XPATH, ".//h2[text()='Соусы']") # Заголовок Соусы
h2_bread = (By.XPATH, ".//h2[text()='Булки']") # Заголовок Булки
h2_filling = (By.XPATH, ".//h2[text()='Начинки']") # Заголовок Начинки