---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 105
---

# Differentiate screening test and diagnostic test

### **Definitions**

**Screening Test**
Screening refers to the early detection of disease during the preclinical phase, in which biological manifestations exist but before signs or symptoms are apparent. It is an initial, rapidly applied examination to sort out apparently healthy individuals who are at an increased risk of a disease. Those who yield positive screening results are subsequently referred to a physician for a definitive diagnostic work-up. 

**Diagnostic Test**
Diagnosis refers to the identification of disease during the clinical phase, in which symptoms or signs of a disease are already present at the time of testing. It is an evaluation aimed at confirming or refuting the exact existence of a disease. 

---

### **Differences Between Screening and Diagnostic Tests**

**Mnemonic to remember the parameters:** 
*<u>**D**octors **A**lways **T**rust **B**lood **C**ounts **T**o **A**ssess **B**ad **I**nfections</u>*

| Parameter | Screening Test | Diagnostic Test |
| :--- | :--- | :--- |
| **D**one on | Apparently healthy and asymptomatic individuals. | Sick individuals or cases with symptoms/indications. |
| **A**pplied to | Large groups or populations. | Single patients or individuals. |
| **T**est results | Arbitrary and final. | Not final; modified and established in light of new clinical evidence. |
| **B**ased on | One specific criterion or a pre-determined cut-off point. | A comprehensive evaluation of signs, symptoms, and laboratory findings. |
| **C**ost | Relatively cheaper and less expensive. | More expensive, but justifiable to definitively establish a diagnosis. |
| **T**ime taken | Relatively rapid. | Time-consuming. |
| **A**ccuracy | Less accurate (relatively inaccurate). | Highly accurate. |
| **B**asis for treatment | Cannot be used as a firm basis for initiating treatment. | Used as the definitive basis for starting treatment. |
| **I**nitiative | Comes from the investigator or the agency providing preventive care. | Comes from the patient seeking help with a specific complaint. |

---

### **Clinical Relevance**
Screening and diagnosis are not competing concepts; rather, they are a complementary, sequential process in public health. For instance:
*   Using *colonoscopy* to identify asymptomatic, precancerous adenomatous polyps in a healthy 50-year-old is a **screening test**. 
*   However, if a patient presents to the clinic complaining of gastrointestinal bleeding, performing a *colonoscopy* to find the cause of the bleeding is a **diagnostic test**.
*   Likewise, if a routine *mammography* screening yields a positive result, it must be followed up by a definitive diagnostic procedure like a *breast biopsy* (plus histologic examination) to truly establish the presence of cancer.

> [!warning] Diagram Alert
> Flowchart illustrating a large apparently healthy population undergoing a rapid screening test, branching into screen-negatives (who undergo periodic re-screening) and screen-positives (who are referred for accurate diagnostic testing to confirm the disease and initiate treatment)

---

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
