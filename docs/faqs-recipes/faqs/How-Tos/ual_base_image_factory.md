---
title: How to use UAL Base Image Factory Images
tags:
  - UAL Base Image Factory
  - Java
  - Node
  - Dotnet
---

## Purpose

How to use UAL Base Image Factory Images

## Solution

Please go through the below instruction steps to use UAL Base Image Factory Images for `java` , `dotnet` and `node`.

!!! question "Assistance"

    Please go through the UAL Base Image Factory Harness pipeline workflow for java, nodejs and dotnet below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for UAL images support.
    - [x] [Ual-Base-Image-Github-Repository]: Click on the link to view the UAL base images repository for java and node.
    - [x] [Ual-Base-Image-Factory-Pipeline]: Click on the link to view the UAL Base Image Factory harness project pipeline workflow for java, node and dotnet

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Platform.Base-Image-Templates/issues/new/choose
    [Ual-Base-Image-Github-Repository]: https://github.com/United-Airlines-Org/EHA.Platform.Base-Image-Templates 
    [Ual-Base-Image-Factory-Pipeline]: https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/PlatformEngineeringEHA/projects/Base_Image_Factory/pipelines

In modern software development, building applications or microservices with security in mind is paramount. Image factories, leveraging base images tailored for specific programming languages like Java, Node.js, and .NET, play a crucial role in enhancing security and reducing vulnerabilities. Let's delve into why they are important and the benefits they offer.

### Importance

#### Security Compliance

Image factories ensure that the base images used for application development comply with security standards and best practices. This helps organizations meet regulatory requirements and mitigate security risks.

#### Vulnerability Management

By utilizing image factories, developers can easily update base images to patch vulnerabilities or incorporate security fixes promptly. This proactive approach minimizes the window of exposure to potential threats.

#### Consistency and Reproducibility

Image factories enable the creation of consistent development environments across teams. By standardizing base images, developers can reliably reproduce builds, reducing the likelihood of introducing vulnerabilities due to environment discrepancies.

#### Reduced Attack Surface

Customized base images from image factories can be tailored to include only necessary dependencies and libraries, thereby reducing the attack surface. This lean approach minimizes the potential entry points for attackers.

### Benefits

#### Enhanced Security Posture

By utilizing base images from image factories with built-in security measures, organizations can strengthen their overall security posture. This proactive approach mitigates the risk of security breaches and data compromise.

#### Faster Time to Market

Image factories streamline the development process by providing pre-configured base images optimized for specific programming languages. This accelerates the deployment of secure applications or microservices, leading to faster time to market.

#### Simplified Maintenance

With image factories, managing dependencies and updates becomes more manageable. Developers can leverage automated processes to incorporate security patches and updates into base images, simplifying maintenance tasks and reducing operational overhead.

#### Improved Collaboration

Standardizing base images through image factories promotes collaboration among development teams. By sharing consistent environments, developers can collaborate more effectively, leading to higher-quality software with fewer vulnerabilities.

### Usage

#### Java

A lot of organizations go for alpine based openjdk as their base image for java applications. Alpine based images are lightweight open source images, with minimal packages to run a Java application. But the support (performance, security etc.) is not always guaranteed in time.

The alternatives to alpine based openjdk images could be other open source java images like Corretto by Amazon. LTS for Amazon Corretto8 is guaranteed until at least June 2023 at no cost. Corretto images comes with Amazon’s proprietary linux distribution called Amazon Linux 2.

The UAL Base Image Factory Images for java has been built using `amazoncorretto` and will be applicable to most of the java-based projects with standard configuration with no wiz vulnerabilities. This allows for more consistence experience across our teams, freeing them from the tedium of bumping image versions to fix vulnerabilities.

We align to the LTS(Long-Term-Support) versions to minimize the amount of churn and refactoring for application teams.

To use UAL Base Image Factory images for java in your application dockerfile, simply change the `FROM` instruction in your Dockerfile to the appropriate image.

* Java 8: `artifactorycloud.ual.com/eha-base-images/java/jdk:8-alpine`
* Java 11: `artifactorycloud.ual.com/eha-base-images/java/jdk:11-alpine`
* Java 17: `artifactorycloud.ual.com/eha-base-images/java/jdk:17-alpine`
* Java 18: `artifactorycloud.ual.com/eha-base-images/java/jdk:18-alpine`
* Java 19: `artifactorycloud.ual.com/eha-base-images/java/jdk:19-alpine`
* Java 20: `artifactorycloud.ual.com/eha-base-images/java/jdk:20-alpine`
* Java 21: `artifactorycloud.ual.com/eha-base-images/java/jdk:21-alpine`

Presuming you use the standard harness java ci template v1.0.1 and have build the jar/war/ear. Please refer the sample dockerfile below.

```bash
FROM artifactorycloud.ual.com/eha-base-images/java/jdk:17-alpine
COPY target/*jar /app/app.jar
EXPOSE 8080
ENTRYPOINT java -javaagent:/app/dd-java-agent.jar -Dspring.profiles.active=${Java_ENVIRONMENT} -jar /app/app.jar
```

