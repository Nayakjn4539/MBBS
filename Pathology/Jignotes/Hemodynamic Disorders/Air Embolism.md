---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 87
---
# Air Embolism

**Definition**
An air embolism (or gas embolism) occurs when air or gas is introduced into the venous or arterial circulation, creating a physical mass that obstructs vascular flow. 

> [!warning] Diagram Alert
> Flowchart showing the entry of air into the venous circulation, transport to the right heart, and subsequent frothing and obstruction of the pulmonary outflow tract

#### Etiology and Common Causes
The entry of air into the circulation requires a portal of entry and a pressure gradient drawing air into the vessels. The causes are broadly divided into traumatic and iatrogenic categories:

*   **Traumatic Causes:**
    *   Penetrating neck wounds (involving the jugular veins).
    *   Blunt or penetrating chest wall injury.
*   **Iatrogenic/Surgical Causes:**
    *   **Venous:** Head and neck operations, obstetrical trauma, laparoscopic procedures, and hemodialysis.
    *   **Arterial:** Cardiothoracic surgery (e.g., coronary artery bypass), angiography, and neurosurgery performed in the "sitting position".
    *   [[Thoracocentesis]] (pleural fluid aspiration).

*Mnemonic for Causes of Air Embolism:* **AIR** 
*   **A**ccess lines (IVs, hemodialysis) & **A**ngiography
*   **I**njuries (Neck/Chest trauma)
*   **R**espiratory & **R**eproductive procedures (Thoracentesis, obstetric trauma)

#### Pathogenesis and Pathophysiology
The clinical severity of an air embolism depends on the volume of air, the rate of entry, and the general condition of the patient. 

1.  **Volume Threshold:** In severely ill patients, as little as 40 mL of air can result in serious, life-threatening consequences.
2.  **Mechanical Obstruction:** Air enters the venous circulation and travels to the right heart. The churning action of the right ventricle mixes the air and blood into a compressible **froth or foam**.
3.  **Vascular Occlusion:** This frothy mixture becomes entrapped in the pulmonary arterial trunk and pulmonary arterioles, causing widespread vascular occlusion. 
4.  **Outcome:** The mechanical block prevents adequate blood flow to the lungs, leading to severe hypoxia, right ventricular failure, and potentially [[sudden death]].

#### Special Variant: Decompression Sickness (Caisson Disease)
[[Decompression sickness]] is a specialized form of gas embolism traditionally seen in deep-sea divers and underwater construction workers. 

**Pathogenesis:**
*   At high atmospheric pressures (deep underwater), large amounts of nitrogen gas dissolve into the blood and tissues.
*   If the ascent (decompression) is too rapid, the dissolved nitrogen gas precipitates out of the blood and tissues, forming circulating gas bubbles.

| Clinical Form | Key Pathological Features | Clinical Manifestations |
| :--- | :--- | :--- |
| **Acute Decompression Sickness** | Nitrogen gas bubbles obstruct small vessels and capillaries, causing localized tissue hypoxia. | **"The bends"**: Severe joint and muscle pain.<br>**"The chokes"**: Respiratory distress, pulmonary edema, and hemorrhage. |
| **Chronic Decompression Sickness ([[Decompression Sickness\|Caisson disease]])** | Foci of ischaemic necrosis throughout the body, particularly affecting the skeletal system. | [[Avascular necrosis]] of bones (e.g., head of femur, tibia, humerus). |

#### Autopsy and Post-Mortem Diagnosis
Diagnosing a fatal pulmonary air embolism requires specific autopsy techniques, as standard dissection can introduce artifactual air into the vessels.
*   **Procedure:** If an air embolism is suspected, the prosector must open the [[heart]] and pulmonary artery *in situ* under water.
*   **Positive Finding:** The escape of gas bubbles (froth or foam) formed by the mixture of air and blood confirms the presence of an air embolism.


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
