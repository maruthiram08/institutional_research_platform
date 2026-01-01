# Deployment Guide - Institutional Research Platform

## 🚀 Deployment Overview

### Current Status
- **Frontend**: ✅ Built and ready for deployment
- **Backend**: ✅ Built and ready for deployment  
- **Build Status**: ✅ Both components compile successfully
- **Testing**: ✅ System tested and functional

## 📋 Pre-Deployment Checklist

### Environment Setup
```bash
# Required software
Node.js >= 18.0.0
Python >= 3.11
Git
Docker (optional)

# Required environment variables
OPENAI_API_KEY=your-openai-api-key
DATABASE_URL=your-database-url
SECRET_KEY=your-secret-key
NEXT_PUBLIC_API_URL=your-backend-url
```

### Code Quality Check
```bash
# Frontend checks
cd frontend
npm run build
npm run type-check
npm run lint

# Backend checks  
cd backend
python -m pytest tests/
python -m flake8 .
```

## 🌐 Development Deployment

### Local Development Setup
```bash
# 1. Clone repository
git clone <repository-url>
cd institutional-research-platform

# 2. Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
export OPENAI_API_KEY="your-api-key"
export DATABASE_URL="sqlite:///./research.db"
python main.py

# 3. Frontend setup (new terminal)
cd frontend
npm install
npm run dev

# 4. Access applications
# Frontend: http://localhost:3004
# Backend: http://localhost:8001
# API Docs: http://localhost:8001/docs
```

## 🐳 Docker Deployment

### Docker Compose Setup
```yaml
# docker-compose.yml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8001:8001"
    environment:
      - DATABASE_URL=postgresql://user:pass@postgres:5432/research
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - SECRET_KEY=${SECRET_KEY}
      - DEBUG=false
    depends_on:
      - postgres
    volumes:
      - ./uploads:/app/uploads
      - ./logs:/app/logs

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8001
    depends_on:
      - backend

  postgres:
    image: postgres:15
    environment:
      - POSTGRES_DB=research
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - frontend
      - backend

volumes:
  postgres_data:
```

### Docker Images

#### Backend Dockerfile
```dockerfile
# backend/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8001/health || exit 1

EXPOSE 8001

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
```

#### Frontend Dockerfile
```dockerfile
# frontend/Dockerfile
FROM node:18-alpine AS builder

WORKDIR /app

# Copy package files
COPY package*.json ./
RUN npm ci --only=production

# Copy source code
COPY . .

# Build application
RUN npm run build

# Production stage
FROM node:18-alpine AS runner

WORKDIR /app

# Copy built application
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/package*.json ./
COPY --from=builder /app/public ./public
COPY --from=builder /app/node_modules ./node_modules

# Create non-root user
RUN addgroup -g 1001 -S nodejs
RUN adduser -S nextjs -u 1001

# Set permissions
RUN chown -R nextjs:nodejs /app
USER nextjs

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:3000/health || exit 1

EXPOSE 3000

ENV NODE_ENV=production
CMD ["npm", "start"]
```

### Build and Deploy
```bash
# Build all services
docker-compose build

# Start services
docker-compose up -d

# Check logs
docker-compose logs -f

# Scale services
docker-compose up -d --scale backend=3

# Stop services
docker-compose down
```

## ☁️ Cloud Deployment Options

### Vercel (Frontend)
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy frontend
cd frontend
vercel --prod

# Environment variables in Vercel dashboard:
# NEXT_PUBLIC_API_URL=https://your-backend-url.com
```

### Railway (Full Stack)
```yaml
# railway.yml
services:
  backend:
    build: ./backend
    env:
      DATABASE_URL: ${DATABASE_URL}
      OPENAI_API_KEY: ${OPENAI_API_KEY}
      SECRET_KEY: ${SECRET_KEY}
    healthcheck_path: /health
    
  frontend:
    build: ./frontend
    env:
      NEXT_PUBLIC_API_URL: https://${RAILWAY_STATIC_URL}-backend.up.railway.app
