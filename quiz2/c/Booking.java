import java.util.*;

abstract class Booking {
    protected String guest;
    Booking(String guest) { this.guest = guest; }
    abstract String confirm() throws InvalidNightsException;
    String describe() { return "Guest " + guest; }
}
interface Cancellable { int freeCancelDays(); }
class InvalidNightsException extends Exception {
    InvalidNightsException(String message) { super(message); }
}

class HotelBooking extends Booking implements Cancellable {
    private int nights;
    HotelBooking(String guest, int nights) { super(guest); this.nights = nights; }
    String confirm() throws InvalidNightsException {
        if (nights <= 0) {
            throw new InvalidNightsException("Bad nights: " + nights);
        }
        return "Hotel booked for " + guest;
    }
    public int freeCancelDays() { return 2; }
    @Override
    String describe() { return "Hotel " + super.describe(); }
}

class FlightBooking extends Booking {
    FlightBooking(String guest) { super(guest); }
    String confirm() { return "Flight booked for " + guest; }
}

class Main {
    public static void main(String[] args) {
        List<Booking> queue = new ArrayList<>();
        queue.add(new HotelBooking("Citra", 0));
        queue.add(new FlightBooking("Budi"));
        queue.add(new HotelBooking("Ayu", 3));
        Map<String, Booking> byId = new HashMap<>();
        byId.put("B1", queue.get(2));
        byId.put("B2", queue.get(1));
        for (Booking b : queue) {
            try {
                System.out.println(b.confirm());
                if (b instanceof Cancellable c) {
                    System.out.println("Free cancel: " + c.freeCancelDays() + " days");
                }
            } catch (InvalidNightsException e) {
                System.out.println("Failed: " + e.getMessage());
            }
        }
        System.out.println(byId.get("B1").describe());
    }
}
