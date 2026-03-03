# ECR Design information

## Overview

  This section outlines the architecture involved for securely pulling images from Public Amazon ECR, scanning them, and distributing to downstream AWS accounts using a centralized private ECR system. The solution includes custom authentication, observability via Dynatrace, and automated resource provisioning using cloudformation, harness pipelines, templates and shell scripts.

## EA Recommended Design For Pulling Public ECR Images

![EA Diagram](../../images/ECR_Design.png)
