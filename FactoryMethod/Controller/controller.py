class ClientController:

    def __init__(self, factory, view):
        self.factory = factory
        self.view = view

    def someOperation(self):
        productA = self.factory.createProductA()
        productB = self.factory.createProductB()

        res1 = productA.usefulFunctionA()
        res2 = productB.usefulFunctionB()
        res3 = productB.anotherUsefulFunctionB(productA)

        self.view.show_result(res1, res2, res3)
