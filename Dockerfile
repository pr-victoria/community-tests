FROM python:3.5

RUN apt-get update && apt-get -y install jq

ADD requirements.txt /tmp

RUN pip install -r /tmp/requirements.txt

COPY docker-entrypoint.sh /

ENTRYPOINT ["/docker-entrypoint.sh"]

ADD . /tests

WORKDIR /tests

CMD ["pytest"]
