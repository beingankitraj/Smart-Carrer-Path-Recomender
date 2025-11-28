from models import CareerPath, Course

# Mock Data
CAREERS_DB = [
    CareerPath(
        id="c1",
        title="Data Scientist",
        description="Analyze complex data to help organizations make better decisions.",
        required_skills=["Python", "Machine Learning", "Statistics", "SQL", "Data Visualization"],
        average_salary="$120,000",
        growth_outlook="High",
        min_gpa=3.0
    ),
    CareerPath(
        id="c2",
        title="Frontend Developer",
        description="Build and maintain the user interface of web applications.",
        required_skills=["HTML", "CSS", "JavaScript", "React", "UI Design"],
        average_salary="$100,000",
        growth_outlook="High",
        min_gpa=2.5
    ),
    CareerPath(
        id="c3",
        title="Backend Developer",
        description="Build and maintain the server-side logic of web applications.",
        required_skills=["Python", "FastAPI", "SQL", "Docker", "API Design"],
        average_salary="$115,000",
        growth_outlook="High",
        min_gpa=2.8
    ),
    CareerPath(
        id="c4",
        title="Product Manager",
        description="Oversee the development and delivery of products.",
        required_skills=["Communication", "Project Management", "Agile", "User Research"],
        average_salary="$130,000",
        growth_outlook="Medium",
        min_gpa=3.2
    ),
    CareerPath(
        id="c5",
        title="Cybersecurity Analyst",
        description="Protect computer systems and networks from threats.",
        required_skills=["Network Security", "Linux", "Python", "Cryptography", "Risk Analysis"],
        average_salary="$110,000",
        growth_outlook="Very High",
        min_gpa=3.0
    )
]

COURSES_DB = [
    Course(
        id="co1",
        title="Machine Learning A-Z",
        provider="Udemy",
        difficulty="Intermediate",
        skills_covered=["Machine Learning", "Python", "Statistics"],
        url="#"
    ),
    Course(
        id="co2",
        title="Advanced CSS and Sass",
        provider="Coursera",
        difficulty="Advanced",
        skills_covered=["CSS", "UI Design"],
        url="#"
    ),
    Course(
        id="co3",
        title="FastAPI - The Complete Course",
        provider="Udemy",
        difficulty="Intermediate",
        skills_covered=["FastAPI", "Python", "API Design"],
        url="#"
    ),
    Course(
        id="co4",
        title="Google Project Management",
        provider="Coursera",
        difficulty="Beginner",
        skills_covered=["Project Management", "Agile", "Communication"],
        url="#"
    ),
    Course(
        id="co5",
        title="Introduction to Cyber Security",
        provider="edX",
        difficulty="Beginner",
        skills_covered=["Network Security", "Risk Analysis"],
        url="#"
    ),
    Course(
        id="co6",
        title="React - The Complete Guide",
        provider="Udemy",
        difficulty="Intermediate",
        skills_covered=["React", "JavaScript", "HTML"],
        url="#"
    )
]
