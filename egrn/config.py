# Имена файлов и каталогов относительно каталога данных.
ADDRESSES_FILE = "addresses2.xlsx"
RESULTS_FILE = "result.xlsx"
RESULTS_SHEET = "Результаты"
SCREENSHOTS_DIR = "screenshots"
ERROR_DETAIL_FILE = "error_detail.png"

# Размер области страницы Chromium в пикселях.
VIEWPORT_WIDTH = 1900
VIEWPORT_HEIGHT = 930

# Паузы в секундах. Дробные значения допустимы.
SEARCH_DELAY_SECONDS = 4  # Между поисками разных адресов.
ADDRESS_DELAY_SECONDS = 1  # После заполнения адреса, перед нажатием на кнопку поиска.
RESULT_DELAY_SECONDS = 1  # После появления выдачи, в том числе пустой.
CARD_ANALYSIS_DELAY_SECONDS = 1.5  # Перед чтением открывшейся карточки.
AFTER_SCREENSHOT_DELAY_SECONDS = 1  # После снимка карточки, в том числе последнего.

# Тайм-ауты и интервалы Playwright в миллисекундах.
DEFAULT_TIMEOUT_MS = 30_000  # Операции браузера, ожидание выдачи и снимок карточки.
SEARCH_BUTTON_TIMEOUT_MS = 15_000  # Ожидание активной кнопки поиска после ввода адреса.
CARD_GRACE_MS = 1_000  # Ожидание карточки после исчезновения индикатора или после клика без него.
CARD_POLL_MS = 25  # Интервал проверки появления карточки.

SEARCH_ATTEMPTS = 3  # Всего попыток получить новую выдачу по одному адресу.
SEARCH_BUTTON_RETRIES = 3  # Дополнительные попытки после тайм-аута кнопки поиска.
