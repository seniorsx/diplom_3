class Urls:
    MAIN_PAGE = "https://stellarburgers.nomoreparties.site/"
    LOGIN_PAGE = MAIN_PAGE + "login"
    FORGOT_PASSWORD = MAIN_PAGE + "forgot-password"
    PERSONAL_ACCOUNT = MAIN_PAGE + "account/profile"
    RESET_PASSWORD = MAIN_PAGE + "reset-password"
    ORDERS_HISTORY = MAIN_PAGE + "account/order-history"
    FEED_OF_ORDERS = MAIN_PAGE + "feed"

class ApiUrls:

    CREATE_USER = Urls.MAIN_PAGE + '/api/auth/register'
    DELETE_USER = Urls.MAIN_PAGE + '/api/auth/user'
    LOGIN_USER = Urls.MAIN_PAGE + '/api/auth/login'
    CREATE_ORDER = Urls.MAIN_PAGE + '/api/orders'