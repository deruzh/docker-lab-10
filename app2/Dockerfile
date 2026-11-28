FROM python:3.12-alpine

COPY ./requirements.txt /requirements.txt

WORKDIR /

RUN pip install -r requirements.txt

COPY . /

RUN adduser -S www

USER www

ENTRYPOINT [ "python3" ]

# П. 4. Запускаем app2.py, потому что app1.py в этом образе нет.
CMD [ "app2.py" ]
