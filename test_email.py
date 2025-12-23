

from scr import generate_email


def test_generate_email():
    assert generate_email("ivan ivanov", "company.com") == "ivan.ivanov@company.com"
    assert generate_email("ALEX PETROV", "test.org") == "alex.petrov@test.org"
  
from scr import is_strong_password 
def test_is_strong_password():
      assert is_strong_password("123456") == False
      assert is_strong_password("1234567") == True 
      assert is_strong_password("abc") == False