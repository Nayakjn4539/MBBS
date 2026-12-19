---
status: pending
tags: []
subject: Anesthesia
topic: General Anesthesia
up: 98
---

# Propofol Infusion Syndrome

# Propofol Infusion Syndrome (PRIS)

**Propofol Infusion Syndrome (PRIS)** is a rare, life-threatening, and potentially lethal complication associated with the prolonged, high-dose intravenous administration of propofol. Due to a severe mortality rate that can reach as high as 80%, early recognition, strict prevention protocols, and immediate intervention are absolutely critical for patient survival. 

### Pathophysiology 
To understand the clinical signs of PRIS, you must first understand the cellular destruction occurring behind the scenes. 
*   **Mitochondrial Dysfunction:** The primary mechanism of PRIS involves the failure of free fatty acid metabolism and direct interference with the mitochondrial respiratory chain. 
*   **Energy Supply-Demand Mismatch:** Because propofol impairs the cell's ability to utilize free fatty acids for energy, tissues with high metabolic demands (specifically cardiac and skeletal muscles) suffer from severe energy depletion, leading to widespread cellular necrosis. 
*   **Cellular Rupture:** As myocytes break down and rupture, they release massive amounts of intracellular contents (potassium and myoglobin) into the systemic circulation, driving the classic laboratory derangements seen in this syndrome.

### Risk Factors and Predisposing Conditions
PRIS does not typically occur during routine, short-duration operative anesthesia. It is strongly associated with specific dosing thresholds and patient populations:
*   **High Dosage:** Infusion rates exceeding **4 to 5 mg/kg/hr**.
*   **Prolonged Duration:** Continuous infusions lasting **longer than 48 hours**, though abnormal ECG changes and symptoms can occasionally present after >20 hours of high-dose administration.
*   **Pediatric Patients:** Critically ill children in the intensive care unit (ICU) are overwhelmingly the most susceptible demographic, making prolonged propofol sedation entirely contraindicated in this group.
*   **Adult Neurosurgical Patients:** Young adults undergoing treatment for severe head injuries or intracranial pathologies.
*   **Co-administered ICU Medications:** Concurrent administration of potent vasopressors or glucocorticoids heavily predisposes critically ill patients to PRIS.

### Clinical Presentation and Diagnosis
The presentation of PRIS is a rapidly cascading sequence of multiorgan failure. **Abnormal lipemia** (hypertriglyceridemia) is frequently the very first clinical feature or warning sign to appear. **Unexpected arrhythmias** or sudden electrocardiogram (ECG) changes in a previously stable patient should immediately raise clinical suspicion.

**Exam-Ready Mnemonic: L-A-R-C-H**
To easily recall the classic features of PRIS on exams and during clinical rounds, use the mnemonic **L-A-R-C-H**:
*   **L** – **Lipemia** (abnormal lipid accumulation) & **Lactic Acidosis** (severe metabolic acidosis).
*   **A** – **Arrhythmias** (right bundle branch block [RBBB], leading to refractory bradycardia and asystole).
*   **R** – **Rhabdomyolysis** (massive skeletal muscle breakdown).
*   **C** – **Cardiac Failure** (cardiomyopathy and severe hemodynamic instability).
*   **H** – **Hyperkalemia** & **Hepatomegaly** (fatty liver infiltration).

### Clinicopathological Correlation

| Organ System | Clinical/Laboratory Manifestation | Pathophysiological Basis |
|---|---|---|
| **Cardiovascular** | Refractory bradycardia <br> Right Bundle Branch Block (RBBB) <br> Cardiomyopathy / Heart Failure <br> Asystole | Direct myocardial depression and catastrophic energy failure in cardiac myocytes. |
| **Musculoskeletal** | Rhabdomyolysis <br> Skeletal myopathy | Severe necrosis of skeletal muscle fibers resulting from mitochondrial dysfunction and lipid accumulation. |
| **Metabolic & Renal** | Severe Lactic Acidosis <br> Hyperkalemia <br> Renal Failure | Systemic cellular hypoxia/ischemia. <br> Massive release of intracellular potassium and myoglobin secondary to muscle cell death. |
| **Hepatic & Systemic** | Hepatomegaly <br> Abnormal Lipemia (Hypertriglyceridemia) | Failure of free fatty acid metabolism causing lipids to accumulate heavily in the bloodstream and infiltrate liver tissues. |

### Prevention and Management
Because PRIS is largely refractory to standard resuscitative measures once established, *prevention is the ultimate cure*.

1.  **Strict Avoidance:** Avoid prolonged propofol infusions (> 48 hours) and strictly limit infusion rates to less than 4 mg/kg/hr for ICU sedation. 
2.  **Utilize Alternatives:** For patients requiring long-term sedation, utilize alternative agents such as **dexmedetomidine** to avoid the risk of PRIS entirely.
3.  **Vigilant Monitoring:** Continuously monitor the ECG for early signs like RBBB or unexplained bradycardia. Routinely check serum triglycerides, arterial blood gases (for metabolic acidosis), potassium, and creatine kinase (CK) levels during prolonged propofol infusions.
4.  **Immediate Discontinuation:** At the very first sign or suspicion of PRIS (e.g., unexpected lipemia, unexplained acidosis, or new-onset arrhythmias), **stop the propofol infusion immediately**.
5.  **Aggressive Supportive Care:** While there is no specific antidote, immediately treat hyperkalemia, correct the metabolic acidosis, and provide advanced mechanical cardiovascular support (pacing or ECMO) for refractory bradycardia and cardiogenic shock.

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
