import sys
import os

# add project root folder to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from logic import generate_password


def test_password_length():
    password = generate_password(8)
    assert len(password) == 8
