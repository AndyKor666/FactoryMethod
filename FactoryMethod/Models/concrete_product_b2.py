from Models.abstract_product_b import AbstractProductB

class ConcreteProductB2(AbstractProductB):

    def usefulFunctionB(self):
        return "Result of Product B2"

    def anotherUsefulFunctionB(self, collaborator):
        return f"B2 connecting with ({collaborator.usefulFunctionA()})"
