package id.ac.polinema;

public class Student {

    private final String nim;
    private final String name;
    private final int year;
    private final String program;
    private final String gender;

    public Student(String nim, String name, int year, String program, String gender) {
        this.nim = nim;
        this.name = name;
        this.year = year;
        this.program = program;
        this.gender = gender;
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

    @Override
    public String toString() {
        return nim + " - " + name + " (" + year + ", " + program + ", " + gender + ")";
    }
}
