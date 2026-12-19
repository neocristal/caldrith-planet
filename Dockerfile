# Caldrith žemėlapio redaktorius: docker build -t caldrith . && docker run -d -p 31101:31101 --name caldrith caldrith
FROM python:3.12-slim
WORKDIR /srv/caldrith
COPY app app
COPY maps maps
COPY tools/serve.py tools/serve.py
EXPOSE 31101
USER nobody
CMD ["python3", "tools/serve.py", "--host", "0.0.0.0", "--port", "31101"]
