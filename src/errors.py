"""Пользовательские исключения для единого формата ошибок."""


class ConfigSyntaxError(Exception):
    """Синтаксическая ошибка с указанием строки и столбца."""

    def __init__(self, message: str, line: int, column: int):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(
            f"Ошибка синтаксиса в строке {line}, "
            f"столбец {column}: {message}"
        )


class UndefinedConstantError(Exception):
    """Обращение к необъявленной константе."""

    pass