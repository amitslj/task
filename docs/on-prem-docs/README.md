# SCORE Cloud Documentation
Welcome to the SCORE Cloud DevOps and Architecture Team's collaborative cloud documentation hub!

This Repo will serve as an entrypoint for accessing all other repos/wikis for various items. 

Please visit this [Repo's wiki tab](https://github.ual.com/SCORE-Cloud-Resources/Documentation-Home/wiki) to see the glossary of our documentation thus far.

### Goals
* Decrease the learning curve to United's cloud.
* Allow all teams to collaborate on best practices with solutions and examples.
* Never solve the same problem twice across any team.

## New Applications and Cloud Members
If you are starting a new applications, or are new to the cloud, please visit the [Getting Started](https://github.ual.com/SCORE-Cloud-Resources/Documentation-Home/wiki/Getting-Started) page.

## New Application DevOps Onboarding
1. Inform the team about the application infrastructure service manifest page - The team should be able to provide the manifest details as a precursor for how to build 
2. Create a new channel for the team under the "SCORE Applications" Team in the format {AppCI} - {App Name}
   1. Add application team members to the SCORE Applications team - assign all members a tag for the AppCI
   2. Post a welcome message tagging the team with @{AppCI} and a welcome message explaining to them the purpose and how to contact us with @DevOps (Feel free to sample from other channels, we should standardize this welcome message with links to further documentation)

## [Services](https://github.ual.com/SCORE-Cloud-Resources/Documentation-Home/wiki/Services)
The SCORE DevOps and Architecture team has standardized solution patterns to a number of AWS services. For the fastest buildout of your application, design your application utilizing standardized services.

If the SCORE DevOps and Architecture team does not have a standardized solution for this service, anticipate trial and R&D time in your DevOps buildout estimates (Potentially 2-4 weeks depending on the new service). Please voice any new services/solution patterns to SCORE DevOps and Architecture as soon as possible to mitigate timeline disruption as much as possible.

If the desired service is not an [Approved Service by Cloud Engineering](https://coe.ual.com/Cloud/_layouts/15/start.aspx#/SitePages/United%20Cloud%20Services.aspx), it may not be a potential option. If the service can be considered please factor in much greater lead time (1-2 months).

## Service Manifest
To ease the process of conveying DevOps buildout requirements, please provide the DevOps team with a Service Manifest for all required services/items. 

Each manifest data field directly translates to parameters passed into our Cloudformation teamplates for your services/infrastructure.

Please vist the [Services Wiki Page](https://github.ual.com/SCORE-Cloud-Resources/Documentation-Home/wiki/Services) for our list of services, examples, manifest items, and documentations.

## Getting Help
1. Review this wiki and the [COE documentation](https://coe.ual.com/Cloud/)
2. Review AWS Documentation
3. Reach out to your Score DevOps partner in the [Teams channels](https://teams.microsoft.com/l/team/19%3a42e04c47500041a6b33576121f17c8ab%40thread.skype/conversations?groupId=7348c2b5-29c3-48fa-955c-3b065330ddd0&tenantId=1146cf6d-9b72-4828-bd04-9f1ccb305586)
4. Submit a [Cloud Engineering Support Request Ticket](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=6bf59ae6db72eb003be104c2ca961911)
5. Contact AWS Support 
