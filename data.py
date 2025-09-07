import fakers

class Urls:
    burger_url = 'https://stellarburgers.nomoreparties.site/'
    register_user = 'api/auth/register'
    user_info = 'api/auth/user'
    login = 'api/auth/login'
    order = 'api/orders'
    ingredients = 'api/ingredients'

class InvalidUser:
    data = {'password': fakers.generated_password(), 'name': fakers.generated_login()}
    data_2 = {'email': fakers.generated_email(), 'password': fakers.generated_password()}
