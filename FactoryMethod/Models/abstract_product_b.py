from abc import ABC, abstractmethod

class AbstractProductB(ABC):

    @abstractmethod
    def usefulFunctionB(self):
        pass

    @abstractmethod
    def anotherUsefulFunctionB(self, collaborator):
        pass
