#Совместимость pymorphy2 (внутри Natasha) с Python 3.11+.
#Импортировать ДО natasha
import inspect
from collections import namedtuple

if not hasattr(inspect, "getargspec"):          # API удалён в новых Python
    ArgSpec = namedtuple("ArgSpec", "args varargs keywords defaults")

    def _getargspec(func):
        spec = inspect.getfullargspec(func)     # действующий аналог
        return ArgSpec(spec.args, spec.varargs, spec.varkw, spec.defaults)

    inspect.getargspec = _getargspec            # возвращаем старый интерфейс