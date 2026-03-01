
FROM python:3.11-slim
RUN mkdir /Diachenko
WORKDIR /Diachenko
ADD . .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python","main.py"]

