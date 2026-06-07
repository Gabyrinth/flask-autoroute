from flask import Flask
import pkgutil
import importlib
import controller
import inspect
from utils.wrapper import Website
from utils.deco import route, view

class Main(Website):
    def __init__(self) -> None:
        self._app = Flask(self.__class__.__name__, template_folder='view')

        self._add_controller()
        super().__init__()
    
    def _add_controller(self) -> None:
        for _, iter_module, _ in pkgutil.iter_modules(controller.__path__): # get all .py in controller folder
            module = importlib.import_module(f"controller.{iter_module}") # import the module

            for _, cls in inspect.getmembers(module, inspect.isclass): # find all classes of the module
                if cls.__module__ == module.__name__: # check if the its the right class
                    bpObject = cls() # Instance the Blueprint class
                    self._app.register_blueprint(bpObject.register) # register blueprint of the class
    def _mainloop(self) -> None:
        self._app.run('0.0.0.0', 80, debug=True) # using standard protocol for http:80 port=80 for debug

    @route('/')
    @view('temp.html')
    def index(self) -> str:
        return {"user": "23"}
    
    @view('temp.html')
    def test(self) -> str:
        return "Something went wrong"



if __name__ == "__main__":
    app = Main()
    app._mainloop()