You can also view the UAL Base Image Factory Images for java in artifactory cloud docker registry. Click on the link [here](https://artifactorycloud.ual.com/ui/repos/tree/General/eha-base-images/java).

#### Node

We utilize official Node.js images as the base images in our Dockerfile for constructing an image factory tailored for Node.js. By adhering to standards and implementing robust security measures, we aim to address vulnerabilities, including the recent Wiz vulnerabilities. These vulnerabilities, such as those identified by Wiz, can pose significant risks to Node.js applications if left unmitigated. By leveraging official Node.js images as the foundation and integrating security best practices into our image factory pipeline, we can effectively fix these vulnerabilities. This approach ensures that the resulting images are secure and compliant, thereby bolstering the security posture of applications built and deployed using these images. Ultimately, our focus on security in the image factory process contributes to the development and deployment of secure applications on the Node.js platform.

To use UAL Base Image Factory images for nodejs in your application dockerfile, simply change the `FROM` instruction in your Dockerfile to the appropriate image.

* Node 16: `artifactorycloud.ual.com/eha-base-images/node/node:16-alpine`
* Node 18: `artifactorycloud.ual.com/eha-base-images/node/node:18-alpine`
* Node 20: `artifactorycloud.ual.com/eha-base-images/node/node:20-alpine`
* Node 21: `artifactorycloud.ual.com/eha-base-images/node/node:21-alpine`

Presuming you use the standard harness nodejs ci template v1.0.1 and have build artifacts. Please refer the sample dockerfile below.

```bash
# Create image based on the official Node 18 image from artifactorycloud
FROM artifactorycloud.ual.com/eha-base-images/node/node:18-alpine as build
RUN node -v
RUN whoami

ARG NPM_TOKEN
# add `/app/node_modules/.bin` to $PATH
ENV PATH /app/node_modules/.bin:$PATH

# Create a directory where our app will be placed
RUN mkdir -p /app

# Change directory so that our commands run inside this new directory
WORKDIR /app

# Get all the code needed to run the app
COPY . /app/

# Expose the port the app runs in
EXPOSE 4500


RUN echo $WORKDIR

RUN ls -a

# ENTRYPOINT
CMD ["node", "./server/app.js"]
```

You can also view the UAL Base Image Factory Images for node in artifactory cloud docker registry. Click on the link [here](https://artifactorycloud.ual.com/ui/repos/tree/General/eha-base-images/node).

#### Dotnet

In our Dockerfile for building an UAL Base image factory for .NET, we rely on official `SDK` and `Aspnet` images provided by Microsoft for .NET 6 and .NET 8 versions. By adhering to industry standards and implementing robust security measures, we aim to mitigate vulnerabilities, including those that may affect the security of .NET applications. Leveraging these official `SDK` and `Aspnet` images ensures a reliable foundation for our image factory pipeline. The recent Wiz vulnerabilities underscore the importance of proactive security measures in the development and deployment of .NET applications. By integrating security best practices into our image factory process, we can effectively address these vulnerabilities and ensure the security of applications built and deployed using .NET. Our commitment to security in the image factory workflow contributes to the overall resilience and integrity of .NET-based applications, promoting a secure development and deployment environment.

To use UAL Base Image Factory images for dotnet in your application dockerfile, simply change the `FROM` instruction in your Dockerfile to the appropriate image.

* Dotnet SDK 6: `artifactorycloud.ual.com/eha-base-images/dotnet/sdk:6`
* Dotnet SDK 8: `artifactorycloud.ual.com/eha-base-images/dotnet/sdk:8`
* Dotnet Aspnet 6: `artifactorycloud.ual.com/eha-base-images/dotnet/aspnet:6`
* Dotnet Aspnet 8: `artifactorycloud.ual.com/eha-base-images/dotnet/aspnet:8`

Presuming you use the standard harness dotnet ci template v1.0.1 and have build artifacts. Please refer the sample dockerfile below.

```bash
# Build runtime image
FROM artifactorycloud.ual.com/eha-base-images/dotnet/sdk:6
WORKDIR /app
COPY . ./
EXPOSE 443
RUN ls .
RUN ls -lart ./artifactory/net6.0/
ENTRYPOINT ["dotnet", "YourApp.dll"]
```

You can also view the UAL Base Image Factory Images for dotnet in artifactory cloud docker registry. Click on the link [here](https://artifactorycloud.ual.com/ui/repos/tree/General/eha-base-images/dotnet).

!!! note "Sample Wiz Vulnerability Report for an app using UAL Base Image Factory Java Image"

    When a base image has a vulnerability, you will inherit this in your newly created image. The UAL Base Image Factory Images will fix this issue.

    Using the java or node or dotnet base image, minimal WIZ vulnerabilities will be reported from the base image which should align with the united security standards.

    ![Java Base Image Wiz](../images/java_base_image_wiz.png)

!!! info "Non-Root user"

    A best security practice for containers is to not run them as `root` unless totally necessary. This helps prevent privilege-escalation attacks.

    By default, this image runs using a `non-root` user with these settings.

    * USER_NAME: nonroot
    * USER_UID: 1000 [UID is for the linux user ID to run the application as]
    * GROUP_NAME: nonroot
    * USER_GID: 1000 [GID is for the linux group ID to run the application as]
