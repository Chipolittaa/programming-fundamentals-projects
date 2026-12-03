from prng import MyPRNG
import sys
import time
import inspect
from functools import wraps
from typing import Any, Callable, TypeVar, cast

F = TypeVar('F', bound=Callable[..., Any])

class shuffle_str_args:
    def __init__(self, prng: MyPRNG, filename: str | None = None):
        self.prng: MyPRNG = prng
        self.filename: str | None = filename

    def _decorate_method(self, func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            new_args: list[Any] = [self.prng.shuffle_str(arg) if isinstance(arg, str) else arg for arg in args]
            new_kwargs: dict[str, Any] = {k: self.prng.shuffle_str(v) if isinstance(v, str) else v for k, v in kwargs.items()}
            result: Any = func(*new_args, **new_kwargs)

            processed = sum(isinstance(arg, str) for arg in args)
            processed += sum(isinstance(v, str) for v in kwargs.values())

            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            log_entry = (
                f"{timestamp} {func.__qualname__}: "
                f"processed {processed} string argument(s)\\n"
            )

            if self.filename:
                with open(self.filename, 'a', encoding='utf-8') as f:
                    f.write(log_entry)
            else:
                sys.stderr.write(log_entry)
            return result
        return cast(F, wrapper)

    def __call__(self, obj: F | type) -> F | type:
        if inspect.isclass(obj):
            for name, method in vars(obj).items():
                if name.startswith("__"):
                    continue

                if isinstance(method, staticmethod):
                    wrapped = self._decorate_method(method.__func__)
                    setattr(obj, name, staticmethod(wrapped))
                elif isinstance(method, classmethod):
                    wrapped = self._decorate_method(method.__func__)
                    setattr(obj, name, classmethod(wrapped))
                elif inspect.isfunction(method):
                    setattr(obj, name, self._decorate_method(method))

            return obj

        return self._decorate_method(obj)
