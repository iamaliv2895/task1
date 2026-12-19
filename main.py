import not_main
from rich.text import Text
from rich.console import Console 
import rich 
if __name__ == "__main__":
    list = [1,2,3,4,5,6,78]
    Console().print(Text(str(not_main.grades(list))))
