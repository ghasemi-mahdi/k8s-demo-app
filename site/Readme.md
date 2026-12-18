### Install
```bash
npm install
```

### Run locally
```bash
npm run dev -- --host 0.0.0.0
```

### Production Docker image
```bash
# build
docker build -t demo-site:<version> .

# tag for registry
docker image tag demo-site:<version>  mahdi875/simple-vue-site:<version>
docker image push mahdi875/simple-vue-site:<version>

# run
docker run -rm --name demo-site -e API_BASE_URL="http://localhost:8000" -p 8080:80 demo-site:<version>
```