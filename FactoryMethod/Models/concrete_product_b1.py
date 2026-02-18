from Models.abstract_product_b import AbstractProductB

class ConcreteProductB1(AbstractProductB):

    def usefulFunctionB(self):
        return "Result of Product B1"

    def anotherUsefulFunctionB(self, collaborator):
        return f"B1 connecting with ({collaborator.usefulFunctionA()})"
