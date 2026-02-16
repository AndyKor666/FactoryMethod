from Models.creator import Creator
from Models.concrete_product_a import ConcreteProductA

class ConcreteCreatorA(Creator):
    def createProduct(self):
        return ConcreteProductA()
