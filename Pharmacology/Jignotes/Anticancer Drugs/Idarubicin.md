---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1287
---

# Idarubicin 

### Overview and Classification
Idarubicin is a potent anticancer agent belonging to the class of antitumor antibiotics and is specifically categorized as an anthracycline. It is a structural analogue of [[daunorubicin]]. 

> [!warning] Diagram Alert
> flowchart showing the structural relationship between daunorubicin and idarubicin and their primary sites of cellular action

### Mechanism of Action
Like other anthracyclines, the primary mechanism of action of idarubicin is largely similar to that of daunorubicin. It intercalates into the DNA structure, leading to the inhibition of [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]] within the cancer cells, eventually resulting in [[apoptosis]] or cell death. 

### Clinical Indications
*   **Primary Indication:** Idarubicin is primarily indicated for the treatment of acute myeloid leukaemia ([[Acute Myeloid Leukemia|AML]]). 
*   **Combination Therapy:** In the management of AML, it is generally utilized in combination regimens, most notably alongside [[cytarabine]].

### Dosage and Administration
*   **Route:** It must be administered via the intravenous route (IV).
*   **Standard Dosage:** The standard dose is 12 mg/m²/day. 
*   **Administration Protocol:** It is given by slow intravenous injection for 3 consecutive days.
*   **Brand Name:** An available commercial formulation is ZAVEDOS (5 mg/vial injection).

### Pharmacokinetics and Monitoring
Proper baseline assessment and continuous monitoring are vital due to the narrow therapeutic index and significant toxicity profile of anthracyclines.
*   **Dose Adjustment:** Dosage adjustments are mandatory in patients presenting with hepatic dysfunction.
*   **Monitoring Parameters:** 
    *   Complete blood count (CBC) to monitor for myelosuppression.
    *   [[Renal function tests]] and hepatic function tests.
    *   Cardiac function must be monitored utilizing an echocardiogram (ECHO) or a MUGA scan.

### Adverse Effects
The side effect profile of idarubicin is similar to that of daunorubicin and other anthracyclines, though it is reported to be less cardiotoxic than its parent compound. Major adverse effects include:
*   **Hematological:** Severe bone marrow depression.
*   **Gastrointestinal:** Nausea, vomiting, [[Epidemiology & control of acute diarrheal disease|diarrhea]], abdominal cramps, and stomatitis.
*   **Dermatological/Systemic:** [[Alopecia Areata|Alopecia]] (hair loss).
*   **Oncological Complications:** Tumor lysis syndrome.
*   **Cardiovascular:** Cardiotoxicity (though relatively lower than other agents in its class).

### Drug Interactions
Clinical caution is advised when co-administering idarubicin with the following medications:

| Drug | Interaction Note |
| :--- | :--- |
| **[[Phenytoin]]** | Notable drug interaction affecting systemic metabolism/efficacy. |
| **[[Trastuzumab]]** | Concurrent use significantly increases the risk of severe cardiotoxicity. |
| **[[Digoxin]]** | May alter the therapeutic levels or efficacy of digoxin. |

### Mnemonic
To easily remember the core features of **Idarubicin**, use the mnemonic **I-D-A-R**:
*   **I** - **I**ntravenous administration only.
*   **D** - **D**aunorubicin analogue.
*   **A** - **A**cute Myeloid Leukemia (AML) primary indication.
*   **R** - **R**educed cardiotoxicity compared to older anthracyclines.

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
