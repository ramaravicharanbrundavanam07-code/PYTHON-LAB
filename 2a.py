

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.running = False

    def start(self):
        if not self.running:
            self.running = True
            print(f"{self.make} {self.model} started.")
        else:
            print(f"{self.make} {self.model} is already running.")

    def stop(self):
        if self.running:
            self.running = False
            print(f"{self.make} {self.model} stopped.")
        else:
            print(f"{self.make} {self.model} is already stopped.")


car1 = Car("Toyota", "Corolla", 2020)
car1.start()
car1.stop()
