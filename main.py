from typing import Annotated
from fastapi import FastAPI, Depends, Query, BackgroundTasks
from sqlmodel import Field, Session, SQLModel, create_engine, select
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from dotenv import load_dotenv

ATTORNEY_EMAIL = "[ATTORNEY_EMAIL]"
PENDING = "PENDING"
REACHED_OUT = "REACHED_OUT"

load_dotenv()

conf = ConnectionConfig(
    MAIL_USERNAME="[MAIL_USERNAME]",
    MAIL_PASSWORD="[MAIL_PASSWORD]",
    MAIL_FROM="[FROM]",
    MAIL_PORT="[PORT]",
    MAIL_SERVER="[SMTP_SERVER]",
    MAIL_FROM_NAME="[NAME]",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
)

class Application(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    first_name: str
    last_name: str
    email: str
    resume: str
    state: str

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]

app = FastAPI()

@app.get("/")
def read_root():
    return {"This company's job application software"}


@app.on_event("startup")
def on_startup():
    create_db_and_tables()

async def send_email(background_tasks: BackgroundTasks, email: str):
    message = MessageSchema(
        subject="Thank you for applying",
        recipients=[email],
        body="Thank you for applying to this company, we will reply within 3-5 business days.",
        subtype=MessageType.plain,
    )
    fm = FastMail(conf)
    background_tasks.add_task(fm.send_message, message)

@app.post("/application/")
async def create_application(background_tasks: BackgroundTasks, application: Application, session: SessionDep) -> Application:
    application.state = PENDING
    session.add(application)
    session.commit()
    await send_email(background_tasks, application.email)
    await send_email(background_tasks, ATTORNEY_EMAIL)
    session.refresh(application)
    return application


@app.get("/applications/")
def get_applications(session: SessionDep,
                     offset: int = 0,
                     limit: Annotated[int, Query(le=100)] = 100,) -> list[Application]:
    applications = session.exec(select(Application).offset(offset).limit(limit)).all()
    return applications


@app.get("/process_application/{id}/")
def process_application(session: SessionDep, id: int) -> Application:
    application = session.get(Application, id)
    application.state = REACHED_OUT
    session.commit()
    session.refresh(application)
    return application
