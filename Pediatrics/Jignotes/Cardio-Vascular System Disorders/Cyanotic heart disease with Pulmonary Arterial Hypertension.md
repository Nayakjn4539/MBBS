---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 342
---
# **Cyanotic Heart Disease with Pulmonary Arterial Hypertension ([[Heart Disease in Pregnancy#Eisenmenger Syndrome|Eisenmenger Syndrome]])**

#### **Definition**
*   Patients with **Eisenmenger syndrome** have severe **[[pulmonary arterial hypertension]]** resulting in the reversal of a previous left-to-right shunt into a **right-to-left shunt** at the atrial, ventricular, or pulmonary arterial level.
*   **Eisenmenger complex** specifically refers to the combination of **pulmonary arterial hypertension** and a **[[ventricular septal defect]]** (VSD) providing the **right-to-left shunt**.

#### **Pathophysiology and Hemodynamics**
*   The underlying cause of the severe **pulmonary arterial hypertension** is irreversible **pulmonary vascular obstructive disease**.
*   **Shunt at Pulmonary Arterial or Ventricular Level (e.g., VSD, [[patent ductus arteriosus]]):**
    *   The **right ventricular pressure** cannot exceed the **systemic pressure**.
    *   The **right-to-left shunt** effectively decompresses the **right ventricle**.
    *   This results in concentric **right ventricular hypertrophy** without a significant increase in chamber size.
    *   Clinically presents with a mild **parasternal impulse** but no significant heave.
*   **Shunt at Atrial Level (e.g., atrial septal defect):**
    *   A **right-to-left shunt** at this level indicates **right ventricular failure** (inability to accommodate the volume and push it into the **pulmonary artery**).
    *   The **right ventricular pressure** may exceed the **systemic pressure**.
    *   Presents with a **parasternal heave** and marked **cardiac enlargement**.

#### **Clinical Presentation**
*   **Symptoms:**
    *   **Cyanosis** and fatigue.
    *   **Effort intolerance** and **[[Common Respiratory symptoms#Dyspnea|dyspnea]]**.
    *   History of repeated **chest infections** during childhood.
*   **Physical Examination:**
    *   **Cyanosis** and **[[clubbing]]**.
    *   **Differential cyanosis**: This key clinical sign differentiates a **patent ductus arteriosus** (PDA) from a VSD or ASD. 
        *   *Mechanism*: A **right-to-left shunt** through a PDA directs deoxygenated blood downwards into the **descending aorta**, resulting in pink upper limbs and cyanosed lower limbs (toes).
        *   In ASD or VSD, the shunted blood reaches the **ascending aorta** and is distributed to the whole body (equal cyanosis of fingers and toes).
    *   Signs of **pulmonary arterial hypertension** include a **parasternal impulse** and a palpable **second heart sound**.

#### **Auscultatory Findings**
*   **Second Heart Sound (S2):**
    *   The **pulmonary component** (P2) is accentuated and louder than the **aortic component** (A2).
    *   **Atrial septal defect**: Widely split and fixed S2.
    *   **Ventricular septal defect**: Single S2 (due to the superimposition of A2 and P2).
    *   **Patent ductus arteriosus**: Normally split S2.
*   **Added Sounds & Murmurs:**
    *   **Constant pulmonary ejection click**: Well heard during both inspiration and expiration at the second left interspace.
    *   **Graham-Steell murmur**: A harsh, high-pitched, early diastolic **pulmonary regurgitation murmur** heard along the left sternal border.
    *   An **ejection systolic murmur** may be present. 
    *   **[[Tricuspid regurgitation]]** may appear in patients with an ASD (though Eisenmenger physiology itself is less common in ASD).

#### **Investigations**
*   **Electrocardiogram (ECG):**
    *   Shows **right axis deviation** and **right ventricular hypertrophy**.
    *   **P pulmonale** (indicating **right atrial enlargement**) may be present.
*   **Chest radiograph (X-ray):**
    *   Prominence of the **pulmonary arterial segment**.
    *   Enlarged right and left **main pulmonary arteries** and their branches (the hilar area suggests **pulmonary artery enlargement**).
    *   **Peripheral lung fields** are oligemic (a pattern of central dilation and **pulmonary oligemia** peripherally).

> [!warning] Diagram Alert
> Flowchart demonstrating the progression of left-to-right shunts to pulmonary vascular obstructive disease, leading to shunt reversal and Eisenmenger syndrome

#### **Management and Prevention**
*   **Prevention:** 
    *   The primary goal is preventing **pulmonary vascular obstructive disease**.
    *   Requires early diagnosis and surgical correction of all **[[congenital heart diseases]]** associated with increased **pulmonary blood flow**. 
    *   Patients with cyanosis and increased **pulmonary blood flow** develop Eisenmenger physiology very early and often need operative intervention by 2–3 months of age.
*   **Medical Management:**
    *   Medications for **[[pulmonary hypertension]]** (e.g., **pulmonary vasodilators**) are available and may help reduce symptoms and improve overall survival in patients with established **Eisenmenger syndrome**.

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
