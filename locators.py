from selenium.webdriver.common.by import By


button_account = (By.XPATH, "//*[@id='root']/div/header/nav/a/p") # Кнопка Личный кабинен в шапке страницы
recover_password = (By.LINK_TEXT, "Восстановить пароль") # Ссылка на форму Восстановления пароля
registration = (By.XPATH, "//*[@id='root']/div/main/div/div/p[1]/a") # Ссылка на форму Регистрации
link_login = (By.LINK_TEXT, "Войти") # Ссылка на форму Входа
button_login_in_acc = (By.XPATH, ".//button[text()='Войти в аккаунт']") # Кнопка Вход с начальной страницы
button_login = (By.XPATH, ".//button[text()='Войти']") # Кнопка Вход на странице личного кабинета
button_registration = (By.XPATH, ".//button[text()='Зарегистрироваться']") # Кнопка Зарегистрироваться
name_input = (By.XPATH, "//fieldset[1]/div/div/input") # Поле ввода Имени
email_input_reg = (By.XPATH, "//fieldset[2]/div/div/input") # Поле ввода Email для регистрации
email_input = (By.XPATH, "//fieldset[1]/div/div/input") # Поле ввода Email  для входа
password_input = (By.XPATH, ".//input[@name= 'Пароль']") # Поле ввода пароля 
button_logout = (By.XPATH, ".//button[text()='Выход']") # Кнопка Выход

error_password = (By.XPATH, ".//div[@class='input pr-6 pl-6 input_type_password input_size_default input_status_error']") # Ошибка длины пароля
button_check = (By.XPATH, ".//button[text()='Оформить заказ']") # Кнопка Оформить заказ


link_constructor = (By.XPATH, "html/body/div/div/header/nav/ul/li[1]/a") # Кнопка Конструктор .//p[text()='Конструктор']
link_logo = (By.XPATH, "/html/body/div/div/header/nav/div/a") # Ссылка в Логотипе


button_sauce = (By.XPATH, ".//span[text()='Соусы']") # Кнопка перехода к Соусам
button_bread = (By.XPATH, ".//span[text()='Булки']")# Кнопка перехода к Булкам
button_filling = (By.XPATH, ".//span[text()='Начинки']") # Кнопка перехода к Начинкам

h2_sauce = (By.XPATH, ".//h2[text()='Соусы']") # Заголовок Соусы
h2_bread = (By.XPATH, ".//h2[text()='Булки']") # Заголовок Булки
h2_filling = (By.XPATH, ".//h2[text()='Начинки']") # Заголовок Начинки