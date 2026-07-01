Option A (Recommended): DB-less Kong
1. Build and start
docker compose down -v
docker compose up --build

Or run in the background:

docker compose up -d --build
2. Scale FastAPI
docker compose up -d --scale fastapi=3

Verify:

docker ps

You should see:

mongo
kong
fastapi-1
fastapi-2
fastapi-3

test kong:
curl http://localhost:8000/api


verify kong.yml loaded:
docker compose exec kong cat /etc/kong/kong.yml


curl http://localhost:8000/
curl http://localhost:8001/

docker inspect fastapi-multinode-fastapi-1


check ip of container:
docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-1
172.19.0.4
docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-2
172.19.0.5
docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-3
172.19.0.3

verify each replicas directly:
docker compose exec kong sh


curl -X POST http://localhost:8001/upstreams --data "name=fastapi-upstream"

powershell:
curl.exe -X POST http://localhost:8001/upstreams `
--data "name=fastapi-upstream"

Get FastAPI container IPs:
docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-1

docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-2

docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-3

Add Targets:
curl.exe -X POST http://localhost:8001/upstreams/fastapi-upstream/targets `
--data "target=172.20.0.4:8000"

curl.exe -X POST http://localhost:8001/upstreams/fastapi-upstream/targets `
--data "target=172.20.0.5:8000"

curl.exe -X POST http://localhost:8001/upstreams/fastapi-upstream/targets `
--data "target=172.20.0.6:8000"

Create Service
curl.exe -X POST http://localhost:8001/services `
--data "name=fastapi-service" `
--data "host=fastapi-upstream" `
--data "port=8000"

Create routes:
curl.exe -X POST http://localhost:8001/services/fastapi-service/routes `
--data "paths[]=/"


Enable Rate Limiting
curl.exe -X POST http://localhost:8001/services/fastapi-service/plugins `
--data "name=rate-limiting" `
--data "config.minute=100"

Enable CORS
curl.exe -X POST http://localhost:8001/services/fastapi-service/plugins `
--data "name=cors" `
--data "config.origins=*"


Step 1: Check Kong targets

Run:

curl.exe http://localhost:8001/upstreams/fastapi-upstream/targets

Paste the output.

Step 2: Check container IPs

Run:

docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-1

docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-2

docker inspect -f "{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}" fastapi-multinode-fastapi-3
Step 3: Verify all three containers are reachable

Run:

docker compose exec kong ping fastapi-multinode-fastapi-1
docker compose exec kong ping fastapi-multinode-fastapi-2
docker compose exec kong ping fastapi-multinode-fastapi-3

If ping isn't installed in the Kong container, that's okay—we can test connectivity another way.

Step 4: Check what Kong actually knows

Also run:

curl.exe http://localhost:8001/upstreams

and

curl.exe http://localhost:8001/services


if ip changes happend in docker:
curl.exe -X DELETE http://localhost:8001/upstreams/fastapi-upstream/targets/172.20.0.5:8000






now perfect working: load balaancer:

another steps:
docker compose up -d --build --scale fastapi=3


curl.exe -X POST http://localhost:8001/services `
--data "name=fastapi-service" `
--data "url=http://fastapi:8000"

curl.exe -X POST http://localhost:8001/services/fastapi-service/routes `
--data "paths[]=/"


curl.exe http://localhost:8000 [hit multiple times]

on powershell:
1..20 | % { (Invoke-RestMethod http://localhost:8000).instance }
