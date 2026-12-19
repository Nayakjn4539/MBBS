---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 833
---

# Bisacodyl

### Drug Classification and Overview
**Bisacodyl** is a widely used **stimulant laxative** (also known as an **irritant laxative**) that belongs to the class of **diphenylmethane derivatives**. It is primarily utilized for the short-term relief of **[[constipation]]** and for rapid bowel evacuation prior to medical procedures. 

### Mechanism of Action
*   **Prodrug Activation**: Bisacodyl is administered as an inactive compound that requires hydrolysis by **endogenous esterases** in the bowel to be converted into its active form.
*   **Direct Stimulation**: The active drug acts directly on **[[Absorption of Carbohydrates|enterocytes]]**, **enteric neurons**, and **gastrointestinal smooth muscle**.
*   **Inflammatory Response**: It induces a localized, low-grade **[[inflammation]]** in the **small bowel** and **colon**, which promotes the accumulation of water and **[[Normal maintenance fluid and electrolyte requirements|electrolytes]]** within the intestinal lumen and heavily stimulates **intestinal motility** (peristalsis).

> [!warning] Diagram Alert
> flowchart illustrating the activation of bisacodyl by endogenous esterases and its downstream effect on enterocytes and enteric neurons leading to increased peristalsis and fluid secretion

### Pharmacokinetics (ADME)
The pharmacokinetic profile of bisacodyl dictates its varied onset times based on the route of administration:

*   **Absorption**: Systemic absorption is very minimal. Only about 5% of the administered dose is absorbed into the systemic circulation.
*   **Metabolism**: The tiny fraction that is absorbed undergoes hepatic metabolism to form a **glucuronide conjugate**.
*   **Excretion**: The vast majority (95%) of the drug remains in the gastrointestinal tract and is excreted directly in the **stool**. The absorbed 5% is excreted in the **urine**. 

### Routes of Administration & Onset of Action
| Route of Administration | Formulation Type | Typical Onset of Action |
| :--- | :--- | :--- |
| **Oral** | **Enteric-coated tablets** | 6 to 10 hours |
| **Rectal** | **Suppositories** | 15 to 60 minutes |

### Clinical Indications
1.  **Functional and Chronic Constipation**: Used as a second-line treatment when **osmotic laxatives** or **bulk-forming agents** fail.
2.  **Bowel Cleansing**: Used for rapid and complete bowel evacuation prior to a **colonoscopy**, **sigmoidoscopy**, or specific **radiological examinations**.
3.  **Bedridden Patients**: To treat sluggish bowel movements in immobilized patients (e.g., post-myocardial infarction, stroke, or post-operative care).

### Dosage Guidelines
*   **Adults**: The usual oral daily dose is 10 mg (titrated up to a maximum of 30 mg) or a 10 mg rectal suppository.
*   **Pediatrics (6 to 12 years)**: The usual oral dose is 5 to 10 mg daily. 
*   *Note*: Oral tablets should generally be swallowed whole and not crushed or chewed to preserve the enteric coating, which prevents premature activation and gastric irritation.

### Adverse Effects & Toxicity
While effective for short-term use, bisacodyl carries significant risks if abused or used chronically:
*   **Catharsis**: Excessive bowel evacuation leading to severe diarrhea.
*   **Fluid and Electrolyte Deficits**: Can lead to significant dehydration and **[[hypokalemia]]**. If volume depletion is prominent, it may trigger **secondary aldosteronism**.
*   **Mucosal Damage**: Can directly damage the intestinal lining and cause **colonic ischemia**.
*   **Atonic Colon** ("Cathartic Colon"): Prolonged use can damage the **myenteric plexus**, leading to a nonfunctioning, dilated colon that requires laxatives to function.

### Contraindications & Precautions
*   **Time Limit**: Bisacodyl should *not* be used for more than 10 consecutive days to prevent laxative dependence and atonic colon.
*   **Undiagnosed Abdominal Pain**: Contraindicated in patients with symptoms of **appendicitis**, **[[Intestinal Obstruction in neonate|intestinal obstruction]]**, or acute **[[inflammatory bowel disease]]**.

### Mnemonic
To easily recall the key pharmacological profile of Bisacodyl, remember **B-I-S-A-C-O-D-Y-L**:

*   **B** - **B**owel cleansing (prep for colonoscopy)
*   **I** - **I**rritant/stimulant laxative
*   **S** - **S**uppository works fast (15-60 mins)
*   **A** - **A**tonic colon risk (if used > 10 days)
*   **C** - **C**olonic ischemia risk
*   **O** - **O**ral route takes 6-10 hours
*   **D** - **D**epletes fluids & electrolytes
*   **Y** - **Y**ields low-grade inflammation to act
*   **L** - **L**imited systemic absorption (only 5%)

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
