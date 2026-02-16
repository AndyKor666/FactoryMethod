from Models.creator import Creator
from Models.concrete_product_b import ConcreteProductB

class ConcreteCreatorB(Creator):
    def createProduct(self):
        return ConcreteProductB()
