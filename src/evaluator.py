"""Обход AST: выполнение define и подстановка ${name}."""
from src.errors import UndefinedConstantError


class Evaluator:
    """Вычислитель константных выражений."""

    def __init__(self):
        self.constants = {}

    def eval(self, node):
        """Рекурсивно вычисляет значение узла AST."""
        if not isinstance(node, dict):
            return node

        node_type = node.get("__type__")

        if node_type == "define":
            value = self.eval(node["value"])
            self.constants[node["name"]] = value
            return None

        if node_type == "const_ref":
            name = node["name"]
            if name not in self.constants:
                raise UndefinedConstantError(
                    f"Не определена константа: {name}"
                )
            return self.constants[name]

        if node_type == "array":
            return [self.eval(x) for x in node["items"]]

        if node_type == "dict":
            return {
                key: self.eval(value)
                for key, value in node["entries"].items()
            }

        if node_type == "name":
            return node["value"]

        return node

    def run(self, ast):
        """Выполняет весь AST и возвращает список результатов."""
        results = []
        for statement in ast:
            value = self.eval(statement)
            if value is not None:
                results.append(value)
        return results