FROM python:3.13.18-slim-bookworm@sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3 AS twin-build
WORKDIR /model
COPY twin/requirements-model.txt ./
RUN python3 -m pip install --no-cache-dir -r requirements-model.txt
COPY twin/model.py twin/dashboard.py twin/dashboard.html ./
COPY twin/data/ data/
RUN python3 dashboard.py /model/baghdad-twin.html

FROM python:3.13.18-slim-bookworm@sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PSYCOPG_IMPL=binary
COPY service/requirements.txt service/requirements.txt
RUN python3 -m pip install --no-cache-dir -r service/requirements.txt

COPY --from=twin-build /model/baghdad-twin.html service/baghdad-twin.html
COPY docs/Baghdad_Collection_Case.md docs/Baghdad_Collection_Case.md
COPY service/public_evidence.py service/public_evidence.py
COPY tools/baghdad-dossier.py tools/baghdad_contracts.py tools/civic_work.py tools/companions.py tools/
COPY data/baghdad/reference-run.json data/baghdad/reference-run.json
USER 10001:10001
ENTRYPOINT ["python3", "service/public_evidence.py"]
CMD ["serve", "--host", "0.0.0.0", "--port", "8080"]
