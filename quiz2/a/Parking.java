import java.util.*;

interface ParkingDevice {
    void openGate();
    void printTicket(String plate);
    String scanPlate();
    void chargeEWallet(double amount);
}

class ManualGate implements ParkingDevice {
    public void openGate() { System.out.println("Gate opened by officer"); }
    public void printTicket(String plate) { System.out.println("Ticket: " + plate); }
    public String scanPlate() { return null; }
    public void chargeEWallet(double amount) { }
}

abstract class Vehicle {
    private String plate;
    Vehicle(String plate) { this.plate = plate; }
    String getPlate() { return plate; }
}
class Car extends Vehicle {
    Car(String plate) { super(plate); }
}
class Motorcycle extends Vehicle {
    Motorcycle(String plate) { super(plate); }
}
class Bicycle extends Vehicle {
    Bicycle() { super(null); }
    @Override
    String getPlate() { throw new UnsupportedOperationException("No plate"); }
}
class MySqlTicketStore {
    void save(String plate, double fee) { System.out.println("MySQL saved " + plate); }
}

class ParkingService {
    private List<Vehicle> parked = new ArrayList<>();
    private MySqlTicketStore store = new MySqlTicketStore();
    void checkIn(Vehicle v) { parked.add(v); }
    double calculateFee(String type, int hours) {
        if (type.equals("CAR")) {
            return hours * 3000;
        } else if (type.equals("MOTORCYCLE")) {
            return hours * 1000;
        }
        return 0;
    }
    void checkOut(Vehicle v, String type, int hours) {
        double fee = calculateFee(type, hours);
        store.save(v.getPlate(), fee);
        System.out.println("RECEIPT " + v.getPlate() + ": Rp " + fee);
        parked.remove(v);
    }
    void printAllPlates() {
        for (Vehicle v : parked) {
            System.out.println(v.getPlate());
        }
    }
}
