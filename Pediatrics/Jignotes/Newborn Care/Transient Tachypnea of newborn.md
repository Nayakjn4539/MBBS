---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 132
---

# Transient Tachypnea of newborn

### Transient Tachypnea of Newborn (TTN)

**Synonyms**: Wet lung syndrome, Transient tachypnea of the newborn (TTNB).

**Definition**: 
Transient tachypnea of newborn is a benign, self-limiting respiratory disorder predominantly affecting term neonates and late preterm infants. It is characterized by tachypnea that develops shortly after birth due to the delayed resorption of fetal lung fluid into the pulmonary lymphatic system.

#### Etiology and Risk Factors
*   **Mode of delivery**: Elective cesarean section (delivery without the onset of labor) is the most significant risk factor due to the lack of the mechanical "thoracic squeeze" that normally expels lung fluid.
*   **Gestational age**: Predominantly seen in term infants and late preterm infants.
*   **Maternal factors**: Maternal diabetes, maternal asthma, and administration of excessive maternal intravenous fluids.

#### Pathophysiology
1.  During fetal life, the lungs do not participate in gas exchange and are filled with fetal lung fluid.
2.  Normal clearance of this fluid is facilitated by physical compression of the thoracic cavity during passage through the birth canal and an up-regulation of hormonal activity (e.g., catecholamines) triggered by labor. 
3.  In cases where these physiological triggers are bypassed (such as an elective cesarean section), the clearance of lung fluid is delayed.
4.  The retained fluid in the interstitial spaces and alveoli leads to decreased [[lung compliance]], impaired gas exchange, and compensatory tachypnea.

> [!warning] Diagram Alert
> Flowchart depicting the transition of fetal lung fluid clearance during vaginal delivery versus fluid retention in cesarean section leading to TTN

#### Clinical Features
*   **Time of Onset**: Symptoms usually manifest at birth or within the first 6 hours of life.
*   **Primary Symptom**: Tachypnea (respiratory rate > 60 breaths/minute), which is often described as "silent tachypnea" (fast breathing with minimal distress).
*   **Associated Signs**: Can include mild intercostal retractions, nasal flaring, expiratory grunting, and mild [[Cyanosis in newborn|cyanosis]].
*   **Clinical Course**: Reaches maximum severity near birth and progressively improves, typically resolving within 48 to 72 hours.

#### Diagnosis and Investigations
TTN is primarily a diagnosis of exclusion. Serious conditions like [[neonatal sepsis]], [[respiratory distress syndrome]] (RDS), and [[meconium aspiration syndrome]] must be ruled out.

*   **Chest X-ray (CXR)**: The diagnostic modality of choice. Classic findings include:
    *   Hyperinflated lungs (high-volume lung fields).
    *   Prominent perihilar streaking (sunburst appearance) reflecting engorged lymphatics and vessels.
    *   Fluid in the interlobar fissure (horizontal fissure).
    *   Occasional mild [[pleural effusion]] or mild cardiomegaly.
    *   Radiological abnormalities generally clear completely within 1–2 days.
*   **[[Etiology and management of respiratory acidosis|Arterial Blood Gas]] (ABG)**: May reveal mild hypoxemia and normal to slightly elevated pCO2.
*   **Sepsis Screen and Methods for detection of bacteraemia**: Ordered to rule out early-onset neonatal pneumonia and sepsis, which can present identically.

#### Differential Diagnosis: TTN vs. RDS

| Feature | Transient Tachypnea of Newborn (TTN) | Respiratory Distress Syndrome (RDS) |
| :--- | :--- | :--- |
| **Gestation** | Term or late preterm | Preterm (< 34 weeks) |
| **Pathophysiology** | Retained fetal lung fluid | Surfactant deficiency |
| **Clinical distress** | Mild ("silent tachypnea") | Severe (grunting, marked retractions) |
| **Chest X-ray** | Hyperinflation, perihilar streaking, fluid in fissure | Low volume lungs, reticulogranular pattern, air bronchogram |
| **Clinical Course** | Improves in 48-72 hours | Progresses over 48 hours |

#### Management
Management is largely supportive, as TTN is a transient physiological maladaptation.
*   **[[Oxygen Therapy]]**: Provide supplemental oxygen (via hood or nasal cannula) to maintain target oxygen saturation.
*   **Respiratory Support**: In cases of significant respiratory distress, Continuous positive airway pressure (CPAP) may be required to recruit alveoli and assist fluid clearance. 
*   **Nutrition**: Due to the high respiratory rate, oral feeding is often withheld to prevent aspiration. Provide intravenous fluids or orogastric tube feeds until the respiratory rate safely decreases below 60 breaths/minute.
*   **Empirical Antibiotics**: While awaiting sepsis screen and culture results, it is a standard practice to initiate empirical antibiotics (e.g., [[Ampicillin]] and [[Gentamicin]]) as early-onset sepsis can mimic TTN.

#### Prognosis
The prognosis is excellent. The condition is self-limiting and resolves completely without any long-term pulmonary sequelae.

*Mnemonic for TTN Chest X-ray findings: **F-I-S-H***
*   **F**luid in the fissure
*   **I**nterstitial edema
*   **S**treaking (perihilar)
*   **H**yperinflation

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
