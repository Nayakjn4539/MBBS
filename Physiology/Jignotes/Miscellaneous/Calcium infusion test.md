---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1526
---

### Calcium Infusion Test

**Overview and Purpose**
The calcium infusion test is a specialized diagnostic provocation test utilized primarily to differentiate between general hypergastrinemia and pathological gastric acid hypersecretion. It is specifically used as a confirmatory test for the diagnosis of [[Zollinger-Ellison syndrome]] [i]. 

**Test Procedure**
*   **Administration:** [[Calcium]] is administered via an intravenous (IV) infusion [i].
*   **Dosage:** The infusion is given at a specific dose of **5 mg/kg body weight per hour** [i].
*   **Duration:** The test is carried out continuously over a period of **3 hours** [i].

**Diagnostic Interpretation**
*   **Diagnostic Threshold:** A rise in serum gastrin levels by **more than 50% of the basal value** following the infusion [i].
*   **Clinical Significance:** Meeting or exceeding this threshold is considered diagnostic for a gastrinoma (the tumor responsible for Zollinger-Ellison syndrome) [i].

---

### Clinical Context: Zollinger-Ellison Syndrome

To understand the application of the calcium infusion test, it is critical to understand the underlying disease it aims to diagnose:

*   **Pathology:** Zollinger-Ellison syndrome is caused by a gastrinoma, which is a non-α, non-β gastrin-secreting tumor most commonly located in the [[pancreas]] [i, ii]. 
*   **Pathophysiology:** The tumor produces massive amounts of [[gastrin]] autonomously, escaping normal negative feedback mechanisms. This leads to severe and chronic hypergastrinemia [i]. 
*   **Clinical Manifestations:** The continuous overstimulation of [[parietal cells]] to secrete [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] results in severe, refractory [[peptic ulcer disease]], abdominal pain, diarrhea, and gastroesophageal reflux [i].

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of the calcium infusion test and the diagnostic threshold for Zollinger-Ellison syndrome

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
