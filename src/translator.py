"""Трансляция AST учебного языка в промежуточное дерево значений."""

from src.errors import SemanticErrorConfLang


class Translator:
    """Обходит AST и вычисляет значения констант."""

    MAX_DEPTH = 50

    def __init__(self):
        """Создаёт пустую таблицу констант."""
        self.constants = {}

    def translate(self, tree):
        """Возвращает словарь имён констант и их значений."""
        visitor = _ConfVisitor(self)
        visitor.visit(tree)
        return self.constants


class _ConfVisitor:
    """Visitor поверх сгенерированного ANTLR-дерева."""

    def __init__(self, translator):
        self.tr = translator
        self.depth = 0

    def visit(self, node):
        """Рекурсивный обход узла по имени класса."""
        method = 'visit' + type(node).__name__
        return getattr(self, method, self.generic_visit)(node)

    def generic_visit(self, node):
        """Обход всех детей узла."""
        for child in node.getChildren():
            self.visit(child)
        return None

    def visitProgram(self, ctx):
        """Обрабатывает последовательность объявлений."""
        for stmt in ctx.statement():
            self.visit(stmt)

    def visitStatement(self, ctx):
        """Разбирает одно объявление const."""
        self.visit(ctx.constDecl())

    def visitConstDecl(self, ctx):
        """Сохраняет значение константы в таблицу."""
        name = ctx.NAME().getText()
        self.depth = 0
        value = self.visit(ctx.value())
        self.tr.constants[name] = value

    def visitValue(self, ctx):
        """Возвращает конкретное значение."""
        return self.visit(ctx.getChild(0))

    def visitNumber(self, ctx):
        """Преобразует число в float."""
        text = ctx.NUMBER().getText()
        return float(text)

    def visitString(self, ctx):
        """Извлекает содержимое строки q(...)."""
        raw = ctx.STRING().getText()
        return raw[2:-1]

    def visitArray(self, ctx):
        """Возвращает список значений."""
        return [self.visit(v) for v in ctx.value()]

    def visitDictionary(self, ctx):
        """Возвращает словарь имя -> значение."""
        result = {}
        for pair in ctx.pair():
            key, val = self.visit(pair)
            result[key] = val
        return result

    def visitPair(self, ctx):
        """Возвращает (имя, значение) пары словаря."""
        name = ctx.NAME().getText()
        value = self.visit(ctx.value())
        return name, value

    def visitConstRef(self, ctx):
        """Подставляет ранее объявленную константу."""
        name = ctx.NAME().getText()
        if name not in self.tr.constants:
            raise SemanticErrorConfLang(
                f"Неизвестная константа: {name}"
            )
        self.depth += 1
        if self.depth > self.tr.MAX_DEPTH:
            raise SemanticErrorConfLang(
                "Превышена глубина вложенности констант"
            )
        value = self.tr.constants[name]
        self.depth -= 1
        return value
