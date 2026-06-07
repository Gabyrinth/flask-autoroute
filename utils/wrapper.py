from abc import ABC, abstractmethod
from typing import Union
from flask import Blueprint
from flask.typing import ResponseReturnValue

class Website(ABC):
    def __init__(self) -> None:
        self._add_route()
    
    @abstractmethod
    def index(self) -> ResponseReturnValue:
        pass

    def _add_route(self) -> None:
        base_path = f'/{self.__class__.__name__.lower()}'

        for name in dir(self):
            if name.startswith('_') or name == 'register':
                continue

            method = getattr(self, name)

            if not callable(method):
                continue
            
            path = getattr(method, "_path", None)

            if name == 'index' and path is None:
                path = base_path
            elif path is None:
                path= f'{base_path}/{name}'
                
            methods = getattr(method, "_method", ["GET"])
            
            self._app.add_url_rule(path,endpoint=name, view_func=method, methods=methods)

    @property
    def register(self) -> Blueprint:
        return self._app