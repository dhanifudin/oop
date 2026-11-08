import java.util.*;

abstract class Delivery {
    protected String customer;
    Delivery(String customer) { this.customer = customer; }
    abstract String dispatch() throws MissingAddressException;
    String describe() { return "For " + customer; }
}
interface Trackable { String code(); }
class MissingAddressException extends Exception {
    MissingAddressException(String message) { super(message); }
}

class CourierDelivery extends Delivery implements Trackable {
    private String address;
    CourierDelivery(String customer, String address) { super(customer); this.address = address; }
    String dispatch() throws MissingAddressException {
        if (address.isEmpty()) {
            throw new MissingAddressException("No address for " + customer);
        }
        return "Courier sent to " + address;
    }
    public String code() { return "TRK-" + customer.length(); }
}

class PickupDelivery extends Delivery {
    PickupDelivery(String customer) { super(customer); }
    String dispatch() { return "Pickup ready for " + customer; }
    @Override
    String describe() { return "Pickup " + super.describe(); }
}
class Main {
    public static void main(String[] args) {
        List<Delivery> queue = new ArrayList<>();
        queue.add(new PickupDelivery("Gita"));
        queue.add(new CourierDelivery("Eko", "Jl. Mawar 5"));
        queue.add(new CourierDelivery("Fani", ""));
        Map<String, Delivery> byId = new HashMap<>();
        byId.put("D1", queue.get(0));
        byId.put("D2", queue.get(1));
        for (Delivery d : queue) {
            try {
                System.out.println(d.dispatch());
                if (d instanceof Trackable t) {
                    System.out.println("Code: " + t.code());
                }
            } catch (MissingAddressException e) {
                System.out.println("Failed: " + e.getMessage());
            }
        }
        System.out.println(byId.get("D1").describe());
    }
}
