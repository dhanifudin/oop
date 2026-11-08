import java.util.*;

abstract class Payment {
    protected String payer;
    Payment(String payer) { this.payer = payer; }
    abstract String pay() throws InvalidAmountException;
    String describe() { return "Payer " + payer; }
}
interface Refundable { int refundDays(); }
class InvalidAmountException extends Exception {
    InvalidAmountException(String message) { super(message); }
}

class CardPayment extends Payment implements Refundable {
    private int amount;
    CardPayment(String payer, int amount) { super(payer); this.amount = amount; }
    String pay() throws InvalidAmountException {
        if (amount <= 0) {
            throw new InvalidAmountException("Bad amount: " + amount);
        }
        return "Card paid " + amount;
    }
    public int refundDays() { return 14; }
}

class CashPayment extends Payment {
    private int amount;
    CashPayment(String payer, int amount) { super(payer); this.amount = amount; }
    String pay() { return "Cash paid " + amount; }
    @Override
    String describe() { return "Cash " + super.describe(); }
}

class Main {
    public static void main(String[] args) {
        List<Payment> queue = new ArrayList<>();
        queue.add(new CardPayment("Rina", 150000));
        queue.add(new CardPayment("Dodi", 0));
        queue.add(new CashPayment("Sita", 20000));
        Map<String, Payment> byId = new HashMap<>();
        byId.put("P1", queue.get(0));
        byId.put("P2", queue.get(2));
        for (Payment p : queue) {
            try {
                System.out.println(p.pay());
                if (p instanceof Refundable r) {
                    System.out.println("Refund days: " + r.refundDays());
                }
            } catch (InvalidAmountException e) {
                System.out.println("Failed: " + e.getMessage());
            }
        }
        System.out.println(byId.get("P2").describe());
    }
}
