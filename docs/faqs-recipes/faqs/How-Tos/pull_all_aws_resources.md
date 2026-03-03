# How To Query AWS Resources Based On Tags

## <ins>Introduction</ins>

There have been cases in the past where there is need for project owners to know the actual number of resources in a Hub Account seeing that there are multiple projects/ApplicationCI in these hub accounts. We’ve also seen use cases where a Micro Account (MA) house more than one ApplicationCI. This guide contains steps on how you can query all resources in an AWS Account that meets a certain criterion (e.g/common ApplicationCI:xxx)

## <ins>Steps</ins>

* Login to the said AWS Account 
* In the services bar search for All supported resource types or you select the resource type you intend to preview. See list of supported resource types [Resource Groups & Tag Editor](https://us-east-1.console.aws.amazon.com/resource-groups/home?region=us-east-1)
* Click on create a resource group

![aws resource](<../images/aws resource.PNG>)

* Select Tag based which is the default option.
* For Group criteria you can either leave the default option which is "All supported resource types" or you can select the resource type you intend to preview. See list of supported resource types [here](https://docs.aws.amazon.com/ARG/latest/userguide/supported-resources.html)
* Enter the tag key and tag value and click on preview group resources like so;

![aws resource 2](<../images/aws resource 2.png>)

* Export all tags as CSV.  
* Repeat the same step for other regions. 
