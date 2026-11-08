import java.util.*;

abstract class Notification {
    protected String recipient;
    Notification(String recipient) { this.recipient = recipient; }
    abstract String send() throws InvalidRecipientException;
    String describe() { return "To " + recipient; }
}
interface Retryable { int maxRetries(); }
class InvalidRecipientException extends Exception {
    InvalidRecipientException(String message) { super(message); }
}

class EmailNotification extends Notification implements Retryable {
    EmailNotification(String recipient) { super(recipient); }
    String send() throws InvalidRecipientException {
        if (!recipient.contains("@")) {
            throw new InvalidRecipientException("Bad email: " + recipient);
        }
        return "Email sent to " + recipient;
    }
    public int maxRetries() { return 3; }
}

class SmsNotification extends Notification {
    SmsNotification(String recipient) { super(recipient); }
    String send() { return "SMS sent to " + recipient; }
    @Override
    String describe() { return "SMS " + super.describe(); }
}

class Main {
    public static void main(String[] args) {
        List<Notification> queue = new ArrayList<>();
        queue.add(new EmailNotification("nadia@mail.com"));
        queue.add(new SmsNotification("0812-1111"));
        queue.add(new EmailNotification("sari.mail.com"));
        Map<String, Notification> byId = new HashMap<>();
        byId.put("N1", queue.get(0));
        byId.put("N2", queue.get(1));
        for (Notification n : queue) {
            try {
                System.out.println(n.send());
                if (n instanceof Retryable r) {
                    System.out.println("Retries: " + r.maxRetries());
                }
            } catch (InvalidRecipientException e) {
                System.out.println("Failed: " + e.getMessage());
            }
        }
        System.out.println(byId.get("N2").describe());
    }
}
