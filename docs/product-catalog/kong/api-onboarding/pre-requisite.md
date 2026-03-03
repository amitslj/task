# Steps to onboard a new provider and consumer applications onto Entra ID

## 🔎 Choosing the Right Authentication Flow & Identity Provider

When building or onboarding an application, use the following guidance to select the correct authentication flow and identity provider:

### PKCE Flow (UI apps)

- Use for web and mobile applications with user interaction.

- Choose **entra (Microsoft Entra ID/Azure AD)** for internal apps (employees/internal systems).
- Choose **ping (Ping Identity)** for external apps (partners/public users).

---

### CCF Flow (Backend/service-to-service)

- Use for backend, microservices, or automated integrations.
- **You can leave Client ID empty.**
- Choose **entra (Microsoft Entra ID/Azure AD)** for internal API authentication within UAL, secured by Entra.
- Choose **ping (Ping Identity)** for external-facing backend services (rare; most external apps use PKCE).

---

**How to choose:**
- Select the authentication flow based on your application's type (UI or backend).
- Select the identity provider based on your application's audience (internal or external users).
- For API security within UAL, always use entra.
- For consumer authentication or external communications, use ping.

---

[Confluence: Steps to onboard a new provider and consumer applications onto Entra ID](https://united-dt.atlassian.net/wiki/spaces/KE/pages/1767997603/Steps+to+onboard+a+new+provider+and+consumer+applications+onto+Entra+ID)

---

## Creating a Consumer in Kong Konnect (Manual Steps)

To manually create a consumer in Kong Konnect and configure authentication and ACL access:

### After API Onboarding: Create the Consumer

1. **Create a Consumer:**
   - Go to the Kong Konnect control plane UI.
   - Navigate to "Consumers" and click "Create Consumer".
   - Provide a unique username and custom IDs (use the client ID as the identifier.)

2. **Configure Authentication Method:**
    - Configure the ACL authentication plugin:
    - Add the required ACL group ID(s) under the consumer to control access to specific API routes.

3. **Add ACL IDs to Consumer:**
   - For each API route the consumer should access, obtain the ACL ID from the "ACL Groups" or route configuration.
   - Under the consumer's configuration, add the ACL ID(s) to specify which routes are accessible at the authentication level.
   - Each route will have its own unique ACL ID; add all relevant ACL IDs to the consumer.

**Note:**

- This setup ensures that each consumer is mapped to specific ACL groups and authentication methods, enforcing granular access control per route.

- Consumer creation in Kong Konnect is currently a manual process. The EA team is working on building a subscription portal that will automate consumer onboarding and management. Updates will be provided here once the portal is available.

### Example: Manual Consumer Creation in Kong Konnect

![Example: Manual Consumer Creation](../Images/9804E7C2-5904-4DE8-923C-14D7BC9D7D21.jpeg)

This screenshot illustrates the process of manually creating a consumer in Kong Konnect for API onboarding. Follow the steps above to complete the setup.

### Example: Adding ACL ID to Consumer

![Example: Adding ACL ID to Consumer](../Images/E54458CD-C4CB-4008-9AC8-754109EAA2E0.jpeg)

This screenshot shows how to add an ACL ID to a consumer in Kong Konnect, enabling granular route-level access control.

### Example: How to Get the ACL ID for a Route

![How to Get the ACL ID for a Route](../Images/79DC5AAA-D78C-4518-94BF-9B229E290077.jpeg)

To find the ACL ID for a specific route, open the ACL plugin configuration for that route in Kong Konnect. The ACL ID is shown at the bottom under the "Allow" section of the plugin-specific configuration. Each route will have its own ACL plugin and corresponding ACL ID.