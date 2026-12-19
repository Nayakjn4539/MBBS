---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 155
---

# Pulse oximeter screening of newborn

### Pulse Oximetry Screening in Newborns

**Overview and Significance**
Pulse oximetry is a critical, non-invasive screening and monitoring tool utilized in routine newborn care and neonatal resuscitation. Motion-tolerant pulse oximetry in newborn infants has demonstrated high effectiveness in the early detection of severe [[congenital heart disease]] (CHD), prompting its recommendation for nationwide newborn screening protocols. It is far more reliable than visual inspection for detecting central cyanosis and hypoxemia.

**Anatomical Sites for Screening**
Proper placement of the pulse oximeter probe is essential for distinguishing between isolated pulmonary pathology and complex cardiac shunts. 
*   **Pre-ductal measurement:** The probe is placed on the **right arm** (right hand or wrist). This measures the oxygen saturation of the blood supplying the brain and upper body, prior to any mixing from the ductus arteriosus.
*   **Post-ductal measurement:** The probe is placed on either of the **lower limbs** (foot or toe). This reflects the oxygenation of the blood after potential right-to-left shunting across the ductus arteriosus.

**Procedural Best Practices**
*   Ensure the infant's peripheries are warm and well-perfused before taking a reading.
*   Apply the pulse oximeter to the chosen digit/limb and leave it in place for **at least 30 seconds** to allow the reading to fully stabilize. 
*   During neonatal resuscitation, the pulse oximeter should also be used to accurately assess the heart rate and dynamically titrate supplemental oxygen, avoiding the toxicity of blind 100% oxygen administration.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise algorithm for newborn pulse oximetry screening, showing pre-ductal and post-ductal probe placements, target SpO2 values, and pathways for 'pass', 'repeat', or 'fail' (immediate echocardiography)

### Interpretation of Pulse Oximetry Values

The evaluation of oxygen saturation (SpO2) values dictates the immediate clinical pathway for the neonate.

| Clinical Finding | SpO2 Value / Difference | Clinical Interpretation & Action |
| :--- | :--- | :--- |
| **Normal / Reassuring** | > 95% (Room Air) | Normal oxygenation. If a heart murmur is present but lower limb saturations are > 96%, a serious congenital heart defect is highly unlikely. |
| **Abnormal / Hypoxemia** | < 95% (Room Air) | Indicates hypoxemia. If there is no sufficient alternative respiratory explanation, urgent echocardiography is indicated. |
| **Differential Cyanosis** | Pre-ductal SpO2 is **> 10% higher** than Post-ductal SpO2 | Strongly indicates a right-to-left shunt across the ductus arteriosus. Highly characteristic of Persistent pulmonary hypertension of the newborn (PPHN). |
| **Profound Cyanosis** | Severely low (e.g., 60-70%) unresponsive to O2 | High suspicion of a duct-dependent cardiac lesion (cyanotic CHD). Initiate prostaglandin E2 infusion immediately. |

### Clinical Scenarios and Management of Abnormal Screens

**1. The Asymptomatic Neonate (Routine Screening)**
In a healthy-appearing term neonate, a failed screen (SpO2 < 95%) may be the *only* early sign of critical CHD before catastrophic closure of the ductus arteriosus. 

**2. The Neonate with a Heart Murmur**
A newborn presenting with a heart murmur must be evaluated with lower limb pulse oximetry. Normal saturations (>96%) provide reassurance against severe structural defects, while any desaturation demands further imaging.

**3. Unresolved Cyanosis (Failed Hyperoxia Test)**
If an infant exhibits cyanosis (e.g., SpO2 of 66%) that does not significantly improve with 100% oxygen administration, a [[Congenital Heart disease#Cyanotic Congenital Heart Disease|cyanotic congenital heart disease]] must be presumed. 
*   **Action:** Immediate initiation of a prostaglandin E2 infusion (or Prostaglandin E1) is required to maintain ductal patency and sustain life pending an urgent echocardiography.

> **Mnemonic for Cyanotic Congenital Heart Diseases (The 5 T's):**
> If your pulse oximeter screen fails and oxygen doesn't help, think of the **5 T's** that require that Prostaglandin!
> *   **T**runcus Arteriosus (1 vessel)
> *   **T**ransposition of the Great Arteries (2 switched vessels)
> *   **T**ricuspid Atresia (3 leaflets missing)
> *   **T**etralogy of Fallot (4 distinct defects)
> *   **T**otal Anomalous Pulmonary Venous Return (5 words)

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
