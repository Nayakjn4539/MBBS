---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 62
---

# Respiratory Acidosis

## Definition and Pathophysiology
**Respiratory acidosis** is an acid-base disorder characterized by an arterial pH of less than 7.35 and an elevated partial pressure of carbon dioxide (**PaCO2**) greater than 45 mm Hg. 
*   It occurs when **[[alveolar ventilation]]** falls or when carbon dioxide production increases, leading to the retention of CO2 in the blood. 
*   **PaCO2** is directly proportional to carbon dioxide production and inversely proportional to **alveolar ventilation**.
*   **Renal Compensation:** The kidneys attempt to compensate for respiratory acidosis by increasing **bicarbonate** (HCO3-) reabsorption and increasing the excretion of **[[Chemical acid-base buffer systems|hydrogen ions]]** (predominantly as **ammonium**). This compensatory process begins in 6 to 12 hours but takes 3 to 5 days to reach maximal compensation.

## Causes of Respiratory Acidosis
The etiologies can be broadly classified based on the underlying physiological failure. 

### Decrease in Alveolar Ventilation
*   **Central Nervous System (CNS) depression**: **[[Acute Bacterial Meningitis|Meningitis]]**, **head injury**, and **medications** (e.g., sedatives, narcotics).
*   **Peripheral nervous system/Neuromuscular disorders**: **Guillain-BarrÃ© syndrome** (GBS), **diaphragmatic paralysis**, *[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]**, **[[spinal muscular atrophy]]** (SMA), and progressive **neuromuscular disease**.
*   **Pulmonary and airway diseases**: **[[Pneumonia]]**, **[[pneumothorax]]**, **[[acute respiratory distress syndrome]]** (ARDS), **bronchopulmonary dysplasia** (BPD), **aspiration**, **laryngospasm**, and other acute or chronic parenchymal lung diseases.
*   **Thoracic/Chest wall causes**: Worsening **[[Marfan Syndrome|scoliosis]]** (leading to **restrictive lung disease**).

### High Carbon Dioxide Production
These conditions cause excessive CO2 production combined with an inability to sufficiently increase minute ventilation:
*   Extensive **burn injury**
*   **[[Malignant hyperthermia]]**
*   **[[Fever]]**

> **Mnemonic for Causes of Respiratory Acidosis: "CO2 RETAIN"**
> **C** - **CNS depression** (Head injury, Meningitis, Drugs)
> **O** - **Obstruction of airways** (Laryngospasm, Bronchopulmonary dysplasia)
> **2** - **2 much CO2 production** (Burns, Malignant hyperthermia, Fever)
> **R** - **Restrictive lung disease** (Scoliosis)
> **E** - **Endocrine** (Hypothyroidism)
> **T** - **Trauma** (Pneumothorax)
> **A** - **[[Respiratory distress syndrome|ARDS]]** / **Aspiration**
> **I** - **Infections** (Pneumonia)
> **N** - **Neuromuscular disorders** (GBS, SMA, Diaphragmatic paralysis)

## Clinical Features
The clinical presentation depends largely on the severity of the hypercapnia and the underlying disease:
*   **Respiratory signs**: Patients frequently demonstrate **air-hunger** with retractions and use of accessory muscles of respiration.
*   **Neurologic signs**: Symptoms include **anxiety**, **disorientation**, **confusion**, and **lethargy**. At higher **pCO2** levels, patients may develop **tremors**, **somnolence**, or **[[coma]]**. Notably, these hypercapnic neurologic changes are reversible with no residual effects once corrected.
*   **Cardiovascular signs**: **[[Tachycardia]]** and bounding **arterial pulses** are common. In severe cases, profound **[[Postural Hypotension|hypotension]]** may occur.

> [!warning] Diagram Alert
> Flowchart illustrating the physiological progression from decreased alveolar ventilation to hypercapnia, clinical symptoms, and subsequent renal compensation mechanisms

## Diagnosis
*   **Arterial Blood Gas (ABG)**: Shows a pH < 7.35 and a **PaCO2** > 45 mm Hg.
*   **Metabolic Compensation**: In chronic respiratory acidosis, the kidneys increase the plasma **bicarbonate concentration** by approximately 3.5 to 4 mEq/L for every 10 mm Hg increase in CO2.

## Treatment
*   **Target the Underlying Cause**: The primary goal of therapy is to correct or compensate for the specific pathologic process causing the respiratory failure.
*   **Ventilatory Support**: **Mechanical ventilation** or **assisted ventilation** is required in many cases to improve gas exchange and wash out retained CO2.
*   **Avoid Missed Diagnoses**: Failure to consider a mixed acid-base disorder can lead to missed specific therapies.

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
