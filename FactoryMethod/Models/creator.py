from abc import ABC, abstractmethod

class Creator(ABC):
    @abstractmethod
    def createProduct(self):
        pass
    def someOperation(self):
        product = self.createProduct()
        return f"Creator worked with -> {product.doStuff()}"
