---
status: pending
tags: []
subject: Psychiatry
topic: Public Health And Other Topics
up: 269
---

# Important Dates in Mental Health

Tracking significant global health days is crucial for public health awareness, advocacy, and reducing the stigma associated with psychiatric illnesses. The following table summarizes the most important dates in mental health, along with their clinical significance and core features.

### Global Mental Health Observance Dates

| Date | Mental Health Event | Clinical Significance & Key Explanations |
| :--- | :--- | :--- |
| **March 30th** | **World Bipolar Day** | Raises awareness for **Bipolar Mood Disorder**. Characterized by recurrent episodes of mania (elevated mood, impulsivity, grandiosity, flight of ideas) and major depression. |
| **April 2nd** | **World Autism Day** | Highlights **Autism Spectrum Disorder (ASD)**. ASD is a neurodevelopmental disorder presenting typically around 3 years of age, characterized by marked impairment in reciprocal social interaction, lack of eye contact, and stereotypic/repetitive behaviors. |
| **April 7th** | **World Health Day** | Promotes global health equity. According to the World Health Organization (WHO), health is defined as a state of complete physical, mental, and social well-being, and not merely the absence of disease or infirmity. |
| **May 24th** | **World Schizophrenia Day** | Focuses on **Schizophrenia**, a severe psychotic illness marked by positive symptoms (delusions, hallucinations) and negative symptoms (apathy, alogia, anhedonia). |
| **May 31st** | **World No-Tobacco Day** | Aims to reduce tobacco use and nicotine dependence. Nicotine is the most common substance use disorder globally. |
| **September 10th** | **World Suicide Prevention Day** | Addresses the critical need for suicide prevention. Suicide is the most common cause of premature death among psychiatric patients, with a lifetime risk 5-10 times higher in schizophrenia and elevated rates in mood disorders. |
| **September 21st** | **World Alzheimer’s Day** | Dedicated to **Alzheimer's Disease**, the most common major neurocognitive disorder (dementia). Pathologically characterized by extracellular beta-amyloid plaques and intracellular tau protein neurofibrillary tangles. |
| **October 10th** | **World Mental Health Day** | A day for global mental health education, awareness, and advocacy against social stigma. Aims to bridge the massive treatment gap worldwide. |
| **December 3rd** | **International Day for Persons with Disabilities** | Advocates for the rights and well-being of persons with disabilities. Under the Rights of Persons with Disabilities (RPWD) Act, this includes intellectual developmental disorders, autism spectrum disorder, specific learning disabilities, and severe mental illnesses. |

---

### Easy-to-Remember Mnemonics

To memorize the chronological order of the disorders/topics celebrated from March to December, use the following mnemonic based on the first letters of the conditions: 

**B**ad **A**pples **H**urt **S**tomachs, **T**hough **S**ome **A**re **M**ostly **D**elicious!

*   **B**ad = **B**ipolar Day (March 30)
*   **A**pples = **A**utism Day (April 2)
*   **H**urt = **H**ealth Day (April 7)
*   **S**tomachs = **S**chizophrenia Day (May 24)
*   **T**hough = **T**obacco (No-Tobacco) Day (May 31)
*   **S**ome = **S**uicide Prevention Day (September 10)
*   **A**re = **A**lzheimer's Day (September 21)
*   **M**ostly = **M**ental Health Day (October 10)
*   **D**elicious = **D**isabilities Day (December 3)

### Month-by-Month Number Associations
If you struggle with the exact dates, group the months and numbers:
1. *Spring (March/April/May)*: 
   * **30, 2, 7, 24, 31** 
   * Think: "At the end of March (**30**), April starts early (**2, 7**) and May ends late (**24, 31**)."
2. *Fall/Winter (September/October/December)*: 
   * **10, 21, 10, 3**
   * Think: "September spans the month (**10, 21**), October repeats the ten (**10**), and December drops to three (**3**)."

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