```

### AWS Deployment

#### ECS with Fargate
```json
{
  "family": "institutional-research-platform",
  "taskRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole",
  "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "123456789012.dkr.ecr.us-west-2.amazonaws.com/irp-backend:latest",
      "memory": 1024,
      "cpu": 512,
      "essential": true,
      "portMappings": [
        {
          "containerPort": 8001,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "DATABASE_URL",
          "value": "postgresql://user:pass@rds-instance.amazonaws.com:5432/research"
        }
      ],
      "healthCheck": {
        "command": ["CMD-SHELL", "curl -f http://localhost:8001/health || exit 1"],
        "interval": 30,
        "timeout": 5,
        "retries": 3
      }
    },
    {
      "name": "frontend",
      "image": "123456789012.dkr.ecr.us-west-2.amazonaws.com/irp-frontend:latest",
      "memory": 512,
      "cpu": 256,
      "essential": true,
      "portMappings": [
        {
          "containerPort": 3000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "NEXT_PUBLIC_API_URL",
          "value": "http://backend:8001"
        }
      ]
    }
  ]
}
```

#### AWS CDK Deployment
```typescript
// infrastructure/cdk-stack.ts
import * as cdk from 'aws-cdk-lib';
import * as ecs from 'aws-cdk-lib/aws-ecs';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as rds from 'aws-cdk-lib/aws-rds';
import * as elbv2 from 'aws-cdk-lib/aws-elasticloadbalancingv2';

export class InstitutionalResearchPlatformStack extends cdk.Stack {
  constructor(scope: cdk.App, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // VPC
    const vpc = new ec2.Vpc(this, 'IRPVpc', {
      maxAzs: 2,
      natGateways: 1,
    });

    // RDS Database
    const database = new rds.DatabaseInstance(this, 'IRPDatabase', {
      engine: rds.DatabaseInstanceEngine.postgres({
        version: rds.PostgresEngineVersion.VER_15,
      }),
      instanceType: ec2.InstanceType.of(ec2.InstanceClass.T3, ec2.InstanceSize.MICRO),
      vpc,
      credentials: rds.Credentials.fromGeneratedSecret('researchuser'),
      databaseName: 'research',
      publiclyAccessible: false,
    });

    // ECS Cluster
    const cluster = new ecs.Cluster(this, 'IRPCluster', {
      vpc,
      containerInsights: true,
    });

    // Task Definitions
    const backendTaskDefinition = new ecs.FargateTaskDefinition(this, 'BackendTaskDef', {
      memoryLimitMiB: 1024,
      cpu: 512,
    });

    backendTaskDefinition.addContainer('backend', {
      image: ecs.ContainerImage.fromRegistry('your-account.dkr.ecr.us-west-2.amazonaws.com/irp-backend:latest'),
      memoryLimitMiB: 1024,
      cpu: 512,
      environment: {
        DATABASE_URL: `postgresql://researchuser:${database.secret?.secretValue}@${database.dbInstanceEndpointAddress}:5432/research`,
        OPENAI_API_KEY: process.env.OPENAI_API_KEY!,
      },
      logging: ecs.LogDrivers.awsLogs({
        streamPrefix: 'backend',
      }),
    });

    // Services
    const backendService = new ecs.FargateService(this, 'BackendService', {
      cluster,
      taskDefinition: backendTaskDefinition,
      desiredCount: 2,
      assignPublicIp: false,
    });

    // Load Balancer
    const loadBalancer = new elbv2.ApplicationLoadBalancer(this, 'IRPLoadBalancer', {
      vpc,
      internetFacing: true,
    });

    const listener = loadBalancer.addListener('Listener', {
      port: 80,
    });

    listener.addTargets('BackendTarget', {
      port: 8001,
      targets: [backendService],
      healthCheck: {
        path: '/health',
        interval: cdk.Duration.seconds(30),
      },
    });
  }
}
```

## 🔧 Production Configuration

### Environment Variables
```bash
# Production environment variables
# Frontend (.env.production)
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
NEXT_PUBLIC_APP_NAME="Institutional Research Platform"
NEXT_PUBLIC_ENVIRONMENT=production

