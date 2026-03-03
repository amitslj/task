---
title: Veracode
tags:
  - Veracode
---

## Introduction

**Veracode** enables you to quickly and cost-effectively scan software
for flaws and get actionable source code analysis results.

Veracode Static Analysis supports all widely used languages for desktop,
web and mobile applications. This makes Veracode a great choice of
static analysis tool for C/C++, Java, C\#, .NET, and many other
languages.

Simply submit your code to our online platform, and you will receive a
remediation plan with detailed results of vulnerabilities and flaws
within your application or within third-party code it contains

Veracode provides specific packaging recommendations for ensuring
successful scans. Review the general guidance that applies to all
Veracode static scans.

## Veracode Tool Login

*  Login to the Veracode using the url - <https://veracode.ual.com/>

![](VeracodeDevops/media/image1.png)

*  To get access to Veracode, please work with veracode team by sending them an email. You can also request access using the link - [Veracode Access Link](https://united.servicenow.com/hrportal/?id=sc_cat_item&sys_id=0f4dbe39db834c1015d65f7748961937)

*  To find the API credentials of Veracode, move to your account settings in Veracode as below.

![](VeracodeDevops/media/image2.png)

![](VeracodeDevops/media/image3.png)

Revoke the API credentials and make a note of the credentials so that it
can be used for future purpose. Else, every time you have to generate
API credentials and reconfigure it in the CI tools.

## To Get Started with an Application profile

1\. Email the Application Security team at
[**DT-CDR-Application-Security\@united.com**](mailto:DT-CDR-Application-Security@united.com)
to arrange a consultative meeting to discuss application profile
creation.

2\. During the consultative meeting, discuss your application portfolio
with the Application Security team and provide any information required.

3\. The Application Security team will create Application Profile(s)
based on your application keys. The Application Security Team will
notify you of successful profile creation through email. 4. Use the
Application Profile(s) and the procedures detailed below to conduct SAST
scanning

## Veracode Packaging requirements

Veracode provides specific packaging recommendations for ensuring
successful scans. The Veracode Platform requires an executable set of
files to perform a static scan. All the executables must be uploaded.
You can upload archives of multiple application files in these formats:
ZIP, TAR, TAR.GZ, TGZ

Veracode provides compilation and packaging recommendations for popular
languages and frameworks.

This list provides a high-level overview of the packaging requirements
for some of the most popular supported languages:

**Java**

> Upload JAR, WAR, or EAR files with debug symbols.

.**NET**

> Generate a debug build, zip the built files, and upload the ZIP file.

-   If the application contains ASP files, publish the website to a
    > directory, zip the published directory, and upload the ZIP file.

-   If the application contains TypeScript files, zip the source
    > TypeScript files and upload them separately.

**JavaScript and TypeScript**

> Upload ZIP files, including
> the node_modules or bower_components folders, if applicable.

**PHP**

> Zip the application source files and upload the ZIP file.
> Include composer.lock in the root of your ZIP archive.

**Scala**

> Upload JAR files with debug symbols.

**Groovy**

> Upload JAR or WAR files with debug symbols.

**Kotlin**

> Upload JAR or WAR files with debug symbols.

**Apex**

> Zip the application source files and upload the ZIP file.

**PL**/**SQL**

> Zip the application source files and upload the ZIP file.

**Classic ASP**

> Zip the application source files and upload the ZIP file.

**Perl**

> Zip the application source files and upload the ZIP file.

**Python**

> Zip the application source files and upload the ZIP file.
> Include Pipfile.lock in the root of your ZIP archive.

**Android**

> Generate a debug build and package it as an APK file.

**Cordova**

> Upload a compiled APK or IPA file.

**React Native**

> Zip the application source files and upload the ZIP file, or upload a
> compiled APK or IPA file.

**Ionic**

> Zip the application source files and upload the ZIP file.

**C++ using Red Hat Linux**

> Upload a debug build compiled with the -gdwarf-2 -g3 -O0
> -fno-builtin flags using GCC.

**Visual C++**

> Upload a debug build compiled with the /Zi /Od /GS- /MTd /link
> /INCREMENTAL:NO /DEBUG:FULL flags.

**COBOL**

> Extract source code files from mainframe systems as UTF-8 encoded text
> files, zip the extracted files, and upload the ZIP file.

**RPG**

> Extract source code files from mainframe systems as UTF-8 encoded text
> files, zip the extracted files, and upload the ZIP file.

**Virtual Basic 6**

> Zip the application source files and upload the ZIP file.

## Teamcity Build configuration for Veracode Sandbox scan

1\.  In the teamcity, a generalized veracode scan example can be found in this [Build Step](https://teamcity.ual.com/admin/editBuild.html?id=template:AirportOperations_ThorCbj_CiFortifyScans_TemplateVeracodeScan)

![](VeracodeDevops/media/image4.png)

2\.  In the general settings, Provide the artifact path, build number format

> ![](VeracodeDevops/media/image5.png)

3\.  Below build Steps needs to be configured for build configuration.

a\.  Containerized Install Node Modules and Zip

In this step, build configuration is done for npm installation and for
zipping the checked out code. For javascript applications, the code
needs to be packaged as zip code based on the packaging rules of
Veracode.

b\. Perform a SandBox Scan

Choose meta runner type as Sandbox SAST Scan and provide the necessary
details as provided in the template.

![](VeracodeDevops/media/image6.png)

![](VeracodeDevops/media/image7.png)

## To check the scan results in the Veracode tool

1\.  Login to the Veracode tool using your credentials. Choose the application for which scan results need to be verified as below.

![](VeracodeDevops/media/image8.png)

2\.  Choose the sandbox name and then the scan name as below.

![](VeracodeDevops/media/image9.png)

![](VeracodeDevops/media/image10.png)

3\.  Click on view results to see the scan results.

4\.  An email will be sent upon completion of the scan.

## Veracode scanning configuration for DevOps Team:

As first steps, familiarize yourself with the Veracode by following the
instructions and the Veracode Developers guide.

**Introduction:**

Login to Veracode by following the link <https://veracode.ual.com> and
using your VID & password

After logging into the Veracode, browse towards the My Portfolio, and
select Applications to view the list of applications as given in the
figure 1.

![](VeracodeSCORE/media/image1.png)

Figure 1: Veracode All Applications dashboard

The Application scans are created by running the TeamCity CI jobs -- We
usually have Sandbox scans and the policy scans.

**Deep Dive:**

The Veracode scanning build configuration step requires the Zipped file
for both the docker builds or the lambda builds.

The normal difference from the regular builds is that the build to be
done using the Debug Mode to be True as shown in the figure 2.

![](VeracodeSCORE/media/image2.png)

The First push to the Veracode will be done as a manual setup to the
sandbox environment as they need to setup their packages and file
selections. This is usually done by the App Team in coordination with
the Veracode team.

The DevOps team role is to create the debug build in the CI job, send
the built files to artifactory, and set up the Build step for the SAST
scanning.

Link to an example Veracode scan job Harness: [Veracode Scan Against Java App](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/home/orgs/OperationsTechnology/projects/DXO/pipelines/harnesshelloworldjavajar/deployments/QBd3LetcSDyVroEyrEkAcw/pipeline?storeType=INLINE&step=ftwO_o_-Qy2dq8sQvEddxw&stage=u07SLdsgRo-mb0mmXkrNcw&childStage=&stageExecId=)

## Harness Veracode Common Secrets

Please refer the harness common secrets docs to get veracode secret details [here](../../../documentation/Common-Secrets.md/#veracode-secrets)

The below account secrets have been updated by the veracode team on 11/09/2023. The secrets are updated/managed by security team.

![Veracode Acccount Secrets](../images/veracode_harness_account_secrets.png)

Security Team Contact: Blasi, Mitchell[mitchell.blasi@united.com],  Knight, Rodell [donald.knight@united.com]

The harness account secrets for veracode can be updated using REST api calls. Please refer this [doc](https://apidocs.harness.io/tag/Account-Secret#operation/update-account-scoped-secret).
