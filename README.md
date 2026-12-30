# Linux Backup & Recovery Automation

A Linux-based backup and recovery automation project that creates compressed backups, verifies backup archives, manages backup retention, restores data, and provides backup health reports through a Python Flask API.

## Project Overview

Managing backups manually can be time-consuming and unreliable. This project automates routine backup operations and provides basic monitoring and recovery capabilities.

The system uses Bash scripts for backup and restoration, Python for backup reporting, Flask for API access, Docker for containerization, and GitHub Actions for continuous integration.

## Features

- **Automated backups:** Creates timestamped compressed `.tar.gz` archives.
- **Backup verification:** Checks archive readability after creation.
- **Retention management:** Keeps the latest five backups and removes older archives.
- **Data restoration:** Extracts a selected backup archive.
- **Backup health reporting:** Generates text and JSON reports with backup statistics.
- **REST API:** Exposes backup health information through Flask endpoints.
- **Docker support:** Runs the Flask API inside a Docker container.
- **CI automation:** Uses GitHub Actions to validate Bash scripts and build the Docker image.

## Technology Stack

| Technology | Purpose |
|---|---|
| Linux / Ubuntu | Development environment |
| Bash | Backup and recovery automation |
| Python | Backup reporting |
| Flask | REST API |
| Docker | Application containerization |
| Docker Compose | Container management |
| Git & GitHub | Version control |
| GitHub Actions | Continuous integration |
| ShellCheck | Bash script validation |

## Project Structure

```text
linux-backup-recovery/
│
├── .github/
│   └── workflows/
│       └── bash-ci.yml
│
├── backups/
├── logs/
├── reports/
├── restore/
├── sample_data/
│
├── backup.sh
├── restore.sh
├── config.conf
├── report.py
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .dockerignore
└── .gitignore
```

*Generated backup archives, logs, reports and restored files are created locally and are excluded from version control where configured.*

## How It Works

1. The backup script reads configuration values from `config.conf`.
2. It creates a timestamped compressed archive of the source directory.
3. The archive is checked using `tar tzf` to verify that it can be read.
4. The retention mechanism keeps the latest five backup archives.
5. The restore script extracts a selected backup archive.
6. The Python reporting script analyzes backup logs and generates text and JSON reports.
7. The Flask API exposes the health check and backup report.
8. Docker packages the API and its dependencies into a container.
9. GitHub Actions validates Bash scripts and builds the Docker image on pushes and pull requests.

## Configuration

Update `config.conf` to configure the backup directories and retention limit.

```bash
SOURCE_DIR="sample_data"
BACKUP_DIR="backups"
LOG_FILE="logs/backup.log"
RESTORE_DIR="restore"
RETENTION_COUNT=5
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/lisichka-a/linux-backup-recovery.git

cd linux-backup-recovery
```

### 2. Make the scripts executable

```bash
chmod +x backup.sh restore.sh
```

### 3. Run the backup

```bash
./backup.sh
```

### 4. Restore a backup

Replace the example filename with an existing archive.

```bash
./restore.sh backups/backup_YYYY-MM-DD_HH-MM-SS.tar.gz
```

### 5. Generate the backup health report

```bash
python3 report.py
```

The reporting script generates text and JSON reports using the backup log data.

## Flask API

The project provides two API endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Checks whether the API service is running |
| `/report` | GET | Returns the backup health report in JSON format |

To run the API locally:

```bash
python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

python3 app.py
```

Open these endpoints in a browser or test them using curl:

```bash
curl http://localhost:5000/health

curl http://localhost:5000/report
```

Generate the report before requesting `/report`. The report endpoint returns a 404 response if the JSON report is not available.

## Docker Deployment

Build and start the application using Docker Compose:

```bash
docker compose up -d --build
```

Check the running container:

```bash
docker compose ps
```

Test the API:

```bash
curl http://localhost:5000/health

curl http://localhost:5000/report
```

Stop the container:

```bash
docker compose down
```

The reports directory is mounted into the container as read-only.

## Continuous Integration

GitHub Actions is configured to run two jobs:

**1. Bash validation**
- Checks Bash script syntax using `bash -n`.
- Runs ShellCheck to identify potential scripting issues.

**2. Docker build validation**
- Builds the Docker image to verify that the Dockerfile and application dependencies are valid.

The workflow runs automatically on pushes and pull requests.

## AWS EC2 Deployment

The application was successfully deployed on an Ubuntu AWS EC2 instance.

- Connected to the EC2 instance securely using SSH.
- Installed Docker and Docker Compose.
- Cloned the project repository onto the EC2 instance.
- Generated backup files and backup health reports.
- Built and deployed the Flask API using Docker Compose.
- Verified the `/health` and `/report` endpoints.
- Tested remote API access through SSH port forwarding.
- Restricted inbound SSH access using an EC2 Security Group.

## Deployment Screenshots

### AWS EC2 Instance
![AWS EC2 Instance](screenshots/ec2-instance.jpeg)

### Docker and API Testing
![API Testing](screenshots/api-testing.jpeg)

### Remote API Access
![Remote API Access](screenshots/remote-api-access.jpeg)

### GitHub Actions Workflow
![GitHub Actions](screenshots/github-actions.jpeg)

### GitHub Actions Job Details
![GitHub Actions Job Details](screenshots/github-actions-details.jpeg)

## AI report summary
`explain.py` sends the backup report to the Gemini API and returns a plain-language summary with a suggested action.

Set `GEMINI_API_KEY` and `GEMINI_MODEL`, then run:
`python3 explain.py reports/backup_report.txt`
## Future Improvements

- Integrate AWS S3 for cloud backup storage.
- Automate cloud backup uploads using AWS CLI.
- Extend CI/CD to automate cloud deployment.
- Explore infrastructure automation using Terraform.

## Project Status

Implemented: Linux backup and recovery, backup reporting, Flask API, Docker, Docker Compose, GitHub Actions CI and AWS EC2 deployment.

## Author

**Anuja Pangam**

GitHub: https://github.com/lisichka-a
