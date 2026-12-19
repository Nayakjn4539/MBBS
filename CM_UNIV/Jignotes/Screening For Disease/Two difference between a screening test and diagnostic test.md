---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 115
---

# Two difference between a screening test and diagnostic test

### Differences Between Screening and Diagnostic Tests

Although the question asks for two differences, it is crucial for your exams to understand all the comparative parameters. Screening and diagnostic tests serve entirely distinct purposes in the spectrum of healthcare. 

| Feature | Screening Test | Diagnostic Test |
| :--- | :--- | :--- |
| **Target Population** | Done on *apparently healthy* or asymptomatic individuals. | Done on individuals with *indications, signs, or symptoms* of disease. |
| **Scale of Application** | Applied to *groups or large populations*. | Applied to *single patients/individuals*. |
| **Accuracy** | Relatively *less accurate* (higher chance of false results). | Highly *accurate* (used as the gold standard for confirmation). |
| **Cost & Time** | Relatively *cheaper* and *rapid*. | *Expensive* and *time-consuming*. |
| **Basis for Treatment** | *Cannot* be used as a definitive basis for treatment. | Serves as a *definitive basis* for initiating treatment. |
| **Initiative** | Initiative usually comes from the *investigator, health agency, or screening program*. | Initiative comes from the *patient* presenting with a complaint to the physician. |
| **Test Results & Criteria** | Based on *one criterion or cut-off* point; results are arbitrary and final for that specific testing step. | Based on the *evaluation of multiple symptoms, signs, and lab findings*; the diagnosis is modifiable in light of new evidence. |

**💡 Mnemonic to remember the differences:**
**I** **T**hink **A**ll **C**ats **T**alk **S**ecretly! 🐱🤫
*   **I** – **I**nitiative (Investigator vs. Patient)
*   **T** – **T**arget (Healthy vs. Sick)
*   **A** – **A**ccuracy (Less accurate vs. More accurate)
*   **C** – **C**ost & Time (Cheap/Fast vs. Expensive/Slow)
*   **T** – **T**reatment basis (No vs. Yes)
*   **S** – **S**cale (Groups vs. Individuals)

#### 🩺 Clinical Relevance
Understanding the distinction between these tests prevents the overburdening of the healthcare system. For instance, if an asymptomatic 45-year-old woman undergoes a routine mammogram, this is a **screening test**. If that mammogram highlights a suspicious lump, she is then referred for a breast biopsy. The biopsy is the **diagnostic test** because she now has a clear clinical indication (the lump), and the highly accurate biopsy result will dictate her definitive surgical or medical treatment. 

> [!warning] Diagram Alert
> A flowchart showing an apparently healthy population undergoing a Screening Test, branching into "Test Positive (Apparently Abnormal)" and "Test Negative (Apparently Normal)". The "Test Positive" branch leads to a Diagnostic Test to confirm the disease, which finally points to Therapeutic Intervention/Treatment.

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
