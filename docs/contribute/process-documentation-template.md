# Process Documentation Guidelines

## Writing Contribution Good to Knows:

Follow these guidelines when using Markdown to contribute and edit content within Platform Community Hub:

- Keep it clear and concise.
- Incorporate visuals to complement process flows or text, when necessary.
- Provide links to related documentation, articles, or web pages, and update the link display text. 
- Prioritize and segment related information.
- Put any page instructions in a table to the left of the screen print (i.e., requirements, time to complete, services used, date updated).

  ![table_instructions_sample](images/template_documentation/table_instructions_sample.png)


## Titles and Headers:

For titles and headers, use sentence case capitalization. Even though you're using sentence case, don't put a period at the end of a title or heading. For example:

- What you will accomplish
- Pre-requisites for environment setup
- Workflow examples

Capitalize the names of products (i.e., Harness, TeamCity, Veracode).

## Text Specifics:

- Use a variable-width typography when editing in Markdown and use one font type throughout the page. For example:
  - Titles and headers: Arial size 14 font
  - Paragraphs and supplemental text: Arial size 12 font

- Don't use & instead of *and* in headings, text, navigation, or tables of contents.
  - It is ok to use & when referencing UI elements or for technical purposes in code.

- Yellow to use when putting a rectangle around reference points: **yellow**, 2pt in width
    
- Yellow to use when highlighting: **yellow**
    <mark>Concept</mark>

Limit the concepts or selections you highlight/circle (put a rectangle around) per screenshot to one. For example, if you are *circling* the menu option to select on a page, you do not need to *circle* anything else on that image. Keep it simple.

Excluding titles, use the same font size and type throughout the entire document – including tables, identifying steps in a process, or providing a term definition. Avoid bolding words in the middle of a sentence, step, or paragraph. 

Use active voice to emphasize the person or thing performing the action. For example:

- Save the file to the desktop.
- The file was saved to the desktop.

It is ok to use passive voice when emphasizing an object over an action. For example:

- The file is saved.

**Grammar Guidance:**  

- For AI writing and grammar assistance, visit [Grammarly](https://www.grammarly.com/).


## Documenting Instructions or Steps in a Process:


When writing out steps for a process, include **Steps** in the title and indicate the total number of steps. Number each step, and in parentheses, write the total number. If there is only one step, use a bullet point instead of numbering.

**The three (3) steps to access the Platform Community Hub:**

1. Double click the Google Chrome browser icon on your desktop.
2. Type `platform.ual.com` in the address bar and press Enter.
3. Start browsing the Platform Community Hub.

To write great documentation for Platform Community Hub:

- Save this document for future reference.

Every step in a process contains a title and description. In some instances, you can break a step down into a series of separate actions. This is often used when there are multiple steps required to complete one step in a workflow, label those supporting steps as sub-steps. For example:

**Step 1 – Launch the Google Chrome browser icon on your desktop.**

   1.1.  Grab your mouse.  
   1.2.  Move your mouse across the screen.  
   1.3.  Hover over the Google Chrome icon and double-click mouse button 1 on the left.

Do not include instructions for multiple processes on one page. Main steps (1, 2, 3, etc.) should start on a new page and be clearly defined.

Do not redescribe the steps of another process (i.e., no duplication) but provide a link to that document.

- Links should be underlined and in blue.  
  ![inserting_links](images/template_documentation/inserting_links.png)


## Adding Visuals:

When circling, highlighting, or identifying important information on a screenshot to complement a process flow or a concept example, follow these guidelines:

- Only provide a screenshot of the step or message you're visualizing, not the entire web page.
- If circling or highlighting information, circle in red, highlight in yellow. Do not add arrows or lines to images.
- When circling significant information, circle the entire field.
- Save screenshots with descriptive file names that better indicate what they represent. 
- Indicate what the screenshot is depicting, whether it be in the context it follows or in a brief write up below the image (especially if you are highlighting or circling within the image).
  
  - This provides additional context without covering up too much of the visual. 
  - Use Arial size 12 font.

**Bold** the key focal point depicted in the screenshot or steps of a process, i.e., the option to select or page to open. For example:

- Inside of your organization, you can select **View Projects** and choose your respective project from the list:  
  ![process_documentation_screenshot](images/template_documentation/process_documentation_screenshot.png)

## Adding Tables:

Tables should be outlined in light gray with size 10 black Arial font, titles capitalized and bolded.

| **Variable Name** | **Value**   | **Description** |
|-------------------|-------------|-----------------|
| Servicename        | <+input>    | The Veracode profile name should be given as a ServiceName variable at the project level to inherit into all pipelines and jobs during run-time. Failure to provide the ServiceName variables will result in Veracode app check failure. |
| ArtifactPath       | <+input>    | The path to upload packaged build artifact to Veracode sandbox. |
