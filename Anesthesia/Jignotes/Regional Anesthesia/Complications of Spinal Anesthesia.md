---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 141
---

# Complications of Spinal Anesthesia

# Complications of Spinal Anesthesia: Hypotension and High Spinal

## 1. Spinal Hypotension

Hypotension is the most common complication of spinal anesthesia, occurring in up to one-third of patients. While mild hypotension can be beneficial by reducing surgical blood loss, severe hypotension (systolic blood pressure < 90 mmHg or a >20% drop from baseline) compromises organ perfusion and demands immediate intervention.

### Pathophysiology 
The primary mechanism of hypotension is a blockade of the sympathetic and somatic nervous systems. The exact physiological cascade includes:
*   *Sympathectomy:* Sympathetic preganglionic nerve fibers exit the spinal cord from T1 to L2. The sympathetic blockade typically extends 2 to 6 dermatomes *higher* than the sensory block. 
*   *Venous Pooling:* Blockade of sympathetic fibers causes vasodilation of the venous capacitance vessels. Because 75% of total blood volume resides in the venous system, venodilation leads to massive pooling of blood in the viscera and lower extremities.
*   *Decreased Preload and Cardiac Output:* Venous pooling drastically reduces venous return (preload) to the right atrium, subsequently reducing stroke volume and cardiac output.
*   *Cardioaccelerator Blockade:* If the spinal block reaches high thoracic levels (T1-T4), the sympathetic cardiac accelerator fibers are blocked, resulting in profound bradycardia, which further plummets cardiac output.
*   *Bezold-Jarisch Reflex:* A mechanically empty left ventricle (due to reduced preload) can trigger mechanoreceptors that paradoxically increase parasympathetic tone, leading to sudden, profound bradycardia and circulatory collapse.

### Clinical Presentation and Risk Factors
*   *Early Signs:* *Nausea and vomiting are often the very first signs of significant hypotension* due to hypoxia of the medullary vomiting center. Other symptoms include dizziness, pallor, and dyspnea.
*   *Risk Factors:* Age > 40, baseline systolic blood pressure < 120 mmHg, obesity, high block level (T5 or above), pregnancy (due to aortocaval compression), and concurrent general anesthesia.

### Management of Spinal Hypotension

*Mnemonic for Management:* **FAST**
*   **F**luids
*   **A**tropine (for bradycardia)
*   **S**ympathomimetics (Vasopressors)
*   **T**rendelenburg (Head-down position)

| Intervention | Clinical Rationale and Details |
| :--- | :--- |
| **Patient Positioning** | Place the patient in a 15-20° Trendelenburg (head-down) position. This promotes autotransfusion by increasing venous return from the lower extremities to the heart. In pregnant patients, left uterine displacement is mandatory to relieve aortocaval compression. |
| **Intravenous Fluids** | Administer a rapid fluid bolus (5-10 mL/kg of crystalloids or colloids) to expand intravascular volume. <br><br> *Note: Prophylactic preloading with fluids has proven ineffective at preventing hypotension. Co-loading (giving fluids exactly when the block is initiated) is now the preferred approach*. |
| **Vasopressors** | Administered when fluids and positioning are insufficient.<br><br> • **Ephedrine:** A mixed alpha and beta-adrenergic agonist. It increases heart rate, contractility, and causes vasoconstriction. It is the *drug of choice if hypotension is accompanied by bradycardia*.<br><br> • **Phenylephrine:** A pure direct alpha-agonist causing intense vasoconstriction. It is the *drug of choice in obstetric anesthesia* (associated with less fetal acidosis) and in patients with tachycardia, as it causes reflex bradycardia. |
| **Oxygen & Atropine** | Provide supplemental oxygen to prevent hypoxia resulting from poor perfusion. Administer IV Atropine for severe or symptomatic bradycardia to block unopposed vagal tone. |

---

## 2. High Spinal and Total Spinal Anesthesia

A "High Spinal" occurs when the local anesthetic block ascends to the cervical levels, paralyzing higher dermatomes and causing severe cardiopulmonary compromise. A "Total Spinal" is the most feared extreme, occurring when the local anesthetic reaches the cranial cavity, bathing the brainstem and cranial nerves.

### Pathophysiology of Apnea
A common misconception is that apnea in a high spinal is solely due to the paralysis of the phrenic nerve (C3-C5) which supplies the diaphragm. In reality, *apnea is much more frequently the result of severe, sustained hypotension leading to medullary hypoperfusion and brainstem ischemia.* The respiratory centers simply lose their blood supply and stop firing. 

### Clinical Presentation

*Mnemonic for Signs of High/Total Spinal:* **ABCDE**
*   **A**pnea (Respiratory paralysis)
*   **B**radycardia (Profound, due to T1-T4 blockade)
*   **C**ardiovascular collapse (Severe hypotension)
*   **D**ilated pupils (Cranial nerve involvement)
*   **E**ncephalopathy (Unconsciousness)

Early warning signs include difficulty in phonation (speaking), numbness or weakness in the upper extremities, severe nausea, and a feeling of heavy dyspnea as intercostal muscles paralyze. This rapidly progresses to loss of consciousness, dilated pupils, and respiratory arrest.

### Emergency Management
A high or total spinal is a life-threatening emergency requiring immediate resuscitation focused on the ABCs (Airway, Breathing, Circulation). 

1.  **Airway & Breathing:** 
    *   Immediately secure the airway.
    *   Perform endotracheal intubation and initiate Intermittent Positive Pressure Ventilation (IPPV) with 100% Oxygen.
    *   Do not wait for hypoxemia to develop; preemptive ventilation is critical.
2.  **Circulation:**
    *   Treat the profound vasodilation and bradycardia aggressively. 
    *   Administer large boluses of IV fluids and utilize the Trendelenburg position to maintain venous return. 
    *   Administer potent vasopressors (e.g., Ephedrine, Epinephrine) to restore vascular tone and cardiac output.
    *   Administer Atropine for severe bradycardia.
3.  **Ongoing Care:**
    *   If cardiac arrest occurs, initiate full Advanced Cardiac Life Support (ACLS) protocols, prioritizing Epinephrine. 
    *   Once hemodynamics are stabilized and mechanical ventilation is established, the surgery may safely proceed while waiting for the block to slowly regress.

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
