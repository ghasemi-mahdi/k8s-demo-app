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
docker build -t demo-site:1.0 .


# run
docker run -d --name demo-site -e API_BASE_URL="http://localhost:8000" -p 8080:80 demo-site:1.0
```