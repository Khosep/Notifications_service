FROM python:3.11.0

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
ENV PIP_NO_CACHE_DIR on
ENV PIP_DISABLE_PIP_VERSION_CHECK on

WORKDIR /api_notif

COPY requirements.txt requirements.txt
RUN pip install --upgrade pip  \
    && pip install -r requirements.txt

COPY . .

RUN chmod +x /api_notif/init.sh
CMD ["/api_notif/init.sh"]
