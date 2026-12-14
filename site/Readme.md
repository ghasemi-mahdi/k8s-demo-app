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
docker build \
  --build-arg VITE_API_BASE_URL=http://localhost:8000 \
  -t demo-site:1.0 .


# run
docker run -d \
  --name demo-site \
  -p 8080:80 \
  demo-site:1.0
```