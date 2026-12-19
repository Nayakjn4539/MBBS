---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 84
---

# Pulmonary Embolism (Context Chapter Hemodynamic Disorders)


[[Pulmonary Embolism   (Concept chapter Lung)|Pulmonary embolism]] (PE) is defined as an occlusion of the pulmonary arterial tree by an embolus. It is the most common form of thromboembolic disease and is associated with high morbidity and mortality if left untreated. 

### Etiology and Origin
*   More than 95% of pulmonary emboli originate from a [[deep vein thrombosis]] (DVT) in the veins of the lower extremities.
*   Because they share the same origin, the risk factors for pulmonary embolism are identical to those for deep vein thrombosis.

**Risk Factors:**
Specific risk factors include prolonged immobility, surgery, malignancy, previous venous thromboembolism, trauma, obesity, old age, oral contraceptive use, myocardial infarction, stroke, and congestive cardiac failure.

> **Mnemonic for PE/DVT Risk Factors:** **STOP CHOC**
> *   **S**urgery / **S**troke
> *   **T**rauma
> *   **O**ld age / **O**besity
> *   **P**rolonged immobility
> *   **C**ongestive heart failure
> *   **H**istory of venous thromboembolism
> *   **O**ral contraceptives
> *   **C**ancer (Malignancy)

### Pathogenesis and Pathways
Fragmented thrombi from deep veins are carried through progressively larger veins and pass through the right side of the heart before slamming into the pulmonary arterial vasculature. 
*   Depending on the size of the embolus, it can occlude the main pulmonary artery, straddle the pulmonary artery bifurcation to form a saddle embolus, or pass further into smaller, branching arteries. 
*   Frequently, there are multiple emboli, which may occur sequentially or simultaneously as a shower of smaller emboli from a single large mass. 
*   A patient who has suffered one pulmonary embolism is at a high risk for developing more.
*   **Paradoxical Embolism:** Rarely, a venous embolus bypasses the lungs by traveling through a right-to-left shunt, such as an atrial septal defect or a [[patent foramen ovale]], and gains access to the systemic arterial circulation.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathway of a thrombus dislodging from lower limb deep veins, traveling through the inferior vena cava, into the right heart, and lodging in the pulmonary arterial tree

### Clinical Consequences
The functional and clinical consequences of a pulmonary embolism vary widely depending on the size of the lodged embolus and the underlying cardiovascular status of the patient.

| Embolus Size/Type | Clinical and Pathological Consequences |
| :--- | :--- |
| **Small Emboli** | Most cases (60-80%) are clinically silent. The emboli undergo resolution or organization and are cleared by the body's fibrinolytic activity. |
| **Medium Emboli** | Can cause pulmonary hemorrhage or pulmonary infarction. Infarction typically occurs only if the patient has pre-existing compromised circulation, such as [[Heart failure\|congestive heart failure]] or chronic lung disease. |
| **Massive Embolism** | Occurs when emboli obstruct 60% or more of the [[pulmonary circulation]]. Leads to [[sudden cardiac death]], cardiovascular collapse, or acute cor pulmonale (right-sided heart failure). Death is typically due to electromechanical dissociation. |
| **Chronic Multiple Emboli** | Reorganization of multiple small emboli over time can lead to [[pulmonary hypertension]], pulmonary arteriosclerosis, and chronic cor pulmonale. |

### Morphology of Pulmonary Infarcts
When a pulmonary embolism results in infarction, it demonstrates characteristic gross and microscopic features:
*   **Gross Appearance:** Pulmonary infarcts are classically wedge-shaped with their base on the pleura and the apex pointing toward the hilum. They are classified as a red infarct (hemorrhagic) because the spongy tissue of the lung allows blood to collect in the infarcted zone from the unobstructed parallel bronchial blood supply. The cut surface is dark purple, and the overlying pleura is usually covered by fibrinous pleuritis. Old, healed infarcts appear as retracted fibrous scars.
*   **Microscopic Appearance:** The characteristic histologic feature is ischemic coagulative necrosis of the alveolar walls. Initially, intense alveolar capillary congestion and neutrophilic infiltration are present, which are eventually replaced by hemosiderin, [[macrophages]], and granulation tissue.

### Diagnosis
Because clinical features like dyspnea, syncope, palpitations, hemoptysis, and pleuritic chest pain are non-specific, laboratory and radiological testing are essential.
*   **D-dimer Test:** Evaluates the presence of D-dimer (a cross-linked fibrin degradation product) in the peripheral blood. It is tested using latex agglutination or ELISA, and is highly sensitive for the exclusion of deep vein thrombosis and PE.
*   **Electrocardiography (ECG):** Used to detect right heart strain or other abnormalities.
*   **Radiology:** Computed tomographic pulmonary angiography is used for definitive imaging and diagnosis.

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
