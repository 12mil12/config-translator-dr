"""Разбор учебного конфигурационного языка с помощью Lark."""
from lark import Lark, Transformer
from lark.exceptions import UnexpectedInput
from src.errors import ConfigSyntaxError

GRAMMAR = r"""
    start: statement*

    ?statement: define_stmt | value

    define_stmt: "(" "define" NAME value ")"

    ?value: number
          | array
          | dict
          | const_ref
          | NAME

    const_ref: "${" NAME "}"

    array: "<<" [value ("," value)*] ">>"

    dict: "([" [pair ("," pair)*] "])"
    pair: NAME ":" value

    number: OCTAL

    OCTAL: /0[oO][0-7]+/
    NAME: /[a-zA-Z][a-zA-Z0-9]*/

    %import common.WS
    %ignore WS
    %ignore /{{!--(.|\n)*?--}}/
"""


class _AstBuilder(Transformer):
    """Преобразует дерево разбора Lark в структуры Python."""

    def number(self, items):
        return int(items[0][2:], 8)

    def array(self, items):
        return {"__type__": "array", "items": list(items)}

    def dict(self, items):
        return {"__type__": "dict", "entries": dict(items)}

    def pair(self, items):
        return (str(items[0]), items[1])

    def const_ref(self, items):
        return {"__type__": "const_ref", "name": str(items[0])}

    def define_stmt(self, items):
        return {
            "__type__": "define",
            "name": str(items[0]),
            "value": items[1],
        }

    def NAME(self, token):
        return {"__type__": "name", "value": str(token)}

    def start(self, items):
        return list(items)


def parse(text: str):
    """Разбирает текст конфигурации и возвращает AST.

    При синтаксической ошибке выбрасывает ConfigSyntaxError.
    """
    parser = Lark(GRAMMAR, parser="lalr", start="start")
    try:
        tree = parser.parse(text)
    except UnexpectedInput as e:
        raise ConfigSyntaxError(
            str(e).split("\n")[0],
            getattr(e, "line", 0),
            getattr(e, "column", 0),
        )
    return _AstBuilder().transform(tree)