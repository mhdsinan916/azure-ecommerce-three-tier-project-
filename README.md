# CloudCart – Azure Three-Tier E-Commerce Application

**A hands-on Microsoft Azure cloud infrastructure and application deployment project.**

![Azure](https://img.shields.io/badge/Cloud-Microsoft%20Azure-0078D4)
![Ubuntu](https://img.shields.io/badge/OS-Ubuntu-E95420)
![Python](https://img.shields.io/badge/Backend-Python%20Flask-3776AB)
![MySQL](https://img.shields.io/badge/Database-MySQL-4479A1)
![Architecture](https://img.shields.io/badge/Architecture-Three--Tier-success) 

---

## 1. Project Overview

CloudCart is a three-tier e-commerce web application deployed on Microsoft Azure.

The project demonstrates the design, deployment and management of cloud infrastructure using Azure networking, virtual machines, application hosting, database configuration, network security and monitoring services.

The application is separated into three independent layers:

- **Presentation Tier:** Hosts the customer-facing e-commerce website.
- **Application Tier:** Processes business logic and REST API requests.
- **Database Tier:** Stores application information using MySQL.

The primary objective is to gain practical experience in Azure Cloud Administration and deploying a real-world application using Azure services.

## 2. Project Objectives

- Design and deploy a three-tier cloud architecture.
- Create and configure Azure networking infrastructure.
- Deploy frontend and backend Virtual Machines.
- Configure five dedicated subnets.
- Host a website using Nginx.
- Develop REST APIs using Python Flask.
- Configure a MySQL database.
- Implement network security using NSGs.
- Use Azure Bastion for secure VM administration.
- Configure Application Gateway for application traffic management.
- Explore Azure Key Vault and Azure Monitor.

## 3. Azure Infrastructure Summary

| Resource | Configuration |
|---|---|
| Cloud Platform | Microsoft Azure |
| Resource Group | rg-cloudcart-prod |
| Region | Central India |
| Virtual Network | 1 |
| Subnets | 5 |
| Frontend VM | vm-frontend-01 |
| Backend VM | vm-backend-01 |
| Database | 1 MySQL database |
| Database Name | ecommerce |
| Azure Bastion | 1 |
| NAT Gateway | 1 planned/configured resource |
| Application Gateway | 1 planned/configured resource |
| Key Vault | 1 planned/configured resource |
| Azure Monitor | Monitoring service |

## 4. Architecture Design

### Three-Tier Application Architecture

```text
                     INTERNET
                         |
                         v
              AZURE APPLICATION GATEWAY
                         |
                         v
                  FRONTEND TIER
                Frontend Virtual Machine
                   Nginx Web Server
               HTML / CSS / JavaScript
                         |
                         v
                  BACKEND TIER
                Backend Virtual Machine
                  Python Flask API
                      Gunicorn
                         |
                         v
                  DATABASE TIER
                   MySQL Database
                     ecommerce

**Screenshot:**

![Azure architecture diagram](screenshots/CloudCart Azure Three-Tier Architecture (1).png)


```

### Supporting Azure Infrastructure

- Resource Group
- Virtual Network
- Five Subnets
- Network Security Groups
- Azure Bastion
- NAT Gateway
- Application Gateway
- Azure Key Vault
- Azure Monitor

## 5. Azure Infrastructure Deployment

### 5.1 Resource Group Creation

**Resource Group:** `rg-cloudcart-prod`

| Configuration | Value |
|---|---|
| Subscription | Azure subscription 1 |
| Resource Group | rg-cloudcart-prod |
| Region | Central India |
| Purpose | Centralized resource management |

**Description:**

Created an Azure Resource Group to logically organize and manage all cloud resources used in the CloudCart project.

**Key learning:**
- Azure resource organization
- Resource lifecycle management
- Subscription and region selection
- Resource management

**Screenshot:**

![Resource Group](screenshots/rg.png)

---

### 5.2 Virtual Network Configuration

**Service:** Azure Virtual Network (VNet)

**Configuration:**
- One Virtual Network
- Five dedicated subnets
- Private IP communication
- Network segmentation

**Description:**

Created an Azure Virtual Network to provide private network connectivity between application components and supporting infrastructure.

**Key learning:**
- VNet creation
- Address space planning
- Private IP addressing
- Network segmentation

**Screenshot:**

![Virtual Network](screenshots/vnet.png)

---

### 5.3 Subnet Configuration

Created five subnets to logically separate the CloudCart infrastructure.

| Subnet | Purpose |
|---|---|
| Frontend subnet | Frontend VM |
| Backend subnet | Backend VM |
| Application Gateway subnet | Application Gateway |
| Azure Bastion subnet | Bastion service |
| Database subnet | Database tier |

**Description:**

Subnets provide logical network separation and help control communication between application components.

**Key learning:**
- Subnet address planning
- Network segmentation
- Dedicated Azure service subnet requirements
- Private networking

**Screenshot:**

![Subnet Configuration](screenshots/sbnet.png)

---

### 5.4 Network Security Groups (NSGs)

**Service:** Azure Network Security Groups

**Description:**

Configured Network Security Groups to control inbound and outbound traffic for Azure network resources.

**Purpose:**
- Restrict unnecessary access.
- Allow required application communication.
- Control administrative connectivity.
- Improve network security.

**Key learning:**
- Inbound security rules
- Outbound security rules
- Port-based access control
- NSG association with subnets and network interfaces

**Screenshot:**

![Network Security Groups](screenshots/nsg.png)

---
#### 1. NSG Association

- `nsg-frontend` → Frontend subnet
- `nsg-backend` → Backend subnet
- `nsg-database` → Database subnet

  ![NSG Association](screenshots/nsgass.png)
  ![NSG Association](screenshots/nsgassb.png)

#### 2. Inbound Security Rules

**Rule 1: Allow HTTP Traffic**
- Priority: 100
- Source: Application Gateway subnet
- Destination: Frontend VM
- Protocol: TCP
- Port: 80
- Action: Allow
- Purpose: Allow web traffic from Application Gateway to frontend.

**Rule 2: Allow SSH from Bastion**
- Priority: 110
- Source: AzureBastionSubnet
- Destination: Virtual Machines
- Protocol: TCP
- Port: 22
- Action: Allow
- Purpose: Allow secure SSH administration through Azure Bastion.
  ![NSG Inbound Rules](screenshots/frnsg.png)

**Rule 3: Allow Backend API**
- Priority: 120
- Source: Frontend subnet
- Destination: Backend VM
- Protocol: TCP
- Port: 5000
- Action: Allow
- Purpose: Allow frontend-to-backend API communication.
  ![NSG Inbound Rules](screenshots/brnsg.png)

**Rule 4: Allow MySQL Database**
- Priority: 130
- Source: Backend subnet
- Destination: Database
- Protocol: TCP
- Port: 3306
- Action: Allow
- Purpose: Allow backend-to-database communication.
  ![NSG Inbound Rules](screenshots/drnsg.png)

#### 3. Outbound Security Rules

Document the configured outbound rules separately, including priority, destination, protocol, port and action.

#### 4. Security Benefits

- Controlled network communication.
- Restricted unauthorized access.
- Secure communication between application tiers.
- Protected database connectivity.
- Secure VM administration through Bastion.

#### 5. Screenshots

- NSG overview
- NSG subnet association
- Individual inbound rules
- Outbound rules

### 5.5 Frontend Virtual Machine

**VM Name:** `vm-frontend-01`

| Configuration | Value |
|---|---|
| Operating System | Ubuntu Linux |
| Role | Frontend hosting |
| Web Server | Nginx |
| Application | HTML, CSS, JavaScript |

**Description:**

Deployed an Ubuntu Virtual Machine to host the CloudCart frontend application. Configured Nginx as the web server and deployed the frontend files.

**Responsibilities:**
- Display the e-commerce website.
- Present product information.
- Send API requests to the backend.
- Provide the customer-facing interface.

**Key learning:**
- Azure VM deployment
- Linux administration
- Nginx installation and configuration
- Website hosting

**Screenshot:**

![Frontend VM](screenshots/vms.png)

---

### 5.6 Backend Virtual Machine

**VM Name:** `vm-backend-01`

| Configuration | Value |
|---|---|
| Operating System | Ubuntu Linux |
| Private IP | 10.10.2.4 |
| Application Runtime | Python |
| Framework | Flask |
| Application Server | Gunicorn |
| API Port | 5000 |

**Description:**

Deployed a separate Ubuntu Virtual Machine for the CloudCart backend API. Installed Python dependencies and configured the Flask application using Gunicorn.

**Responsibilities:**
- Receive frontend API requests.
- Process application logic.
- Communicate with MySQL.
- Return API responses.

**Key learning:**
- Python virtual environments
- Flask REST API development
- Gunicorn configuration
- Linux systemd service management
- Backend deployment

**Screenshot:**

![Backend VM](screenshots/vms.png)

---

### 5.7 Azure Bastion

**Service:** Azure Bastion

**Description:**

Configured Azure Bastion to provide secure administrative access to Azure Virtual Machines through the Azure Portal without requiring direct public SSH access to the VMs.

**Key learning:**
- Secure VM administration
- Bastion subnet configuration
- Private VM access
- Azure Portal connectivity

**Screenshot:**

![Azure Bastion](screenshots/bastion.png)
![Azure Bastion](screenshots/bastion1.png)

---

### 5.8 NAT Gateway

**Service:** Azure NAT Gateway

**Description:**

Configured NAT Gateway to provide outbound internet connectivity to associated private subnets.

**Purpose:**
- Support outbound internet access.
- Allow Linux package downloads and updates.
- Avoid requiring inbound public connectivity to private VMs.

**Key learning:**
- Outbound connectivity
- NAT Gateway association
- Private network access

**Screenshot:**

![NAT Gateway](screenshots/nat.png)

---

### 5.9 Application Gateway

**Service:** Azure Application Gateway

**Description:**

Used as the planned application traffic entry point for the CloudCart web application.

Application Gateway provides Layer 7 routing capabilities.

**Configuration concepts:**
- Frontend IP configuration
- HTTP/HTTPS listeners
- Backend pools
- Backend HTTP settings
- Health probes
- Routing rules

**Key learning:**
- Layer 7 load balancing
- Application traffic routing
- Backend pool management
- Health probe configuration

**Screenshot:**

![Application Gateway](screenshots/agw.png)

---

### 5.10 MySQL Database

**Database Engine:** MySQL

**Database Name:** `ecommerce`

**Description:**

Installed and configured MySQL for CloudCart application data storage. Created the application database and a dedicated database user for backend connectivity.

**Responsibilities:**
- Store product information.
- Store customer information.
- Store order information.
- Provide database access to the backend application.

**Key learning:**
- MySQL installation
- Database creation
- Database user management
- Privilege configuration
- Backend database connectivity

**Screenshot:**

![MySQL Database](screenshots/data.png)

---

### 5.11 Azure Key Vault

**Service:** Azure Key Vault

**Description:**

Included Azure Key Vault in the project security design for centralized storage and management of application secrets, credentials and sensitive configuration values.

**Key learning:**
- Secrets management
- Access policies and permissions
- Secure application configuration

**Screenshot:**

![Azure Key Vault](screenshots/11-key-vault.png)

---

### 5.12 Azure Monitor

**Service:** Azure Monitor

**Description:**

Included Azure Monitor for infrastructure health, resource metrics and monitoring.

**Key learning:**
- Virtual Machine performance monitoring
- Resource metrics
- Monitoring alerts
- Azure resource health

**Screenshot:**

![Azure Monitor](screenshots/alet.png)

![Azure Monitor](screenshots/26002.jpg)

---

## 6. Application Technology Stack

| Component | Technology |
|---|---|
| Cloud Platform | Microsoft Azure |
| Operating System | Ubuntu Linux |
| Frontend | HTML, CSS, JavaScript |
| Web Server | Nginx |
| Backend | Python Flask |
| Application Server | Gunicorn |
| Database | MySQL |
| Networking | VNet, Subnets, NSGs |
| VM Administration | Azure Bastion |
| Source Control | Git and GitHub |

## 7. Application Testing and Validation

The following tests are included in the deployment validation plan:

| Test | Purpose |
|---|---|
| Frontend access | Verify website availability |
| Backend root API | Verify Flask API response |
| Product API | Verify product retrieval |
| VM communication | Verify private network connectivity |
| Database connection | Verify MySQL connectivity |
| NSG validation | Verify allowed and denied traffic |
| Application Gateway | Verify backend health and routing |

Only successfully completed tests should be marked as passed.

## 8. Project Challenges and Learning Outcomes

This project provides practical experience in:

- Troubleshooting Linux VM connectivity.
- Configuring Nginx and Flask application services.
- Managing Python dependencies and virtual environments.
- Configuring MySQL users and database permissions.
- Understanding private IP communication.
- Troubleshooting NSG rules and application ports.
- Understanding Azure subnet design.
- Managing cloud infrastructure and resource costs.
- Documenting cloud deployment with screenshots.

## 9. Repository Structure

```text
azure-ecommerce-three-tier-project/
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── database/
│
├── architecture/
│
├── screenshots/
│
├── .gitignore
└── README.md
```

## 10. Project Status

This repository documents the CloudCart Azure three-tier project progressively.

Resource deployment, configuration, application testing and screenshots will be updated as each component is completed and verified.

## 11. Author

**Muhammed Sinan P**

GitHub: [mhdsinan916](https://github.com/mhdsinan916)

---

**Project:** CloudCart – Azure Three-Tier E-Commerce Application

**Domain:** Azure Cloud Administration and Infrastructure Deployment

**Purpose:** Hands-on cloud engineering portfolio project.
