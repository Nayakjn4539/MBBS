---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 407
---

### Infarct Modification by Reperfusion

The modification of a [[Myocardial Infarction)|myocardial infarction]] through the restoration of blood flow is a critical therapeutic concept in cardiology and cardiovascular pathology. Reperfusion can be achieved via therapeutic interventions such as thrombolysis or percutaneous coronary intervention (e.g., stenting). 

#### Pathophysiology and Clinical Goal
*   **Salvage of Ischemic Tissue:** The primary goal of intervention is to salvage the ischemic myocardium at risk of death. 
*   **Time Dependency:** The benefits of reperfusion are highly time-dependent. They are greatest when achieved early, before the tissue transitions from the reversible phase to the irreversible phase of myocardial injury. These benefits are progressively lost when the restoration of blood flow is delayed.
*   **Reperfusion-Related Injury:** While restoring flow is necessary to salvage tissue, it paradoxically has the potential to induce additional reperfusion-related injury to the heart muscle.

> [!warning] Diagram Alert
> flowchart showing the sequence of myocardial ischemia, timely reperfusion, and the resulting morphologic changes like hemorrhage and contraction band necrosis

#### Morphologic Changes in Reperfused Infarcts
When blood flow is reintroduced to an infarcted area, the macroscopic and microscopic appearance of the myocardium is uniquely altered. 

**1. Gross Morphology (Macroscopic)**
*   **Hemorrhagic Infarction:** A reperfused infarct typically presents as a densely hemorrhagic infarct. 
*   *Mechanism:* During the period of [[Acute Limb ischemia|ischemia]], the vascular endothelium undergoes significant ischemic damage. When arterial blood flow is finally reestablished to the site of previous arterial occlusion and [[Tissue Necrosis\|necrosis]], the damaged, leaky blood vessels allow red blood cells to rapidly extravasate into the myocardial interstitium. 

**2. Histopathology (Microscopic)**
*   **Contraction Band Necrosis:** This is the microscopic hallmark of a reperfused myocardial infarct. 
*   *Appearance:* It is characterized by intensely eosinophilic, dark transverse bands spanning across the necrotic myofibers. 
*   *Mechanism:* When perfusion is restored, the renewed blood supply delivers a massive influx of calcium into the dying cells. This flood of calcium triggers hypercontraction of the sarcomeres, causing them to clump together into visible contraction bands. 

#### Laboratory and Biochemical Changes
The restoration of blood flow also significantly alters the kinetics of serum cardiac biomarkers.
*   **The Washout Effect:** With successful reperfusion, the serum levels of [[cardiac troponins]] (such as cardiac troponin T and cardiac troponin I) may rise higher and peak earlier than they would in a non-reperfused infarct. 
*   *Mechanism:* This accelerated peak is due to the more rapid "washout" of the biomarkers from the necrotic tissue directly into the systemic circulation upon the return of blood flow. 

---

**Mnemonic to remember the key features of Reperfusion:**
Think of the acronym **W H C R** (When Heart Cells Reperfuse):
*   **W**ashout effect (Early and higher peak of troponins)
*   **H**emorrhagic infarct (Leaky endothelium allows blood extravasation)
*   **C**ontraction bands (Hypercontracted sarcomeres due to calcium influx)
*   **R**eperfusion injury (Paradoxical tissue damage)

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
