## README

* Purpose: Basic software to allow applicants to apply to a job using fastapi. 

### Installation requirements
-     pip install -r requirements.txt
- Add email credentials to the SMTP server 
- Update attorney's email

### Running the application
-     fastapi dev main.py

### Usage
- Create a new application

      curl --location 'http://localhost:8000/application/' \
      --header 'accept: application/json' \
      --header 'Content-Type: application/json' \
      --data-raw '{
        "first_name": "bob",
        "last_name": "james",
        "email": "bob@live.com",
        "resume": "req1, req2, req4"
      }'

- View existing applications

      curl --location 'http://localhost:8000/applications/'

- Process an application given the application id. This will update the state from PENDING TO REACHED_OUT

      curl --location 'http://localhost:8000/process_application/{id}/'
