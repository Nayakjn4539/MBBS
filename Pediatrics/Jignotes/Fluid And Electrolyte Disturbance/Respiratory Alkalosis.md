---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 63
---

# Respiratory Alkalosis

### **Definition and Pathophysiology**
Respiratory alkalosis is a primary acid-base disorder characterized by a [[Acid Base Equillibrium|blood pH]] greater than 7.45 (alkalemia) and a primary decrease in the partial pressure of carbon dioxide (pCO2). 

*   **Mechanism**: It occurs as a direct consequence of hyperventilation, which leads to excessive carbon dioxide washout from the lungs. 
*   **Compensation**: In the acute phase, the condition is titrated by intracellular buffers. Over several hours to days, the kidneys provide secondary compensation by suppressing acid excretion and decreasing the reabsorption of plasma bicarbonate (HCO3), thereby lowering serum bicarbonate levels to help normalize the pH. 
*   **Effect on Calcium**: Alkalosis promotes the binding of [[calcium]] to [[Albumin|serum albumin]]. This shift reduces the fraction of active ionized calcium in the blood, leading to signs of [[hypocalcemia]] despite normal total body calcium.

> [!warning] Diagram Alert
> flowchart illustrating the diagnostic algorithm and renal compensatory mechanisms for respiratory alkalosis

### **Etiology**
The causes of respiratory alkalosis can be broadly divided into conditions driving a hypoxic state, intrinsic pulmonary issues, central nervous system triggers, and pharmacological factors.

**Table 1: Causes of Respiratory Alkalosis**
| Category | Specific Causes and Examples |
| :--- | :--- |
| **Hypoxia and Hypoxemia** | High altitude, low fraction of inspired oxygen, [[Definition and Classification of Anemia\|anemia]], severe [[Postural Hypotension\|hypotension]], and tissue hypoxia. |
| **Pulmonary Disorders** | [[Pneumonia]], [[Hemodynamic Pulmonary Edema\|pulmonary edema]], [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]], interstitial lung disease, [[bronchial asthma]], [[pneumothorax]], and airway obstruction. |
| **Mechanical Ventilation** | Overventilation in an intubated patient (e.g., ventilatory rate or tidal volume set too high). |
| **CNS and Extrapulmonary** | Stress, pain, fear, and psychogenic hyperventilation. Neurologic diseases including [[Stroke and Rheumatic Heart Disease\|stroke]], [[Rabies\|encephalitis]], meningitis, head trauma, and brain tumor. Systemic issues like sepsis, [[hyperthermia]] (high fever), and hepatic encephalopathy. |
| **Medications and Toxins** | Early [[Salicylate poisoning and Management#Salicylate Poisoning\|salicylate poisoning]] (directly stimulates the respiratory center), [[catecholamines]], [[progesterone]], [[methylxanthines]], doxapram, and [[nicotine]]. |

*Mnemonic to remember common causes of Respiratory Alkalosis: **CHAMPS***
*   **C** - CNS stimulation (fever, fear, trauma, encephalitis)
*   **H** - Hypoxemia / High altitude
*   **A** - [[Asthma]] / Anxiety (psychogenic)
*   **M** - Mechanical ventilation (overventilation)
*   **P** - Pneumonia / Pulmonary edema
*   **S** - [[Aspirin (Acetyl Salicylic Acid)|Salicylates]] (early toxicity) / Sepsis

### **Clinical Features**
Patients primarily exhibit the clinical manifestations of the underlying disorder causing the hyperventilation (e.g., dyspnea in pneumonia, altered sensorium in encephalitis). However, the specific symptoms of the alkalotic state are largely driven by the resultant drop in ionized calcium:
*   Neurological: Dizziness, tingling, and paresthesias.
*   Musculoskeletal: Tetany and muscle spasms.
*   Cardiovascular: Palpitations.
*   Severe cases: May precipitate [[seizures]].

### **Diagnosis and Laboratory Findings**
Diagnosis relies on an arterial blood gas analysis ([[Etiology and management of respiratory acidosis|ABG]]) evaluated alongside the patient's clinical context.
*   **pH**: Elevated (> 7.45).
*   **PaCO2**: Decreased (primary alteration).
*   **HCO3**: Normal in the hyperacute phase; decreased if compensatory [[metabolic acidosis]] has occurred via renal mechanisms.

### **Treatment and Management**
*   **Primary Therapy**: The cornerstone of treatment is identifying and treating the underlying cause (e.g., treating sepsis, adjusting ventilator settings, or administering antibiotics for pneumonia).
*   **Psychogenic Hyperventilation**: For patients experiencing anxiety or psychogenic hyperventilation, rebreathing through a paper bag may be therapeutic. This simple intervention increases the CO2 levels in the bag and, consequently, in the inspired air, correcting the deficit.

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
