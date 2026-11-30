package id.ac.polinema;

public class Student {

    private final String nim;
    private final String name;
    private final int year;
    private final String program;
    private final String gender;
    private final String status;

    /** A student from the form is always active. */
    public Student(String nim, String name, int year, String program, String gender) {
        this(nim, name, year, program, gender, "Active");
    }

    /** A student read from the database keeps the stored status. */
    public Student(String nim, String name, int year, String program, String gender,
            String status) {
        this.nim = nim;
        this.name = name;
        this.year = year;
        this.program = program;
        this.gender = gender;
        this.status = status;
    }

    public String getNim() {
        return nim;
    }

    public String getName() {
        return name;
    }

    public int getYear() {
        return year;
    }

    public String getProgram() {
        return program;
    }

    public String getGender() {
        return gender;
    }

    public String getStatus() {
        return status;
    }

    @Override
    public String toString() {
        return nim + " - " + name + " (" + year + ", " + program + ", " + gender
                + ", " + status + ")";
    }
}
