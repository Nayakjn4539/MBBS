---
status: pending
tags: []
subject: Biochemistry
topic: Biomarkers Of Cvd
up: 415
---

# Myoglobin

### Overview of Myoglobin
Myoglobin (Mb) is a low-molecular-weight, monomeric oxygen-binding hemoprotein found predominantly in skeletal muscle and [[cardiac muscle]]. Due to its small size and cytoplasmic location, it is released rapidly into the circulation following cellular injury. In the context of [[Cardiovascular Diseases|cardiovascular disease]] (CVD), serum myoglobin serves as one of the earliest available biomarkers for the detection of acute myocardial infarction (AMI).

> [!warning] Diagram Alert
> graph showing the temporal release pattern of cardiac biomarkers including myoglobin, CK-MB, and troponins after a myocardial infarction

### Kinetics of Myoglobin in Myocardial Infarction
When the myocardium is damaged during an ischemic event, myoglobin leaks into the bloodstream much faster than larger proteins. 

1. **Onset of Rise:** Levels rise above normal as early as **1 to 3 hours** post-infarction.
2. **Peak Activity:** Reaches its maximum serum concentration between **4 to 12 hours**.
3. **Return to Normal:** Rapidly cleared by the kidneys, returning to baseline within **12 to 24 hours**.

### Clinical Utility in Acute Coronary Syndrome

#### Advantages (The "Pros")
* **High Sensitivity for Early Detection:** Because it rises so quickly, it is highly sensitive in the very early hours (0 to 4 hours) of chest pain, a window during which creatine kinase-MB (CK-MB) and [[cardiac troponins]] (cTnT and cTnI) are often still within normal limits.
* **Excellent Negative Predictive Value:** A negative serum myoglobin value drawn during the early hours of a suspected myocardial infarction is highly useful to safely rule out an infarction.

#### Limitations (The "Cons")
* **Poor Specificity:** Myoglobin is not specific to cardiac tissue. It is heavily abundant in skeletal muscle and will rise significantly during non-cardiac conditions, including:
  * Crush injury or major trauma
  * [[Rhabdomyolysis]]
  * [[Muscular dystrophies]]
  * Excessive physical exercise
* **Short Diagnostic Window:** Because it is cleared rapidly, it holds no clinical diagnostic value if the patient presents >12–24 hours after the onset of symptoms.

### Excretion and Complications
Because it is a small molecular weight protein, myoglobin is freely filtered and excreted through the urine, a condition known as myoglobinuria. 
* **Clinical Presentation:** Can cause the urine to turn dark red or burgundy.
* **Renal Risk:** Massive release (e.g., from severe muscle crush injury) can precipitate in the renal tubules, leading to [[acute renal failure]] / [[acute kidney injury]].

### Comparison of Early Cardiac Biomarkers

| Biomarker | Initial Rise | Peak Level | Return to Normal | Cardiac Specificity |
| :--- | :--- | :--- | :--- | :--- |
| **Myoglobin** | 1 – 3 hours | 4 – 12 hours | 12 – 24 hours | Low |
| **Creatine Kinase-MB (CK-MB)** | 4 – 8 hours | 24 hours | 48 – 72 hours | High |
| **Cardiac Troponins (cTnI / cTnT)** | 4 – 8 hours | 24 – 36 hours | 5 – 10 days | Highest |

### Mnemonic for Myoglobin
Remember the **3 M's** of Myoglobin:
* **M**ighty fast (Rises first, peaking at 4-12 hours)
* **M**uscle-derived (Found in both heart and skeletal muscle)
* **M**isleading (High sensitivity but low specificity for the heart)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
