---
status: pending
tags: []
subject: Obstetrics
topic: Special Topics In Obstetrics
up: 292
---

# Intensive Care in Obstetrics

### Organization of Critical Care in Obstetrics

The provision of critical care for the obstetric patient requires a highly coordinated, multidisciplinary approach to reduce maternal mortality and morbidity. The Critical Care Unit team typically involves obstetricians, intensivists, anesthetists, cardiologists, pulmonologists, neonatologists, respiratory therapists, and obstetric nurses. 

#### Levels of Obstetric Critical Care 
According to the American College of Obstetricians and Gynecologists (ACOG), adult critical care for obstetric patients is categorized into three specific levels:

*   **Level 1 (Highest Level of Care):** Designed for severely ill patients requiring intensive, multidisciplinary management. It is a full-care Intensive Care Unit (ICU) operated by highly trained personnel.
*   **Level 2 (Intermediate Care / High Dependency Unit - HDU):** Functions as a post-ICU step-down unit or an intermediate care facility. These are usually located within the labor ward and managed by experienced obstetricians and midwives/nurses.
*   **Level 3 (Long-term Care):** Dedicated to patients requiring prolonged life support, such as continuous mechanical ventilation.

### Indications for Obstetric ICU Admission

Admission to an obstetric ICU is based on severe derangements across clinical, biochemical, and radiological parameters. 

**Mnemonic:** To remember the major criteria for obstetric ICU admission, use the mnemonic **SHOCK**:
*   **S**eizures (uncontrolled, e.g., status eclampticus)
*   **H**emorrhage (severe obstetric hemorrhage / Complete heart block)
*   **O**xygenation failure (Cyanosis, PaO2 < 50 mm Hg)
*   **C**oma
*   **K**idneys and Chemistry (Anuria, extreme electrolyte or pH imbalances)

#### Detailed Criteria for Admission
| Category | Specific Findings/Parameters |
| :--- | :--- |
| **Major Obstetric Emergencies** | Severe obstetric hemorrhage, [[eclampsia]], [[amniotic fluid embolism]] |
| **Physical Findings** | Anuria, [[coma]], uncontrolled [[seizures]], [[cardiac arrest]], cyanosis |
| **Laboratory Values** | - Serum Sodium (Na+): < 110 mEq/L or > 170 mEq/L<br>- Serum Potassium (K+): < 2 mEq/L or > 7 mEq/L<br>- Arterial Oxygen Tension (PaO2): < 50 mm Hg<br>- Blood pH: < 7.10 or > 7.70 |
| **Imaging & ECG Studies** | - CT/MRI showing cerebral hemorrhage<br>- ECG showing complete heart block |

### Hemodynamic Considerations in the Obstetric ICU

Managing a pregnant patient in the Intensive Care Unit requires an intimate understanding of the physiological hemodynamic changes that occur during a normal pregnancy at term. Interventions and fluid therapy must be adjusted to accommodate these baselines.

The use of a pulmonary artery catheter is highly informative in managing critically ill obstetric patients, particularly in conditions like severe [[preeclampsia]], eclampsia, [[Acute Respiratory Distress Syndrome|Adult Respiratory Distress Syndrome]] (ARDS), and amniotic fluid embolism.

#### Term Pregnancy Hemodynamic Values vs. Non-Pregnant State
| Hemodynamic Parameter | Value at Term Pregnancy | Percentage Change from Non-Pregnant State |
| :--- | :--- | :--- |
| Pulmonary Capillary Wedge Pressure (PCWP) | 7.5 mm Hg | + 18% |
| Central Venous Pressure (CVP) | 3.6 mm Hg | - 2% |
| Systemic Vascular Resistance (SVR) | Decreased | - 21% |
| Pulmonary Vascular Resistance (PVR) | Decreased | - 35% |

### Patient Transfer Protocols

Critically ill obstetric patients often need to be transferred to specialized tertiary centers. Antenatal transfer (in utero transport) is always preferred over neonatal transfer, unless the maternal condition is too unstable and transport is deemed unsafe.

> [!warning] Diagram Alert
> flowchart showing the step-by-step triage and transfer protocol for a critically ill obstetric patient from a peripheral center to a tertiary level obstetric ICU

**Essential requirements for safe maternal transport include:**
*   **Continuous Monitoring:** Continuous pulse oximetry and ECG monitoring must be established before and during transit.
*   **Vascular Access:** Secure, large-bore venous access must be functional.
*   **Airway Security:** If the patient is under mechanical ventilation, the confirmed position of the endotracheal tube must be verified prior to movement.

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
