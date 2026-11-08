import java.util.*;

interface LearningPlatform {
    void streamVideo(String title);
    void submitQuiz(int score);
    void openChat();
    String exportCertificate();
}

class BasicPlatform implements LearningPlatform {
    public void streamVideo(String title) { System.out.println("Streaming " + title); }
    public void submitQuiz(int score) { System.out.println("Score saved: " + score); }
    public void openChat() { }
    public String exportCertificate() { return null; }
}

abstract class Course {
    private String title;
    Course(String title) { this.title = title; }
    String getTitle() { return title; }
    abstract String getInstructor();
}
class LiveCourse extends Course {
    LiveCourse(String title) { super(title); }
    String getInstructor() { return "Dr. Sari"; }
}
class SelfPacedCourse extends Course {
    SelfPacedCourse(String title) { super(title); }
    String getInstructor() { throw new UnsupportedOperationException("No instructor"); }
}

class Catalog {
    private List<Course> courses = new ArrayList<>();
    void add(Course c) { courses.add(c); }
    void printInstructors() {
        for (Course c : courses) {
            System.out.println(c.getTitle() + " by " + c.getInstructor());
        }
    }
}

class DiscountRules {
    double discountFor(String memberType, double price) {
        if (memberType.equals("STUDENT")) {
            return price * 0.5;
        } else if (memberType.equals("ALUMNI")) {
            return price * 0.2;
        }
        return 0;
    }
}

class SmtpMailer {
    void send(String to, String body) { System.out.println("SMTP to " + to + ": " + body); }
}

class EnrollmentService {
    private SmtpMailer mailer = new SmtpMailer();
    void enroll(String student, Course course, double price) {
        System.out.println("Enrolled " + student + " in " + course.getTitle());
        System.out.println("Invoice: Rp " + price);
        mailer.send(student, "Welcome to " + course.getTitle());
    }
}
