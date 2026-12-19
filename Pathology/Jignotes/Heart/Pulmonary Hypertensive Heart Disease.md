---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 413
---

# Pulmonary Hypertensive Heart Disease

### Definition and Overview
Pulmonary hypertensive heart disease, commonly referred to as cor pulmonale, is a pathophysiological condition defined by right-sided heart disease resulting directly from [[pulmonary hypertension]]. It typically manifests as right ventricular hypertrophy, right ventricular dilatation, and eventually progresses to overt right heart failure.

### Etiology and Pathogenesis
The primary driving force behind cor pulmonale is elevated pressure within the pulmonary circuit (characterized by a mean arterial pressure greater than 25 mm Hg, compared to a normal baseline of 10 mm Hg). 

The underlying mechanisms and causes include:
*   **Primary Pulmonary Vascular Disease:** Long-standing pulmonary hypertension is characterized by [[atherosclerosis]] of the pulmonary trunk, smooth muscle hypertrophy of the pulmonary arteries, intimal fibrosis, and the development of severe plexiform lesions.
*   **Lung Parenchymal Diseases:** Severe chronic respiratory conditions lead to increased vascular resistance. Examples include [[emphysema]] (where cor pulmonale frequently occurs as a terminal event in patients known as "pink puffers"), and various chronic interstitial lung diseases that result in progressive pulmonary fibrosis.
*   **Parasitic Infections:** [[Schistosomiasis]] can trigger the condition when Schistosome eggs are diverted to the lungs via portal collaterals. This produces a granulomatous pulmonary arteritis with intimal hyperplasia and progressive arterial obstruction, ultimately leading to cor pulmonale.

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis from chronic lung disease and pulmonary vascular resistance to pulmonary hypertension, leading to right ventricular pressure overload and culminating in cor pulmonale

### Morphologic Features
The structural and pathological changes in the heart depend heavily on whether the onset of the condition is acute or chronic:

**Acute Cor Pulmonale**
*   Characteristically presents with an acute, ovoid dilatation of the right ventricle.
*   Occasionally involves dilatation of the right atrium.

**Chronic Cor Pulmonale**
*   Marked right ventricular hypertrophy is the defining hallmark. The right ventricular wall thickens significantly from a normal measurement of 3 to 5 mm up to 10 mm or more.
*   Concomitant dilatation of the right ventricle is frequently present alongside the hypertrophy.
*   The internal ventricular surface shows markedly hypertrophied trabeculae carneae.
*   The massive enlargement and pressure of the right ventricle can physically distort the shape and configuration of the adjacent left ventricle.

### Clinical Features
Patients generally present with symptoms reflecting both the underlying pulmonary resistance and the subsequent failing of the right heart:
*   **Respiratory Symptoms:** Severe exertional [[Common Respiratory symptoms#Dyspnea|dyspnea]] (which is notably *not* relieved by sitting up) and a dry cough.
*   **Chest Pain:** Arises secondary to the extreme dilatation of the root of the pulmonary artery.
*   **Cyanosis:** Patients frequently exhibit exercise-induced peripheral cyanosis.
*   **Signs of Right Heart Failure:** As the right ventricle decompensates, patients develop peripheral oedema, raised jugular venous pressure, and tender [[Chronic Liver Disease|hepatomegaly]].
*   **Cardiac Signs:** Clinical examination reveals overall cardiac enlargement, a right ventricular third heart sound, and a [[Heart Sounds#Gallop Rhythm|gallop rhythm]].

**Mnemonic for Clinical Signs of Cor Pulmonale:** 
To easily remember the signs of overt right heart failure, use the mnemonic **"C-H-E-S-T"**:
*   **C**yanosis (peripheral, exercise-induced)
*   **H**epatomegaly (tender, due to congestion)
*   **E**dema (peripheral)
*   **S**ounds (right ventricular third heart sound, gallop rhythm)
*   **T**hickened neck veins (Raised jugular venous pressure)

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
