
BASE_URL = "https://stellarburgers.nomoreparties.site"

REGISTER = "/api/auth/register"   # POST
LOGIN    = "/api/auth/login"      # POST
LOGOUT   = "/api/auth/logout"     # POST (по refreshToken)
TOKEN    = "/api/auth/token"      # POST (refresh)

USER     = "/api/auth/user"       # GET / PATCH / DELETE

INGREDIENTS = "/api/ingredients"  # GET
ORDERS      = "/api/orders"       # POST (создать заказ), GET (заказы пользователя)

PASSWORD_RESET         = "/api/password-reset"
PASSWORD_RESET_CONFIRM = "/api/password-reset/reset"
