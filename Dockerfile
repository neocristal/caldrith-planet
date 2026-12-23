# Caldrith žemėlapio redaktorius: docker build -t caldrith .
#   docker run -d -p 31101:31101 -v caldrith-data:/data -e CALDRITH_TOKEN=jusu-raktas --name caldrith caldrith
# Bendras žemėlapis saugomas tome /data; be CALDRITH_TOKEN jį galima tik skaityti.
FROM python:3.12-slim
WORKDIR /srv/caldrith
COPY app app
COPY maps maps
COPY tools/serve.py tools/serve.py
ENV CALDRITH_DATA=/data
RUN mkdir -p /data && chown nobody /data
VOLUME /data
EXPOSE 31101
USER nobody
CMD ["python3", "tools/serve.py", "--host", "0.0.0.0", "--port", "31101"]
