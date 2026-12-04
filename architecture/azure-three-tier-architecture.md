# CloudCart – Azure Three-Tier Architecture

## Architecture Flow

```text
                    INTERNET
                        |
                        v
             AZURE APPLICATION GATEWAY
                        |
                        v
                 FRONTEND SUBNET
                        |
                        v
                FRONTEND VM (FVM)
                 Nginx Web Server
              HTML / CSS / JavaScript
                        |
                        v
                 BACKEND SUBNET
                        |
                        v
                BACKEND VM (BVM)
                 Python Flask API
                     Gunicorn
                        |
                        v
                 MYSQL DATABASE
                    ecommerce

       AZURE VIRTUAL NETWORK (VNet)

Supporting Infrastructure:
- Azure Bastion – Secure VM administration
- NAT Gateway – Outbound internet connectivity
- NSGs – Network traffic security
- Azure Key Vault – Secrets management
- Azure Monitor – Resource monitoring
```

## Architecture Explanation

The frontend VM hosts the customer-facing web application. The backend VM processes API requests and communicates with the MySQL database.

Azure Application Gateway manages incoming application traffic. Network Security Groups control network access, while Azure Bastion provides secure administrative access to the virtual machines.
