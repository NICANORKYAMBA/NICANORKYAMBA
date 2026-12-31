<div align="center">

<img src="assets/banner.svg" alt="Nicanor Kyamba — Cloud Infrastructure & DevOps Engineer. AWS Golden Jacket: 12 of 12 AWS certifications, 3 Google Cloud certifications, 34 Credly badges." width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=18&pause=1400&color=39D98A&center=true&vCenter=true&width=700&lines=Cloud+Infrastructure+%26+DevOps+Engineer+%C2%B7+AWS+Golden+Jacket;95%2C000+requests+a+day+at+launch%2C+zero+application+5xx;12+microservices+on+Amazon+EKS%2C+shipped+with+GitOps;51-second+database+failover+in+a+live+DR+drill;Platform+security+in+public%3A+signed%2C+policed%2C+tested;Open+to+DevOps%2C+DevSecOps+%26+Cloud+Infrastructure+roles" alt="Cloud Infrastructure and DevOps Engineer and AWS Golden Jacket holder; 95,000 requests a day at launch with zero application 5xx errors; 12 microservices on Amazon EKS shipped with GitOps; 51-second database failover in a live DR drill; platform security built in public: signed, policed and tested; open to DevOps, DevSecOps and Cloud Infrastructure roles"/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTQgOWg0djExSDR6TTYgMy41YTIuMjUgMi4yNSAwIDEgMSAwIDQuNSAyLjI1IDIuMjUgMCAwIDEgMC00LjV6TTEwIDloMy44djEuNmguMDVjLjUzLTEgMS44My0yLjA1IDMuNzctMi4wNSA0LjAzIDAgNC43OCAyLjY1IDQuNzggNi4xVjIwaC00di00LjhjMC0xLjE1LS4wMi0yLjYyLTEuNi0yLjYyLTEuNiAwLTEuODUgMS4yNS0xLjg1IDIuNTRWMjBIMTB6Ii8+PC9zdmc+)](https://www.linkedin.com/in/nicanor-kyamba-36b362158/)
[![Credly](https://img.shields.io/badge/Credly_·_34_badges-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTEyIDJsMi40IDEuOCAzLS4xLjkgMi45IDIuNCAxLjgtMSAyLjggMSAyLjgtMi40IDEuOC0uOSAyLjktMy0uMUwxMiAyMC40bC0yLjQtMS44LTMgLjEtLjktMi45LTIuNC0xLjggMS0yLjgtMS0yLjggMi40LTEuOC45LTIuOSAzIC4xek0xMC42IDE0LjZsLTIuNS0yLjUtMS40IDEuNCAzLjkgMy45IDYuOC02LjgtMS40LTEuNHoiLz48L3N2Zz4=)](https://www.credly.com/users/nicanor-kyamba)
[![Email](https://img.shields.io/badge/Email-0b110d?style=for-the-badge&logo=gmail&logoColor=39d98a)](mailto:nicanorkyamba98@gmail.com)

</div>

<img src="assets/sections/01-about.svg" alt="01 About: who I am, what I bring" width="100%"/>

I'm a **Cloud Infrastructure & DevOps Engineer** at [Kitsilano Technologies](https://kitstek.com), an AWS Advanced Partner in Nairobi, and an **AWS Golden Jacket** holder (all 12 active AWS certifications). I lead production platforms, from Kubernetes and GitOps to Terraform, security and cost, for products and clients across East Africa, and I write a lot of the software that runs on them: multi-tenant AI products, a video-streaming service, recruitment tooling.

Outside client work I build **[platform security in public](https://github.com/NICANORKYAMBA/helm-platform-charts)**: signed supply chain, policy as code, secrets, runtime detection, disaster recovery and CIS compliance on Kubernetes, each one tested and documented.

What people get when they work with me: infrastructure that matches what's in git, security that pages on real threats, recovery targets that are written down and designed for, and documentation good enough to hand over.

<img src="assets/impact.svg" alt="95,000 requests a day at launch with zero application 5xx errors; 417 AWS resources in Terraform at zero drift; 12 microservices on EKS shipped with GitOps; 51-second database failover in a live DR drill." width="100%"/>

<img src="assets/sections/02-flagship.svg" alt="02 Flagship work: production platforms I led" width="100%"/>

### ☸️ DukQa · production platform on Amazon EKS

> **Role** Platform Lead · **Period** Dec 2025 – May 2026 · **Scale** 12 microservices, 16 GitOps apps, 380+ commits

DukQa is a B2C logistics product for East Africa. I led the production platform: **12 microservices on EKS, delivered entirely through GitOps**, and wrote most of the platform code.

<img src="assets/arch-dukqa.svg" alt="DukQa architecture: GitHub and CI push images to ECR; ArgoCD Image Updater writes new digests back to git; ArgoCD syncs 16 applications into EKS; 12 microservices behind an ALB ingress; RabbitMQ, Secrets Store CSI with IRSA, Prometheus; RDS PostgreSQL through RDS Proxy, ElastiCache and S3." width="100%"/>

- **GitOps end to end:** ArgoCD with ApplicationSets managing 16 applications; ArgoCD Image Updater writes new image digests back to git, so the cluster always matches the repo
- **Scales on demand:** Cluster Autoscaler across node groups in two availability zones; right-sized requests and pinned image digests in production
- **No credentials in pods:** Secrets Store CSI driver with IRSA per service, plus NetworkPolicies, RBAC, priority classes and limit ranges
- **Hard problems, solved and written up:** diagnosed TLS failures between services and RDS Proxy (ACM certificates, not the RDS CA bundle), tuned RabbitMQ to HA with the right memory and topology, and reported to stakeholders on platform health

`EKS` `ArgoCD` `Helm` `Terraform` `RDS Proxy` `RabbitMQ` `Prometheus` `IRSA`

### ☁️ Vendor platform on AWS · fully in Terraform

> **Role** Infrastructure owner · **Period** Apr 2026 – present · **Scale** live in Kenya at 95,000 requests a day; Uganda, Tanzania, Rwanda and DR written and ready to deploy

A containerised vendor platform for an East African beverage group, across staging and production accounts. I wrote the Terraform and run the platform.

<img src="assets/arch-aws-platform.svg" alt="AWS vendor platform: CloudFront with WAF, ALB and API Gateway, ECS Fargate on Graviton and Lambda, RDS MySQL through RDS Proxy, ElastiCache, SQS, EventBridge and SES; GuardDuty, Inspector, AWS Config and CloudTrail alarms; Datadog, CloudWatch and X-Ray. Terraform: one country stack, staging at 417 resources with zero drift, production at 202, encrypted state backup in a second region, 30-minute RTO and 15-minute RPO." width="100%"/>

- **Brought a live estate under code:** 417 staging resources at **zero drift**, including resources others built by hand, adopted without disturbing their live testing; 202 resources in production
- **Launched clean:** 82,000–95,000 requests a day with **zero application 5xx errors**, and p99 response time improving from 1.19 s to 0.29 s as traffic grew
- **One stack, many countries:** everything a country runs is written once (667 Terraform resource blocks); Kenya is live, and Uganda, Tanzania, Rwanda and a DR region are ready to deploy through thin per-environment roots
- **Recovery proven, not hoped for:** three DR drills on the live platform: **51-second database failover**, recovery from a simulated availability-zone outage in **86 seconds**, point-in-time restores in under 14 minutes; 13 production runbooks for on-call
- **Watched and paged:** **80 Datadog monitors and 73 CloudWatch alarms**, all in Terraform, a Route 53 uptime check from three continents and **Datadog On-Call paging** for 17 critical alerts; 502 errors taken from 0.16% of requests to zero
- **Operated, not just built:** RDS Proxy cutover, Redis scaling, automated credential rotation, cost anomaly detection and weekly reporting

`Terraform` `ECS Fargate` `Graviton` `RDS Proxy` `WAF` `Datadog` `GitHub Actions`

### 🤖 RibboAI · multi-tenant AI customer support

> **Role** Lead developer & cloud engineer · **Period** Nov 2025 – present · **Scale** multi-tenant SaaS on AWS

Businesses train an AI agent on their own documents and websites, embed it on their site or in WhatsApp, and hand conversations to a human when needed.

<img src="assets/arch-ribboai.svg" alt="RibboAI architecture: web widget, WhatsApp agents and human operators connect to a multi-tenant Next.js app with an agent builder, live handoff, onboarding, sessions and billing; an AI layer on Amazon Bedrock with a model allowlist, a PII guard, LangChain and retrieval on Pinecone; Firebase, AWS hosting, Cypress and Sentry." width="100%"/>

- **Built the agent builder end to end on Amazon Bedrock**, and chose the model on evidence rather than habit
- **Live agent handoff** and **LLM-driven conversational onboarding**, with persistent assistant sessions and an audit trail
- **Security and privacy by default:** a Bedrock model allowlist (unapproved models are refused), a PII anonymisation design for other providers, Swahili-aware privacy detection (*jina, simu, nambari*), and a fix for unverified cross-visitor chat resume
- **Billing that adds up:** subscriptions, credits and renewals credited to the right organisation; MRR / ARR in the admin overview
- **Moved hosting from Vercel to AWS** (EC2 behind CloudFront), then moved servers closer to the models and users: chat replies from 2.5–7.8 s to **1.7–4.6 s**, conversation reads from ~800 ms to **under 210 ms**

`Next.js` `TypeScript` `Amazon Bedrock` `LangChain` `Pinecone` `Firebase` `Cypress`

<img src="assets/sections/03-open-source.svg" alt="03 Open source: platform security, built in public" width="100%"/>

### 🛡️ helm-platform-charts · platform security, end to end

> **Repo** [NICANORKYAMBA/helm-platform-charts](https://github.com/NICANORKYAMBA/helm-platform-charts) · **Docs** [22 chapters](https://github.com/NICANORKYAMBA/helm-platform-charts/tree/main/docs) · **Releases** 5 signed, v0.1.3 to v0.4.2

A Kubernetes platform built the way a regulated company would run it, and written up so someone else can learn it and take it over. Helm library and service charts deployed by Argo CD, then ten security and operations layers on top. Each layer has its own chapter, runbooks, and tests that run against a live cluster.

<img src="assets/platform-security.svg" alt="helm-platform-charts: 22 chapters, 17 test suites, 5 signed releases. 13 Supply chain: Trivy, SBOM, cosign, SLSA provenance. 14 Policy as code: Kyverno admits only signed images. 15 Secrets: Vault to External Secrets, none in git. 16 In-cluster CI: Tekton, Harbor, Tekton Chains signing. 17 Observability: Prometheus, Grafana, SLOs and error budgets. 18 Runtime security: Falco detections and incident runbooks. 19 Backup and DR: Velero, etcd, tested restore drills. 20 Compliance: CIS benchmark, audit log, encryption at rest. 21 Application security: SAST, SCA, DAST and secret scanning as tested gates. 22 Logging and SIEM: Loki, Alloy and the audit log, with detections tested against synthetic attacks." width="100%"/>

- **Only signed images run:** CI scans each image, generates an SBOM, signs it with cosign and attaches SLSA provenance. Kyverno refuses anything else at admission
- **Secrets stay out of git:** Vault is the source, and External Secrets delivers them to the workloads that need them
- **CIS Kubernetes Benchmark FAILs from 15 to 2**, both recorded as exceptions with an owner, evidence and a review date. Secrets encrypted at rest in etcd, and the API audit log tuned to 83% less noise
- **Recovery that's proven, not assumed:** etcd and Harbor restores are checked by their own test suites after every drill
- **A SIEM whose detections are tested:** pod logs, the API audit log and Falco's alerts go to Loki, with credentials redacted on the way in. Nine detections (pod exec, cluster-wide Secret reads, cluster-admin grants, stolen service account tokens) must fire on synthetic attacks and stay quiet on look-alikes, in CI

`Helm` `Argo CD` `Kyverno` `Vault` `Tekton` `Harbor` `Falco` `Velero` `kube-bench` `Loki` `Grafana Alloy`

<img src="assets/sections/04-selected.svg" alt="04 Selected work: more from production" width="100%"/>

<img src="assets/selected-work.svg" alt="Selected work: NW Plus TV, African video streaming with 970+ commits; Ajirii, AI recruitment platform; org-scale security with GuardDuty detection across 4 accounts and 4-layer tag enforcement; SAP on AWS operations and FinOps; solution architecture and pre-sales; web and internal tools." width="100%"/>

<details>
<summary><b>Read the full write-ups</b></summary>
<br/>

<table>
<tr>
<td width="50%" valign="top">

### 🎬 NW Plus TV · African video streaming

**970+ commits across 3 repos · 2024–2026**

[nwplus.tv](https://www.nwplus.tv) streams African films, documentaries and podcasts. I built most of it end to end.

- Node.js / Express / Prisma API on **Google Cloud Run**, media in Cloud Storage behind signed URLs, Paystack payments
- Angular 15 + NgRx frontend: content, subscriptions, discounts, payment plans, profiles
- Admin analytics on **server-authoritative counts** (paying customers, not just active subscribers)
- GA4 funnel tracking, the Next.js business site and the full technical handover

`Node.js` `Prisma` `Angular` `NgRx` `Cloud Run`

</td>
<td width="50%" valign="top">

### 🧠 Ajirii · AI recruitment platform

**Serverless API (95 of 131 commits) + Next.js app**

Recruiters post jobs, upload CVs in bulk and get extracted, scored and optionally anonymised candidates.

- Python API on **AWS SAM**: Cognito with a Lambda authorizer, DynamoDB, SES, tests
- **CV text extraction** with Textract and DOCX parsing; **SHA-256 de-duplication**
- Anonymisation as an org setting; ML-scoring integration endpoints
- Next.js 15 app: processing pipeline with stage progress, analytics, audit logs, **MFA for admins**

`Python` `AWS SAM` `Cognito` `Textract` `Next.js`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🛡️ Security & governance at org scale

- **Threat detection across 4 client AWS accounts:** GuardDuty → EventBridge (severity ≥ 7) → Lambda enricher → SNS. Operator attribution means routine admin work doesn't page, but genuine threats do. Includes deploy and end-to-end verification tooling.
- **AWS Partner tag enforcement in four layers:** SCP hard-block, tag policy, AWS Config auto-remediation and an EventBridge + Lambda safety net, rolled out with CloudFormation StackSets across the organisation.

`GuardDuty` `EventBridge` `Lambda` `SCPs` `AWS Config` `StackSets`

</td>
<td width="50%" valign="top">

### 🗄️ SAP on AWS operations & FinOps

- **Fixed a SAP backup bucket that had never deleted anything:** with versioning on, every retention delete only wrote a delete marker, so 1.7 TB across 95 M objects was growing 632 GB a month. Traced it, proved it against CloudWatch object counts, purged the 58% that was dead data and made retention real
- **HANA backup pipeline:** archives verified before upload (every gzip CRC plus file count), Glacier Instant Retrieval, cross-region replication to Deep Archive, SNS alerts and a daily missing-backup check
- **HANA out-of-memory outage:** RCA, a 40 GB allocation limit agreed with the SAP partner, a weekly restart gated on all services GREEN, and memory alerting
- **SUSE Linux administration:** kernel and security patching through Systems Manager with coordinated HANA shutdown, rollback AMIs and verified recovery, and an online `xfs_growfs` that recovered 100 GB of unusable disk
- Graceful HANA stop/start scheduling with SSM Automation; **cost investigations** that cut a client's backup costs by 94%; RCAs, runbooks and weekly client reports

`SAP HANA` `SUSE` `S3 Lifecycle` `SSM Automation` `EventBridge` `Lambda` `Cost Explorer`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📐 Solution architecture & pre-sales

- **Digital forms and approvals platform** for a sugar manufacturer: ECS Fargate behind CloudFront, RDS PostgreSQL Multi-AZ, SSO with Entra ID, data-only DR to a second region, costed at $265–382/month
- **SQL Server migration guide:** EC2 with BYOL vs RDS with BYOM, costed with a clear recommendation
- **WhatsApp AI agent demo** for a 40-company conglomerate: four agent patterns on one platform, with demo sites carrying the live widget

`Solution design` `Cost modelling` `Entra ID SSO` `AWS Pricing`

</td>
<td width="50%" valign="top">

### 🧰 Web & internal tools

- **Kitstek website:** Next.js 16 App Router marketing site with SEO structure and audit, deployed on AWS Amplify (60 of 62 commits)
- **Kitsilano HRMS:** leave management for the whole company, with accrual by cron, role-based access, approvals and email notifications, on AWS Lightsail

`Next.js 16` `Tailwind` `PHP 8` `MariaDB` `Lightsail`

</td>
</tr>
</table>

</details>

<sub>Client work is described without client names or internal details. Happy to walk through any of it in conversation.</sub>

<img src="assets/sections/05-principles.svg" alt="05 Principles: how I work" width="100%"/>

<img src="assets/principles.svg" alt="Principles: 01 Git is the source of truth: if it runs in production, it is in Terraform or GitOps, and drift is found and closed. 02 Design for the recovery target: agree RTO and RPO first; backups, regions and runbooks follow. 03 Alerts must mean something: a page is a real threat or a real outage, never routine admin work. 04 Cost is a feature: Graviton, right-sizing, lifecycle rules, budgets and anomaly detection by default. 05 Leave it documented: runbooks, RCAs, DR positions and handovers that let someone else take over." width="100%"/>

<img src="assets/sections/06-certifications.svg" alt="06 Certifications: AWS Golden Jacket, Google Cloud, CNCF" width="100%"/>

<img src="assets/golden-jacket.png" alt="AWS Golden Jacket, awarded December 2026: all 12 active AWS certifications held at the same time. Professional: Solutions Architect, DevOps Engineer, Generative AI Developer. Specialty: Security, Advanced Networking. Associate: Solutions Architect, Developer, CloudOps Engineer, Data Engineer, Machine Learning Engineer. Foundational: Cloud Practitioner, AI Practitioner." width="100%"/>

<img src="assets/certifications.svg" alt="Other certifications: Google Cloud Professional Cloud Architect, Professional Cloud DevOps Engineer and Associate Cloud Engineer; CNCF Kubernetes and Cloud Native Associate (KCNA); Microsoft SC-900 and MS-900; Cisco Ethical Hacker." width="100%"/>

<div align="center"><sub>Verify every badge on <a href="https://www.credly.com/users/nicanor-kyamba">Credly</a>.</sub></div>

<img src="assets/sections/07-tools.svg" alt="07 Toolbox: what I use every day" width="100%"/>

<div align="center">

**Cloud & IaC**<br/>
<img src="https://img.shields.io/badge/AWS-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTYuNSAxOWE0LjUgNC41IDAgMCAxLS44LTguOTNBNiA2IDAgMCAxIDE3LjMgOC42IDQuNSA0LjUgMCAwIDEgMTcuNSAxOWgtMTF6Ii8+PC9zdmc+" alt="AWS"/>
<img src="https://img.shields.io/badge/Google_Cloud-0b110d?style=for-the-badge&logo=googlecloud&logoColor=39d98a" alt="Google Cloud"/>
<img src="https://img.shields.io/badge/Terraform-0b110d?style=for-the-badge&logo=terraform&logoColor=39d98a" alt="Terraform"/>
<img src="https://img.shields.io/badge/CloudFormation_·_SAM-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTYuNSAxOWE0LjUgNC41IDAgMCAxLS44LTguOTNBNiA2IDAgMCAxIDE3LjMgOC42IDQuNSA0LjUgMCAwIDEgMTcuNSAxOWgtMTF6Ii8+PC9zdmc+" alt="CloudFormation and SAM"/>
<img src="https://img.shields.io/badge/Bash-0b110d?style=for-the-badge&logo=gnubash&logoColor=39d98a" alt="Bash"/>

**Containers & delivery**<br/>
<img src="https://img.shields.io/badge/Kubernetes-0b110d?style=for-the-badge&logo=kubernetes&logoColor=39d98a" alt="Kubernetes"/>
<img src="https://img.shields.io/badge/ArgoCD-0b110d?style=for-the-badge&logo=argo&logoColor=39d98a" alt="ArgoCD"/>
<img src="https://img.shields.io/badge/Helm-0b110d?style=for-the-badge&logo=helm&logoColor=39d98a" alt="Helm"/>
<img src="https://img.shields.io/badge/Tekton-0b110d?style=for-the-badge&logo=tekton&logoColor=39d98a" alt="Tekton"/>
<img src="https://img.shields.io/badge/Harbor-0b110d?style=for-the-badge&logo=harbor&logoColor=39d98a" alt="Harbor"/>
<img src="https://img.shields.io/badge/Docker-0b110d?style=for-the-badge&logo=docker&logoColor=39d98a" alt="Docker"/>
<img src="https://img.shields.io/badge/GitHub_Actions-0b110d?style=for-the-badge&logo=githubactions&logoColor=39d98a" alt="GitHub Actions"/>
<img src="https://img.shields.io/badge/Linux-0b110d?style=for-the-badge&logo=linux&logoColor=39d98a" alt="Linux"/>

**Observability & security**<br/>
<img src="https://img.shields.io/badge/Datadog-0b110d?style=for-the-badge&logo=datadog&logoColor=39d98a" alt="Datadog"/>
<img src="https://img.shields.io/badge/CloudWatch-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTYuNSAxOWE0LjUgNC41IDAgMCAxLS44LTguOTNBNiA2IDAgMCAxIDE3LjMgOC42IDQuNSA0LjUgMCAwIDEgMTcuNSAxOWgtMTF6Ii8+PC9zdmc+" alt="CloudWatch"/>
<img src="https://img.shields.io/badge/Prometheus-0b110d?style=for-the-badge&logo=prometheus&logoColor=39d98a" alt="Prometheus"/>
<img src="https://img.shields.io/badge/Grafana-0b110d?style=for-the-badge&logo=grafana&logoColor=39d98a" alt="Grafana"/>
<img src="https://img.shields.io/badge/Vault-0b110d?style=for-the-badge&logo=vault&logoColor=39d98a" alt="Vault"/>
<img src="https://img.shields.io/badge/Kyverno-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTEyIDJsOCAzdjZjMCA1LTMuNCA5LjQtOCAxMS00LjYtMS42LTgtNi04LTExVjV6bS0xLjIgMTMuNGw1LjctNS43LTEuNC0xLjQtNC4zIDQuMy0yLjEtMi4xLTEuNCAxLjR6Ii8+PC9zdmc+" alt="Kyverno"/>
<img src="https://img.shields.io/badge/Sigstore_cosign-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTEyIDJsOCAzdjZjMCA1LTMuNCA5LjQtOCAxMS00LjYtMS42LTgtNi04LTExVjV6bS0xLjIgMTMuNGw1LjctNS43LTEuNC0xLjQtNC4zIDQuMy0yLjEtMi4xLTEuNCAxLjR6Ii8+PC9zdmc+" alt="Sigstore cosign"/>
<img src="https://img.shields.io/badge/Trivy-0b110d?style=for-the-badge&logo=trivy&logoColor=39d98a" alt="Trivy"/>
<img src="https://img.shields.io/badge/Falco-0b110d?style=for-the-badge&logo=falco&logoColor=39d98a" alt="Falco"/>
<img src="https://img.shields.io/badge/RabbitMQ-0b110d?style=for-the-badge&logo=rabbitmq&logoColor=39d98a" alt="RabbitMQ"/>
<img src="https://img.shields.io/badge/Kali_Linux-0b110d?style=for-the-badge&logo=kalilinux&logoColor=39d98a" alt="Kali Linux"/>

**Software & AI**<br/>
<img src="https://img.shields.io/badge/TypeScript-0b110d?style=for-the-badge&logo=typescript&logoColor=39d98a" alt="TypeScript"/>
<img src="https://img.shields.io/badge/Python-0b110d?style=for-the-badge&logo=python&logoColor=39d98a" alt="Python"/>
<img src="https://img.shields.io/badge/Next.js-0b110d?style=for-the-badge&logo=nextdotjs&logoColor=39d98a" alt="Next.js"/>
<img src="https://img.shields.io/badge/Angular-0b110d?style=for-the-badge&logo=angular&logoColor=39d98a" alt="Angular"/>
<img src="https://img.shields.io/badge/Node.js-0b110d?style=for-the-badge&logo=nodedotjs&logoColor=39d98a" alt="Node.js"/>
<img src="https://img.shields.io/badge/Amazon_Bedrock-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTYuNSAxOWE0LjUgNC41IDAgMCAxLS44LTguOTNBNiA2IDAgMCAxIDE3LjMgOC42IDQuNSA0LjUgMCAwIDEgMTcuNSAxOWgtMTF6Ii8+PC9zdmc+" alt="Amazon Bedrock"/>
<img src="https://img.shields.io/badge/LangChain-0b110d?style=for-the-badge&logo=langchain&logoColor=39d98a" alt="LangChain"/>
<img src="https://img.shields.io/badge/Firebase-0b110d?style=for-the-badge&logo=firebase&logoColor=39d98a" alt="Firebase"/>
<img src="https://img.shields.io/badge/PostgreSQL_·_MySQL-0b110d?style=for-the-badge&logo=postgresql&logoColor=39d98a" alt="PostgreSQL and MySQL"/>
<img src="https://img.shields.io/badge/Redis-0b110d?style=for-the-badge&logo=redis&logoColor=39d98a" alt="Redis"/>

</div>

<img src="assets/sections/08-career.svg" alt="08 Career: work, learning, milestones" width="100%"/>

<img src="assets/career.svg" alt="Career timeline. Work: Cloud Infrastructure and DevOps Engineer at Kitsilano Technologies (AWS Advanced Partner, Nairobi) since January 2025; Full-Stack Engineer at NW Plus TV, June 2024 to July 2026. Learning: Bachelor of Technology in Surveying Technology, Technical University of Kenya, completed November 2022; ALX Software Engineering programme 2022 to 2023; HNG12 internship (DevOps and backend) January to February 2025; BSc Computer Science at the University of the People since January 2026. Milestones: first AWS certification October 2023; AWS Solutions Architect Professional and Google Cloud Professional Cloud Architect December 2025; all 12 AWS certifications June 2026. Now: building platform security in public, open to DevOps, DevSecOps and Cloud roles, studying computer science." width="100%"/>

<img src="assets/sections/09-activity.svg" alt="09 GitHub activity: public contributions" width="100%"/>

<div align="center">

<img src="https://streak-stats.demolab.com?user=NICANORKYAMBA&hide_border=true&background=0b110d&ring=39d98a&fire=5dffa8&currStreakLabel=5dffa8&sideLabels=c9d6cc&currStreakNum=c9d6cc&sideNums=c9d6cc&dates=4a6b52&stroke=1f3324" alt="GitHub contribution streak for NICANORKYAMBA" height="165"/>

<sub>Most of my work lives in private client and company repositories, so public stats show only part of it.</sub>

</div>

<img src="assets/sections/10-contact.svg" alt="10 Contact: let's build something" width="100%"/>

<div align="center">

**🟢 Open to DevOps, DevSecOps, Cloud Infrastructure and Cloud Engineering roles: full-time, contract or freelance.**<br/>
Remote, hybrid or on-site · Nairobi, Kenya · EAT (GMT+3)

[![LinkedIn](https://img.shields.io/badge/Connect_on_LinkedIn-0b110d?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iIzM5ZDk4YSIgZD0iTTQgOWg0djExSDR6TTYgMy41YTIuMjUgMi4yNSAwIDEgMSAwIDQuNSAyLjI1IDIuMjUgMCAwIDEgMC00LjV6TTEwIDloMy44djEuNmguMDVjLjUzLTEgMS44My0yLjA1IDMuNzctMi4wNSA0LjAzIDAgNC43OCAyLjY1IDQuNzggNi4xVjIwaC00di00LjhjMC0xLjE1LS4wMi0yLjYyLTEuNi0yLjYyLTEuNiAwLTEuODUgMS4yNS0xLjg1IDIuNTRWMjBIMTB6Ii8+PC9zdmc+)](https://www.linkedin.com/in/nicanor-kyamba-36b362158/)
[![Email](https://img.shields.io/badge/nicanorkyamba98@gmail.com-0b110d?style=for-the-badge&logo=gmail&logoColor=39d98a)](mailto:nicanorkyamba98@gmail.com)

<img src="https://komarev.com/ghpvc/?username=NICANORKYAMBA&label=profile+views&color=133D17&style=flat-square" alt="Profile views"/>

</div>
