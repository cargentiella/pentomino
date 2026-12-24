FROM python:3.13

RUN mkdir /code
WORKDIR /code
ADD . /code

RUN pip install -r requirements.txt

ENTRYPOINT ["python", "manage.py", "runserver"]
