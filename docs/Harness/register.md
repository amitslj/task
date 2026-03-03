---
title: Register
---


# Register

---

## Why do we need it?
Registering resources ensures all entities are tracked, onboarded, and managed within Harness IDP. It supports compliance and smooth collaboration.

---

### Watch: Harness IDP Registration Tutorial

[![Tutorial: How to Register your Software Components in Harness IDP (Powered by Backstage)](https://i.postimg.cc/T3pf0D9r/temp-Imagew-T3-LER.avif)](https://www.youtube.com/embed/YgtIMDGMzJE)

> Watch this tutorial to learn how to register your software components in Harness IDP using Backstage.

---

## How to use
- Register new applications, services, or other resources.
- Complete onboarding steps.
- Track registration status and history.

---

**Real-world Example:**
A product owner needs to onboard a new microservice to Harness IDP. They use the registration UI to enter service details, assign owners, and set tags. The onboarding workflow automatically tracks the registration status, sends notifications to relevant teams, and ensures compliance checks are completed before the service goes live. This streamlines onboarding and improves visibility for all stakeholders.

---

### Registration UI Overview

![Harness IDP Registration UI Screenshot](https://i.postimg.cc/T3pf0D9r/temp-Imagew-T3-LER.avif)

The image above shows the Harness IDP registration interface. Here, users can easily onboard new applications, services, or resources. The UI provides clear steps for registration, status tracking, and history review, ensuring a smooth and compliant onboarding experience for all entities.

---

## Which One to Use: Component, API, or Resource?
- **Component:** Use this when you want to register a deployable unit, microservice, application, or any entity that represents a functional part of your platform.
- **API:** Select this when you are registering an interface or endpoint that exposes functionality to other services or users, such as REST, GraphQL, or gRPC APIs.
- **Resource:** Choose this for shared assets, databases, storage buckets, or infrastructure elements that are used by components or APIs but are not themselves deployable services.

---

## Step-by-Step Registration Guide

![Step 1: Registration UI](image/register-1.avif)

*This screenshot shows the first step in the Harness IDP registration process. Here, users begin onboarding a new application, service, or resource by entering essential details in the registration UI. The interface is designed for clarity and ease of use, guiding users through each required field to ensure a smooth and compliant onboarding experience.*


![Step 2: Create form](image/register-2.png)
*This image displays the registration form in Harness IDP. Users fill out key details such as name, owner, tags, and documentation links for the new application, service, or resource. The form ensures all required information is captured for successful onboarding and future management.*

![Step 3: Form for creating resource](image/register-3.png)
*This screenshot illustrates the process of creating a new resource in Harness IDP. Users specify resource details such as type, configuration, and associations with other components or APIs. This step ensures shared assets and infrastructure elements are properly registered and managed within the platform.*

Upon each create resource, fill in the required details and click **Save**.

Now you are ready to use the component in Harness IDP.

