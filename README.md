# FastAPI 3-Tier Docker Example

This project runs a simple 3-tier API stack with Docker Compose.

## Architecture

```text
Client
  -> proxy_server  (nginx + FastAPI)
  -> was_server    (FastAPI, business logic, DB access)
  -> db_server     (MySQL only)
```

Service roles:

- `proxy_server`: public entry point, nginx routing, proxy health endpoint
- `was_server`: API router, request/response schemas, business service, validation, DB access
- `db_server`: MySQL database server and persistent data storage

Only `proxy_server` is exposed to the host machine.

## Run

```bash
docker compose up -d --build --remove-orphans
```

Check containers:

```bash
docker compose ps
```

Expected containers:

```text
proxy_server
was_server
db_server
```

## Ports

- Proxy: `http://localhost:8080`
- WAS: internal Docker network only
- DB: internal Docker network only

## Request Flow

Create item flow:

```text
POST http://localhost:8080/items
  -> proxy_server
  -> was_server
  -> db_server(MySQL)
```

## API

- `GET /`: proxy server info
- `GET /health`: proxy server health
- `GET /was/health`: WAS server health
- `POST /items`: create item
- `GET /items`: list items
- `GET /items/{item_id}`: get one item
- `PUT /items/{item_id}`: update item
- `DELETE /items/{item_id}`: delete item

## Examples

Create an item:

```bash
curl.exe -X POST http://localhost:8080/items ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"notebook\",\"description\":\"sample item\"}"
```

List items:

```bash
curl.exe http://localhost:8080/items
```

Check WAS health:

```bash
curl.exe http://localhost:8080/was/health
```

## Request Body

Create item JSON:

```json
{
  "name": "notebook",
  "description": "sample item"
}
```

Fields:

- `name`: required, string, max length 100
- `description`: optional, string, max length 255

## Database

`db_server` runs MySQL only. Data is stored in a Docker volume.

```yaml
volumes:
  - db_data:/var/lib/mysql
```

Data remains after container recreation as long as the `db_data` volume is not deleted.

Check stored data directly:

```bash
docker exec db_server mysql -uapp_user -p0269 dk_db -e "SELECT id, name, description FROM items;"
```

## Environment

Default DB settings:

```env
DB_HOST=db_server
DB_PORT=3306
DB_USER=app_user
DB_PASSWORD=0269
DB_NAME=dk_db
```

`was_server` uses these values to connect to MySQL in `db_server`.

## Stop

Stop and remove containers:

```bash
docker compose down
```

Stop and remove containers plus the database volume:

```bash
docker compose down -v
```
