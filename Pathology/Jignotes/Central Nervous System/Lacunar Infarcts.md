---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1038
---

# Lacunar Infarcts

### Definition and Etiopathogenesis
* Lacunar infarcts are small cavitary infarcts found within the deep structures of the brain.
* They are commonly encountered as a direct complication of [[systemic hypertension]]. 
* The underlying vascular pathology driving this condition is hyaline arteriolosclerosis. 

### Affected Vessels and Morphology
* **Vessels Involved:** This form of [[Focal Cerebral Ischemia|ischemic stroke]] most commonly involves the lenticulostriate vessels, which are small, deep penetrating arteries.
* **Pathologic Appearance:** Following the initial ischemic event, the affected neural tissue undergoes liquefactive necrosis. 
* Over a period of 3 to 4 months, the necrotic material is cleared, leaving behind an old cystic infarct (a small cavity or "lacuna"). 
* These small cystic areas of infarction are often traversed by small blood vessels and demonstrate a rim of peripheral fibrillary gliosis.

> [!warning] Diagram Alert
> Cross-section of the brain illustrating the lenticulostriate vessels branching into the deep brain structures, highlighting small cystic areas of infarction (lacunae) with surrounding gliosis

### Clinical Syndromes
Depending on the specific anatomical location of the [[infarction]], distinct and predictable clinical syndromes arise:

| Anatomical Location of Infarct | Associated Clinical Syndrome |
| :--- | :--- |
| **Internal capsule** | **Pure motor stroke** |
| **[[Thalamus]]** | **Pure sensory stroke** |

> **Mnemonic to remember lacunar clinical syndromes:**
> Think of **MC** **ST**udies!
> * **M**otor = **C**apsule (internal capsule)
> * **S**ensory = **T**halamus (thalamus)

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
