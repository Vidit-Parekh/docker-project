# Docker Project — Step-by-Step Guide

## Project Structure
```
docker-project/
├── Dockerfile
├── docker-compose.yml        # Docker Swarm (extra credit)
├── k8s-deployment.yaml       # Kubernetes (extra credit)
├── scripts/
│   └── process.py
└── data/
    ├── IF.txt                ← download from Canvas & place here
    └── AlwaysRememberUsThisWay.txt  ← download from Canvas & place here
```

---

## Step 1 — Place the Text Files
Download `IF.txt` and `AlwaysRememberUsThisWay.txt` from Canvas and put them
in the `data/` folder next to the Dockerfile.

---

## Step 2 — Build the Image
```bash
# From inside the docker-project/ folder:
docker build -t word-counter:latest .
```
Check the image size (should be well under 200 MB):
```bash
docker images word-counter
```

---

## Step 3 — Run the Container
```bash
docker run --rm \
  -v "$(pwd)/output:/home/data/output" \
  word-counter:latest
```
Results are printed to the console **and** written to `output/result.txt`.

---

## Step 4 — Take the Screenshot for Grading
Open **Docker Desktop** → Containers tab while the container is running (or
just ran). Take a screenshot showing the container name and status.

---

## Step 5 — Export the Image as a TAR File
Replace `YOURUSERNAME` with your email username (e.g., KANSKRI):
```bash
docker save word-counter:latest -o YOURUSERNAME.tar
```

Upload `YOURUSERNAME.tar` to Canvas.

---

## Extra Credit A — Docker Swarm (2 replicas)
```bash
# Initialise swarm (one-time)
docker swarm init

# Deploy the stack
docker stack deploy -c docker-compose.yml word-counter-stack

# Check replica status
docker service ps word-counter-stack_word-counter
```

---

## Extra Credit B — Kubernetes (Docker Desktop)
Enable Kubernetes in Docker Desktop → Settings → Kubernetes → Enable.

```bash
# Load the local image into k8s
# (Docker Desktop shares the local daemon, so the image is already available)

# Apply the manifest
kubectl apply -f k8s-deployment.yaml

# Check pods & save output
kubectl get pods > kube_output.txt
cat kube_output.txt
```
Submit `k8s-deployment.yaml` and `kube_output.txt`.
