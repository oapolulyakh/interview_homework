import pytest
from solution import Solution

@pytest.mark.parametrize(
    'brackets,excepted',
    (('(((([{}]))))', "Сбалансированно"),
    ('[([])((([[[]]])))]{()}', "Сбалансированно"),
    ('{{[()]}}', 'Сбалансированно'),
    ('}{}', 'Несбалансированно'),
    ('{{[(])]}}', 'Несбалансированно')
     )
)
def test_various_brackets(brackets, excepted):
    result = Solution(brackets).check_correct_brackets()
    assert result == excepted, f'Результат со строкой "{brackets}" ожидался "{excepted}", решение вернуло "{result}"'