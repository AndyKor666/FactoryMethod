from Controller.controller import FactoryController
from View.view import ConsoleView

def main():
    view=ConsoleView()
    controller=FactoryController(view)
    controller.run_creator_a()
    controller.run_creator_b()

if __name__ == "__main__":
    main()
