# Design
This application will accept POST requests to create an application with the first 
and last name, email and a resume.

Given this, I created a data model that reflects this with the addition of
status as well as an index id to reference the application. The id will
serve as the primary key and will also auto increment. This uses a standard
relational database to easily reference the records but also create a 
possible relationship to other rows in the database in the future.

    id: int | None = Field(default=None, primary_key=True)
    first_name: str
    last_name: str
    email: str
    resume: str
    state: str

There are three main functions:
1. Create an application. This is a POST request given a new record is being created. 
As part of this process we also send an email alerting both the applicant and the attorney that someone has applied.
2. List applications - This allows us to view who has applied.
3. Process applications - This allows us to update the status of an application from PENDING to REACHED_OUT.



### Further To-Dos (Given more time)
- Add authentication for viewing and updating existing applications.
- Add email and other validation to form inputs. Add protection against spam attempts.
- Add UI.
- Build out html based email template with more information.
- Add configuration file for email creds, attorney email and more. This will remove specific credentials from the code for security.
- Put model and database logic into separate files.