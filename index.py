class Robot:
    def __init__(self,name,sys,color,manu):
        self.name=name
        self.system=sys
        self.color=color
        self.manufecturer=manu

    def intro(self):
        print("Hello!My name is ",self.name)
    def climax(self):
        print("I am a ",self.system," robot")
    def conclusion(self):
        print("I am ",self.color," in color and ",self.manufecturer," is my manufecturer company.")

robo=Robot('Robekub','AI','White','FE')
robo.intro()
robo.climax()
robo.conclusion()