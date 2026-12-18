### Build Docker image
```bash
docker build -t demo-api:<version> .

docker images demo-api
```


### Run the container & Check
```bash
docker run --rm --name demo-api  -e SITE_URL="http://localhost:8080" -e REDIS_URL="redis://localhost:6379/0" -p 8000:8000  demo-api:<version>
```

```bash
docker logs demo-api

curl http://localhost:8000/health
curl http://localhost:8000/info
```

### Tag and Push
```bash
docker image tag demo-api:<version> mahdi875/simple-fastapi-api:<version>
docker image push mahdi875/simple-fastapi-api:<version>
```