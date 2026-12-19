---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 220
---

# Development of Heart

Based on the provided sources, the detailed embryological *process* (e.g., tube looping, septation timelines) is not explicitly detailed. However, the sources provide extensive information regarding the **Congenital Heart Diseases**, which represent the clinical outcomes of errors during heart development. The following notes cover the structural defects arising from developmental failures.

### **Congenital Heart Disease (Developmental Defects)**

**Overview**
Congenital heart lesions are structural abnormalities resulting from errors in the embryonic development of the heart. These are broadly classified into **Acyanotic** (Left-to-Right Shunt) and **Cyanotic** lesions.

#### **1. Atrial Septal Defects (ASD)**
Atrial Septal Defect is a developmental error in the formation of the septum between the two atria. It allows blood to shunt from the left atrium to the right atrium.

*   **Ostium Secundum ASD:**
    *   This is the **most common** type.
    *   Located at the **mid-interatrial septum**.
*   **Sinus Venosus ASD:**
    *   Involves the **high atrial septum**.
    *   May be associated with **anomalous pulmonary venous connection** to the right heart.
*   **Ostium Primum ASD:**
    *   Located at the **lower atrial septum**.
    *   Situated adjacent to the **atrioventricular (AV) valves**.
    *   Typically seen in **Down syndrome**.

> [!warning] Diagram Alert
> coronal section of the heart showing the three locations of ASD: High (Sinus Venosus), Mid (Secundum), and Low (Primum)

#### **2. Patent Ductus Arteriosus (PDA)**
The Ductus Arteriosus is a fetal structure connecting the pulmonary artery to the aorta, bypassing the non-functional lungs. Failure of this vessel to close after birth results in PDA.

*   **Pathophysiology:** Persistence of the connection between the **aorta** and **pulmonary artery** allows oxygenated blood to recirculate through the lungs.
*   **Clinical Signs:**
    *   **Continuous Murmur:** A "machinery" murmur heard throughout systole and diastole.
    *   **Waterhammer Pulse:** A large bounding pulse with a forcible jerk that disappears quickly (due to run-off from the aorta into the pulmonary artery).

#### **3. Ventricular Septal Defect (VSD)**
A [[Ventricular Septal Defect]] is a hole in the septum separating the right and left ventricles. It is a common acyanotic lesion.

*   **Clinical Feature:** Produces a murmur (pansystolic) due to blood flow across the obstructed or abnormal opening.
*   **Association:** Can occur as an isolated lesion or as part of complex anomalies like [[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]].

#### **4. Cyanotic Heart Diseases**
These defects involve right-to-left shunting or mixing of blood, leading to systemic hypoxemia.

*   **Tetralogy of Fallot (TOF):**
    *   A complex anomaly involving four specific defects (though not explicitly detailed in sources, implied by the name): VSD, Pulmonary Stenosis, Overriding Aorta, and Right Ventricular Hypertrophy.
    *   It is a major cause of cyanotic heart disease in adults.
*   **Transposition of Great Vessels (TGV):**
    *   An error in the septation of the truncus arteriosus where the aorta arises from the right ventricle and the pulmonary artery from the left ventricle.

#### **5. Obstructive Lesions**
*   **Coarctation of the Aorta:**
    *   A narrowing of the aorta, usually distal to the left subclavian artery.
    *   Can lead to hypertension in the upper extremities and reduced pulses in the lower extremities.
*   **Pulmonary Stenosis:**
    *   Obstruction to blood flow from the right ventricle to the pulmonary artery.
    *   Ejection clicks (high-pitched sounds) occur early in systole just after S1 in congenital pulmonary stenosis.

---
### **Clinical Correlation: Murmurs in Developmental Defects**

| Defect | Murmur Characteristics | Impact of Maneuvers |
| :--- | :--- | :--- |
| **Mitral Valve Prolapse (MVP)** | Mid or late systolic click followed by late systolic murmur. | Valsalva: Lengthens and gets louder. Squatting: Softens. |
| **Hypertrophic Cardiomyopathy (HCM)** | Systolic murmur. | Valsalva: Becomes **louder**. Squatting: Softens/disappears. |
| **Patent Ductus Arteriosus (PDA)** | **Continuous murmur**. | Increased by handgrip exercise. |
| **Ventricular Septal Defect (VSD)** | Systolic murmur. | Increased by handgrip exercise. |

---
**Mnemonic for Acyanotic vs. Cyanotic:**
*   **Right**-to-**Left** shunts: **R**eally **L**ate cyanosis (Early cyanosis actually - *Blue Babies*). (Wait, the mnemonic is actually the 5 **T**s for Cyanotic: **T**etralogy, **T**ransposition, **T**runcus, **T**ricuspid atresia, **T**APVR).
*   **L**eft-to-**R**ight shunts: **L**ater **R**ed (Acyanotic initially, may become cyanotic later due to Eisenmenger's - *Blue Kids*). (Includes **ASD, VSD, PDA**).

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
