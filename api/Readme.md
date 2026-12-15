### Build Docker image
```bash
docker build -t demo-api:1.0 .

docker images demo-api
```


### Run the container & Check
```bash
docker run -d --name demo-api  -e SITE_URL="http://localhost:8080" -p 8000:8000  demo-api:1.0
```

```bash
docker logs demo-api

curl http://localhost:8000/health
curl http://localhost:8000/info
```