from datetime import date

from sqlalchemy.orm import Session

from .models import Application, Deadline, HotLead, Project


def seed(db: Session) -> None:
    """Adds sample data, but only when the database is completely empty."""
    if any(db.query(model).first() for model in (Application, Project, HotLead, Deadline)):
        return

    db.add_all(
        [
            Application(company="Google", role="Software Engineering Intern", package="₹15 LPA",
                        location="Bengaluru", date_applied=date(2026, 11, 25), status="Applied"),
            Application(company="Microsoft", role="Data Science Intern", package="₹50k / month",
                        location="Hyderabad", date_applied=date(2026, 11, 18), status="Online Assessment"),
            Application(company="Flipkart", role="SDE Intern", package="₹45k / month",
                        location="Bengaluru", date_applied=date(2026, 11, 10), status="Interview"),
            Application(company="Zoho", role="Software Developer", package="₹8 LPA",
                        location="Chennai", date_applied=date(2026, 11, 2), status="Rejected"),
            Project(title="CreditWatch", github_url="https://github.com/your-username/credit-watch",
                    tech_stack=["Python", "Scikit-learn", "XGBoost", "Streamlit"]),
            Project(title="DataPilot", github_url="https://github.com/your-username/datapilot",
                    tech_stack=["Python", "LangGraph", "FastAPI", "PostgreSQL"]),
            HotLead(company="NVIDIA", role="AI/ML Intern"),
            HotLead(company="Google", role="Software Engineering Intern", deadline=date(2026, 12, 15)),
            HotLead(company="Microsoft", role="Data Science Intern"),
            Deadline(title="Technical Interview", company="Example Company", due_date=date(2026, 12, 2)),
            Deadline(title="Online Assessment", company="Example Company", due_date=date(2026, 12, 5)),
            Deadline(title="Application Deadline", company="Example Company", due_date=date(2026, 12, 10)),
        ]
    )
    db.commit()