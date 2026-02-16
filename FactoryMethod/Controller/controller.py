from Models.concrete_creator_a import ConcreteCreatorA
from Models.concrete_creator_b import ConcreteCreatorB

class FactoryController:
    def __init__(self, view):
        self.view = view

    def run_creator_a(self):
        creator = ConcreteCreatorA()
        result = creator.someOperation()
        self.view.show_result(result)

    def run_creator_b(self):
        creator = ConcreteCreatorB()
        result = creator.someOperation()
        self.view.show_result(result)
