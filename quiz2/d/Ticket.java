import java.util.*;

interface TicketMachine {
    void sellTicket(String seat);
    void refundTicket(String seat);
    String printSeatMap();
    boolean scanBarcode(String code);
}

class KioskMachine implements TicketMachine {
    public void sellTicket(String seat) { System.out.println("Sold " + seat); }
    public void refundTicket(String seat) { }
    public String printSeatMap() { return null; }
    public boolean scanBarcode(String code) { return true; }
}

abstract class Ticket {
    protected String seat;
    Ticket(String seat) { this.seat = seat; }
    abstract double price();
}
class RegularTicket extends Ticket {
    RegularTicket(String seat) { super(seat); }
    double price() { return 100000; }
}
class FreePass extends Ticket {
    FreePass(String seat) { super(seat); }
    double price() { throw new UnsupportedOperationException("Free pass has no price"); }
}

class PriceList {
    double priceFor(String category) {
        if (category.equals("VIP")) {
            return 300000;
        } else if (category.equals("REGULAR")) {
            return 100000;
        }
        return 0;
    }
}

class PaypalGateway {
    void charge(double amount) { System.out.println("PayPal charged " + amount); }
}

class BoxOffice {
    private List<Ticket> sold = new ArrayList<>();
    private PaypalGateway gateway = new PaypalGateway();
    void sell(Ticket t) {
        sold.add(t);
        gateway.charge(t.price());
        System.out.println("Ticket printed: seat " + t.seat);
    }
    void printAllSeats() {
        for (Ticket t : sold) {
            System.out.println(t.seat);
        }
    }
}
