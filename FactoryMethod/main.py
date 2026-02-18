from Models.concrete_factory1 import ConcreteFactory1
from Models.concrete_factory2 import ConcreteFactory2
from Controller.controller import ClientController
from View.view import ConsoleView


def main():
    view = ConsoleView()
    print("-> Using Factory 1 . . .\n")
    factory1 = ConcreteFactory1()
    client1 = ClientController(factory1, view)
    client1.someOperation()
    print("-> Using Factory 2 . . .\n")
    factory2 = ConcreteFactory2()
    client2 = ClientController(factory2, view)
    client2.someOperation()

if __name__ == "__main__":
    main()