# Backend (.env)
DATABASE_URL=postgresql://user:pass@prod-db:5432/research
OPENAI_API_KEY=your-production-api-key
SECRET_KEY=your-production-secret-key
DEBUG=false
LOG_LEVEL=INFO
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
RATE_LIMIT_PER_MINUTE=60
```

### Security Configuration
```nginx
# nginx.conf
server {
    listen 443 ssl http2;
    server_name yourdomain.com;
    
    # SSL Configuration
    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES128-GCM-SHA256:ECDHE-RSA-AES256-GCM-SHA384;
    
    # Security Headers
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header X-XSS-Protection "1; mode=block";
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains";
    
    # Frontend
    location / {
        proxy_pass http://frontend:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    # Backend API
    location /api/ {
        proxy_pass http://backend:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Rate limiting
        limit_req zone=api burst=10 nodelay;
    }
    
    # Health checks
    location /health {
        access_log off;
        proxy_pass http://backend:8001/health;
    }
}
```

## 📊 Monitoring & Observability

### Application Monitoring
```yaml
# docker-compose.monitoring.yml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      
  grafana:
    image: grafana/grafana
    ports:
      - "3001:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana_data:/var/lib/grafana
      
  jaeger:
    image: jaegertracing/all-in-one
    ports:
      - "16686:16686"
      - "14268:14268"
```

### Logging Configuration
```yaml
# logging-config.yml
logging:
  level: INFO
  formatters:
    json:
      format: '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s", "module": "%(name)s"}'
  handlers:
    console:
      class: logging.StreamHandler
      level: INFO
      formatter: json
    file:
      class: logging.handlers.RotatingFileHandler
      level: INFO
      formatter: json
      filename: /app/logs/app.log
      maxBytes: 10485760
      backupCount: 5
```

## 🚨 Deployment Troubleshooting

### Common Issues

#### Port Conflicts
```bash
# Check port usage
sudo lsof -i :3000
sudo lsof -i :8001

# Kill conflicting processes
sudo pkill -f node
sudo pkill -f python
```

#### Database Connection Issues
```bash
# Test database connectivity
docker exec -it backend-container python -c "from database.manager import check_connection; check_connection()"

# Check database logs
docker logs postgres-container
```

#### Memory Issues
```bash
# Monitor memory usage
docker stats

# Check container logs
docker logs backend-container | tail -50
```

#### SSL Certificate Issues
```bash
# Generate self-signed certificate (development only)
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes

# For production, use Let's Encrypt
certbot certonly --webroot -w /var/www/html -d yourdomain.com
```

## 🔄 CI/CD Pipeline

### GitHub Actions
```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
          
      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          
      - name: Install dependencies
        run: |
          cd backend && pip install -r requirements.txt
          cd ../frontend && npm ci
          
      - name: Run tests
        run: |
          cd backend && python -m pytest
          cd ../frontend && npm test
          
      - name: Build applications
        run: |
          cd backend && python -m pytest
          cd ../frontend && npm run build

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
      - name: Deploy to production
        run: |
          # Add your deployment commands here
          echo "Deploying to production..."
```

## 📋 Post-Deployment Checklist

### Immediate Checks (First 30 minutes)
- [ ] All services are running
- [ ] Health check endpoints respond
- [ ] SSL certificates are valid
- [ ] Domain names resolve correctly
- [ ] Database connections work
- [ ] File upload functionality works
- [ ] API endpoints are accessible

### Performance Monitoring (First 24 hours)
- [ ] Response times are acceptable
- [ ] Memory usage is stable
- [ ] CPU usage is reasonable
- [ ] Error rates are low
- [ ] Log files are being generated

### Security Verification (First week)
- [ ] SSL certificates are properly configured
- [ ] Security headers are in place
- [ ] Rate limiting is working
- [ ] Input validation is functioning
- [ ] Authentication is required where needed

---

## 🎯 Deployment Success Criteria

### ✅ Technical Success
- [ ] All services are running without errors
- [ ] SSL certificates are valid and properly configured
- [ ] Database is accessible and functioning
- [ ] API endpoints respond correctly
- [ ] Frontend loads and displays properly

### ✅ Performance Success
- [ ] Page load times < 3 seconds
- [ ] API response times < 500ms
- [ ] Database queries < 100ms
- [ ] Memory usage is stable
- [ ] CPU usage is reasonable

### ✅ Security Success
- [ ] HTTPS is enforced
- [ ] Security headers are configured
- [ ] Rate limiting is active
- [ ] Input validation is working
- [ ] Authentication is properly configured

### ✅ User Experience Success
- [ ] All pages load correctly
- [ ] Document upload works end-to-end
- [ ] Analysis results display properly
- [ ] Professional styling is maintained
- [ ] Mobile responsiveness works

---

## 🚀 Final Status

**✅ DEPLOYMENT READY**

**Current Live Environment**:
- **Frontend**: http://localhost:3004 (Development)
- **Backend**: http://localhost:8001 (Development)  
- **API Documentation**: http://localhost:8001/docs

**Next Steps**:
1. Choose your deployment method (Docker, Cloud, etc.)
2. Set up production environment variables
3. Configure domain and SSL certificates
4. Deploy and monitor
5. Scale as needed

**Support**: Check logs, monitor health endpoints, and refer to troubleshooting sections as needed.

**Happy Deploying!** 🚀