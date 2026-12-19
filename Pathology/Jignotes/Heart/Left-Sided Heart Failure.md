---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 391
---

# Left-Sided Heart Failure

**Definition**
Left-Sided Heart Failure is a pathophysiological state where the left side of the heart fails to pump blood adequately, leading to an imbalance between myocardial blood supply and metabolic tissue demand. It is characterized primarily by decreased forward perfusion (reduced [[Cardiac Output]]) and backward accumulation of fluid (producing Pulmonary Congestion and Pulmonary Edema).

**Etiology (Causes)**
*Mnemonic to remember the major causes: **I HAM V***
*   **I** - [[Atherosclerosis|Ischaemic Heart Disease]] (e.g., Myocardial Infarction)
*   **H** - [[Systemic Hypertension]]
*   **A** - [[Aortic Valve Disease]] (Aortic Stenosis or Aortic Regurgitation)
*   **M** - [[Myocardial Diseases]] (e.g., [[Dilated Cardiomyopathy]], [[Restrictive Cardiomyopathy]], [[Myocarditis]])
*   **V** - [[Mitral Valve Disease]] (Mitral Stenosis or Mitral Regurgitation)

> [!warning] Diagram Alert
> flowchart showing the causes of left-sided heart failure leading to decreased cardiac output and pulmonary congestion

**Pathogenesis**
The pathophysiology of Left-Sided Heart Failure is broadly divided into two interrelated mechanisms:
1.  **Forward Failure**: Decreased Cardiac Output leads to systemic hypoperfusion. This causes diminished oxygenation to vital organs, specifically the brain, kidneys, and skeletal muscles.
2.  **Backward Failure**: Failure of the Left Ventricle to empty completely leads to increased left ventricular end-diastolic pressure. This pressure is transmitted backwards to the Left Atrium and the pulmonary venous circulation, resulting in severe Pulmonary Congestion and Pulmonary Edema.

**Morphological Features**

**1. The Heart**
*   **Gross Features**:
    *   The Left Ventricle is usually hypertrophied and often dilated, sometimes massively.
    *   Secondary dilation of the Left Atrium occurs due to left ventricular diastolic dysfunction or volume overload (as seen in mitral valve incompetence).
    *   Atrial dilation increases the risk of [[Atrial Fibrillation]], which causes blood stasis in the atrial appendage, significantly predisposing the patient to the formation of a Mural Thrombus.
*   **Microscopic Features**:
    *   The changes are largely nonspecific.
    *   Variable degrees of Myocyte Hypertrophy.
    *   Interstitial Fibrosis.

**2. The Lungs**
*   **Gross Features**:
    *   Lungs become heavy, wet, and boggy due to Pulmonary Edema.
*   **Microscopic Features**:
    *   Presence of perivascular and interstitial edema.
    *   Progressive edematous widening of the Alveolar Septa.
    *   Accumulation of edema fluid in the Alveolar Spaces.
    *   **Heart Failure Cells**: The high hydrostatic pressure in congested capillaries causes them to rupture, leading to intra-alveolar microhemorrhages. Alveolar macrophages phagocytose the extravasated red blood cells and convert the iron into hemosiderin. These distinctive Hemosiderin-Laden Macrophages are referred to as Heart Failure Cells.

**Clinical Features and Systemic Organ Effects**

| Organ System | Pathophysiological Consequence | Clinical Manifestations |
| :--- | :--- | :--- |
| **Lungs** | Pulmonary Congestion and Pulmonary Edema | **Dyspnoea** (shortness of breath on exertion), **Orthopnoea** (difficulty breathing when lying flat), **Paroxysmal Nocturnal Dyspnoea** (sudden severe dyspnea at night due to increased venous return when supine), and inspiratory crackles on auscultation. |
| **Kidneys** | Decreased cardiac output leads to diminished renal perfusion, which triggers the activation of the **[[Renin-Angiotensin-Aldosterone System]]**. This causes renal retention of sodium and water, expanding the intravascular volume and exacerbating the Pulmonary Edema. Severe hypoperfusion can cause ischemic [[Acute kidney Injury\|Acute Tubular Necrosis]]. | Pre-renal azotemia, oliguria, and fluid retention. |
| **Brain** | Cerebral hypoxia | **Hypoxic Encephalopathy** leading to irritability, restlessness, loss of attention span, and stupor or coma in severe cases. |
| **Skeletal Muscle** | Systemic hypoperfusion and diminished oxygenation | Muscular weakness and severe fatigue. |

**Major Complications**
*   **[[Right-Sided Heart Failure]]**: Prolonged Left-Sided Heart Failure is the most common cause of Right-Sided Heart Failure due to the continuous strain on the right ventricle to pump blood against high pulmonary vascular resistance.
*   **Thromboembolism**: The formation of a Mural Thrombus in the dilated left atrium can lead to systemic emboli, frequently traveling to the brain and causing a Cerebral Infarction (stroke).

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
