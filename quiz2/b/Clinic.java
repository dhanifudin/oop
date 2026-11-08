import java.util.*;

interface ClinicTerminal {
    void registerPatient(String name);
    void printBill(double amount);
    boolean scanInsuranceCard();
    void takeXray();
}

class FrontDesk implements ClinicTerminal {
    public void registerPatient(String name) { System.out.println("Registered " + name); }
    public void printBill(double amount) { System.out.println("Bill: Rp " + amount); }
    public boolean scanInsuranceCard() { return false; }
    public void takeXray() { }
}

abstract class Staff {
    abstract void prescribe(String drug);
}
class Doctor extends Staff {
    void prescribe(String drug) { System.out.println("Prescribed " + drug); }
}
class Nurse extends Staff {
    void prescribe(String drug) { throw new UnsupportedOperationException("Nurse cannot prescribe"); }
}

class Ward {
    void morningRound(List<Staff> team) {
        for (Staff s : team) {
            s.prescribe("Paracetamol");
        }
    }
}

class ConsultationFee {
    double priceFor(String specialty) {
        if (specialty.equals("GENERAL")) {
            return 50000;
        } else if (specialty.equals("DENTAL")) {
            return 120000;
        }
        return 0;
    }
}

class PostgresPatientStore {
    void save(String name) { System.out.println("Postgres saved " + name); }
}

class RegistrationService {
    private PostgresPatientStore store = new PostgresPatientStore();
    void register(String name) { store.save(name); }
}

class ReportService {
    void closeDay(List<Double> bills) {
        double total = 0;
        for (double b : bills) {
            total += b;
        }
        System.out.println("Archive saved: Rp " + total);
        System.out.println("Email sent to owner: Rp " + total);
    }
}
