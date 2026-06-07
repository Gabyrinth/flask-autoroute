from flask import Blueprint, render_template, request
from utils.wrapper import Website
from utils.deco import http_get, http_post

class Default(Website):
    def __init__(self):
        self._app = Blueprint(self.__class__.__name__, __name__)
        super().__init__()
    # localhost/default/default
    @http_get
    def index(self) -> str:
        return "Default hello"
    # localhost/default/test
    @http_post
    def test(self) -> str:
        entry = request.form.get('username', 'none')
        return f"Your entry was: {entry}"
