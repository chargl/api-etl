# api-etl

A lightweight ETL API developed as a technical test, focused on high-performance contact imports and efficient upsert operations.

## Tech Stack

* Python 3.12
* Flask
* PostgreSQL 18
* SQLAlchemy
* Alembic
* Docker & Docker Compose

## Running the Project

Start the full stack:

```bash
docker compose up
```

Services:

| Service    | Port |
| ---------- | ---- |
| API        | 8000 |
| PostgreSQL | 5432 |
| Adminer    | 8080 |

Database migrations are automatically executed on application startup through the container entrypoint.

## Configuration

Environment variables used by the application:

```env
DATABASE_SERVER=db
DATABASE_PORT=5432
DATABASE_DB=database
DATABASE_USER=user
DATABASE_PASSWORD=password
LOG_LEVEL=DEBUG
CHUNK_SIZE=1000
```

`CHUNK_SIZE` defines how many records are processed per batch during imports.

## API Endpoints

### GET /health

Healthcheck endpoint used by containers and monitoring systems.

### GET /contacts

Returns paginated contacts.

Query parameters:

```text
page (default: 1)
page_size (default: 20, max: 500)
```

Response:

```json
{
  "page": 1,
  "page_size": 20,
  "total": 1234,
  "results": []
}
```

### GET /contacts/search

Search contacts by one or more criteria.

Query parameters:

```text
first_name
last_name
email
```

At least one parameter must be provided.

Response:

```json
{
  "count": 1,
  "results": []
}
```

### GET /stats

Returns database statistics.

Response:

```json
{
  "total_contacts": 10000,
  "companies": 250
}
```

### POST /import

Imports contacts from a JSON array.

Example payload:

```json
[
  {
    "external_id": "CRM-2854533",
    "email": "henry.doe285453@sample.net",
    "first_name": "Henry",
    "last_name": "Doe",
    "company": "Globex",
    "created_at": "2026-05-15T03:25:15Z"
  }
]
```

#### Upsert Rules

* If `external_id` does not exist and `email` does not exist → insert
* If `external_id` exists and email is unchanged (or not used elsewhere) → update
* If `external_id` exists but email belongs to another contact → ignore

#### Batch Processing

Imports are processed in chunks (`CHUNK_SIZE` records per batch).

If a batch fails:

* The current batch is rolled back
* Processing continues with the next batch
* Previously committed batches remain unaffected

Response:

```json
{
  "status": "données importées",
  "operation_length": "1.23s",
  "upserted": 10000
}
```

## Performance testing

To evaluate import and upsert performance, a dataset generator script is available in the tests/ directory.

The script generates realistic contact datasets with configurable email reuse rates to simulate duplicate detection and upsert scenarios.

Generated files:

| File	          | Records	 | Purpose                                     |
|----------------|----------|---------------------------------------------|
| test_10k.json  | 10,000   | 	Small-scale testing                        |
| test_50k.json  | 50,000   | 	Medium-scale testing                       |
| test_500k.json | 500,000  | 	Large-scale performance and stress testing |
 
### Duplicate simulation

The generated datasets intentionally reuse a percentage of emails across files:

test_50k.json reuses approximately 2% of emails from test_10k.json
test_500k.json reuses approximately 0.5% of emails from test_50k.json

This allows validation of:

- Upsert behavior
- Duplicate email detection
- Conflict handling
- Import performance under realistic conditions


example import test:
```sh
curl -X POST http://localhost:8000/import -H "Content-Type: application/json" --data-binary @test_500k.json
```