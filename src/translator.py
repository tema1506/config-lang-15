import re
import math
from typing import Union, Any


class ConfigTranslator:
    """Класс для трансляции учебного языка в TOML."""

    def __init__(self, text: str):
        self.text = text
        self.lines = text.splitlines()
        self.constants = {}

    def _eval_postfix(self, expr: str) -> Union[int, float]:
        """Вычисление постфиксного выражения с поддержкой констант."""
        tokens = expr.split()
        stack = []
        for token in tokens:
            if token.isdigit():
                stack.append(int(token))
            elif token in self.constants:
                # Если токен - это имя константы, берем ее значение
                stack.append(self.constants[token])
            elif token in ('+', '-', '*', '/'):
                if len(stack) < 2:
                    raise ValueError("Недостаточно операндов")
                b = stack.pop()
                a = stack.pop()
                if token == '+':
                    stack.append(a + b)
                elif token == '-':
                    stack.append(a - b)
                elif token == '*':
                    stack.append(a * b)
                elif token == '/':
                    if b == 0:
                        raise ValueError("Деление на ноль")
                    stack.append(a / b)
            elif token == 'sqrt':
                if not stack:
                    raise ValueError("Недостаточно операндов")
                a = stack.pop()
                stack.append(math.sqrt(a))
            elif token == 'pow':
                if len(stack) < 2:
                    raise ValueError("Недостаточно операндов")
                b = stack.pop()
                a = stack.pop()
                stack.append(math.pow(a, b))
            else:
                raise ValueError(f"Неизвестный токен: {token}")
        if len(stack) != 1:
            raise ValueError("Неверное выражение")
        return stack[0]

    def _parse_value(self, val_str: str) -> Any:
        """Парсинг значений (числа, массивы, константы)."""
        val_str = val_str.strip()
        if val_str.startswith('!'):
            expr = val_str[1:].strip('{} ')
            return self._eval_postfix(expr)
        if val_str.startswith('[') and val_str.endswith(']'):
            inner = val_str[1:-1]
            if not inner.strip():
                return []
            items = inner.split(';')
            return [self._parse_value(i) for i in items if i.strip()]
        if re.match(r'^\d+$', val_str):
            return int(val_str)
        if val_str in self.constants:
            return self.constants[val_str]
        raise ValueError(f"Неизвестное значение: {val_str}")

    def translate(self) -> str:
        """Основной метод трансляции в TOML."""
        toml_lines = []
        for line in self.lines:
            line = line.strip()
            if not line:
                continue
            if line.startswith('(define'):
                pattern = r'\(define\s+([_a-z]\w*)\s+(.+)\)'
                match = re.match(pattern, line)
                if match:
                    name, val_expr = match.groups()
                    self.constants[name] = self._parse_value(val_expr)
                continue
            if '=' in line:
                key, val_expr = line.split('=', 1)
                key = key.strip()
                val = self._parse_value(val_expr)
                toml_lines.append(f"{key} = {self._to_toml_value(val)}")
        return "\n".join(toml_lines)

    def _to_toml_value(self, val: Any) -> str:
        """Конвертация Python значения в строку TOML."""
        if isinstance(val, list):
            items = ", ".join(str(v) for v in val)
            return f"[{items}]"
        return str(val)
