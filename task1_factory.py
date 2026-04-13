from abc import ABC, abstractmethod
import logging

# Configure logging instead of using print
logging.basicConfig(level=logging.INFO)


# Abstract base class for all vehicles
class Vehicle(ABC):
    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    # Abstract method that must be implemented by subclasses
    @abstractmethod
    def start_engine(self) -> None:
        pass


# Concrete implementation for Car
class Car(Vehicle):
    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Engine started")


# Concrete implementation for Motorcycle
class Motorcycle(Vehicle):
    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Motorcycle started")


# Abstract factory defining methods for creating vehicles
class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Vehicle:
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        pass


# Factory for US-specific vehicles
class USVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(make, f"{model} (US Spec)")

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(make, f"{model} (US Spec)")


# Factory for EU-specific vehicles
class EUVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(make, f"{model} (EU Spec)")

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(make, f"{model} (EU Spec)")


# Entry point of the program
if __name__ == "__main__":
    # Choose factory depending on region
    factory = USVehicleFactory()

    # Create vehicles via factory
    car = factory.create_car("Ford", "Mustang")
    bike = factory.create_motorcycle("Harley-Davidson", "Sportster")

    # Start engines
    car.start_engine()
    bike.start_engine()
    