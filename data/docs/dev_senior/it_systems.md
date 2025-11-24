# IT Sistemleri ve Altyapı

Bu doküman, IT departmanı çalışanlarının kullandığı sistemler ve altyapı hakkında bilgi içerir.

## Veritabanı Sistemleri

### Production Veritabanları

- **PostgreSQL 14+**: Ana ilişkisel veritabanı sistemi
- **MongoDB 6.0+**: NoSQL veritabanı (document store için)
- **Redis 7.0+**: Cache ve session storage
- **Elasticsearch**: Log ve search indexing

### Database Yönetim Araçları

- **pgAdmin**: PostgreSQL yönetimi
- **MongoDB Compass**: MongoDB yönetimi
- **Redis Insight**: Redis monitoring
- **DBeaver**: Universal database client

### Database Erişim

- Production veritabanlarına sadece IT departmanı erişebilir
- Development ve staging ortamları tüm developer'lara açıktır
- Production erişimi için özel izin gereklidir

## Development Araçları

### Version Control

- **Git**: Version control sistemi
- **GitHub**: Code repository ve collaboration
- **GitLab**: Internal projeler için

### CI/CD Pipeline

- **GitHub Actions**: Continuous Integration/Deployment
- **Jenkins**: Legacy projeler için
- **Docker**: Containerization
- **Kubernetes**: Container orchestration

### Code Quality

- **SonarQube**: Code quality ve security scanning
- **Black**: Python code formatter
- **ESLint**: JavaScript/TypeScript linting
- **Prettier**: Code formatting

## Monitoring ve Observability

### Application Monitoring

- **Datadog**: Application performance monitoring
- **New Relic**: Alternative monitoring solution
- **Prometheus**: Metrics collection
- **Grafana**: Metrics visualization

### Logging

- **ELK Stack** (Elasticsearch, Logstash, Kibana): Centralized logging
- **CloudWatch**: AWS log management
- **Splunk**: Enterprise log analysis

### Alerting

- **PagerDuty**: Incident management
- **Slack Alerts**: Real-time notifications
- **Email Alerts**: Critical system alerts

## Cloud Infrastructure

### Cloud Providers

- **AWS**: Primary cloud provider
  - EC2, S3, RDS, Lambda, ECS, EKS
- **Azure**: Secondary cloud provider (some services)
- **GCP**: Specialized services

### Infrastructure as Code

- **Terraform**: Infrastructure provisioning
- **Ansible**: Configuration management
- **CloudFormation**: AWS-specific IaC

## Security Tools

### Authentication & Authorization

- **Auth0**: Identity provider
- **Okta**: Enterprise SSO
- **AWS IAM**: Cloud access management

### Security Scanning

- **Snyk**: Dependency vulnerability scanning
- **OWASP ZAP**: Security testing
- **Nessus**: Vulnerability assessment

## Development Environments

### Local Development

- **Docker Desktop**: Local containerization
- **Minikube**: Local Kubernetes
- **Vagrant**: Virtual machine management

### Staging Environment

- Staging ortamı production'a benzer yapılandırılmıştır
- Tüm developer'lar staging'e erişebilir
- Staging'de test edilen kodlar production'a deploy edilir

### Production Environment

- Production erişimi sadece senior developer'lara ve DevOps ekibine açıktır
- Tüm production değişiklikleri onay sürecinden geçer
- Blue-green deployment stratejisi kullanılır

## IT Departmanına Özel Sistemler

Bu sistemlere sadece IT departmanı çalışanları erişebilir:

- **Server Management Portal**: Sunucu yönetim arayüzü
- **Database Admin Panel**: Veritabanı yönetim paneli
- **CI/CD Dashboard**: Pipeline monitoring
- **Infrastructure Monitoring**: Altyapı izleme sistemleri

**Önemli**: Bu sistemler sadece IT ekibi için tasarlanmıştır. Pricing departmanı veya diğer departmanlar bu sistemlere erişemez.

## Sık Sorulan Sorular

**S: Hangi veritabanı uygulamasını kullanıyoruz?**
C: Production'da PostgreSQL (ilişkisel veriler), MongoDB (document store), Redis (cache) ve Elasticsearch (search) kullanıyoruz. Bu sistemlere sadece IT departmanı erişebilir.

**S: Development ortamına nasıl erişirim?**
C: Development ortamına tüm IT developer'ları erişebilir. Erişim bilgileri IT wiki'de bulunmaktadır.

**S: Production'a kod nasıl deploy edilir?**
C: Tüm production deployment'ları CI/CD pipeline üzerinden yapılır. Senior developer onayı gereklidir.




