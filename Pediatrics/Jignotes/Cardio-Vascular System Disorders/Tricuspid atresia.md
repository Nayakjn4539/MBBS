---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 338
---

### Tricuspid Atresia

**Definition and Epidemiology**
Tricuspid atresia is a rare form of [[Congenital Heart disease#Cyanotic Congenital Heart Disease|cyanotic congenital heart disease]] characterized by the congenital absence or agenesis of the tricuspid valve. 
*   It accounts for less than 2% of all infants presenting with a cardiac anomaly.
*   Because there is no direct communication between the right atrium and the right ventricle, the condition relies on alternative pathways (shunts) for survival.

---

### Pathophysiology and Hemodynamics
The anatomical defect fundamentally alters fetal and postnatal blood flow, classifying it functionally as a single ventricle physiology.

*   **Hypoplastic Right Ventricle:** The absence of normal right ventricular filling in utero leads to severe underdevelopment (hypoplasia) of the right ventricular cavity, particularly the inflow portion.
*   **Obligatory Shunts:** 
    *   **Atrial Level:** Systemic venous return from the vena cava enters the right atrium but cannot pass to the right ventricle. It is shunted right-to-left across the atrial septum via a [[patent foramen ovale]] or an atrial septal defect.
    *   **Ventricular Level:** Mixed venous blood in the left atrium enters the left ventricle and is pumped into the systemic circulation through the aortic valve.
    *   **Pulmonary Flow:** A proportion of this mixed blood must reach the [[pulmonary circulation]] to be oxygenated. This occurs either via a [[ventricular septal defect]] (VSD) into the hypoplastic right ventricle and out the pulmonary valve, or via a [[patent ductus arteriosus]] (PDA).
*   **Associated Anomalies:** In about 30% of cases, the great arteries are transposed (transposition of the great arteries), meaning the aorta arises from the hypoplastic right ventricle. 

> [!warning] Diagram Alert
> flowchart showing the altered blood flow pathway in tricuspid atresia from right atrium to left atrium via atrial septal defect and subsequent mixing in left ventricle

---

### Clinical Features
The clinical presentation heavily depends on the degree of pulmonary blood flow. Over 90% of patients have diminished pulmonary blood flow and present similarly to [[Pediatrics/Jignotes/Cardio-Vascular System Disorders/Tetralogy of fallot|Tetralogy of fallot]] but are typically sicker.

**Symptoms:**
*   **Cyanosis:** Obvious from birth and progressively deepens over time.
*   **[[Failure to thrive]]** and poor weight gain.
*   **Anoxic spells** (hypercyanotic spells) and a history of squatting may occur as the child gets older.

**Physical Examination Signs:**
*   **General:** Finger-clubbing develops in older, untreated infants.
*   **Pulses and Venous Pressure:** Prominent large 'a' waves are visible in the [[jugular venous pulse]]. 
*   **Palpation:** Enlarged liver with presystolic pulsations ('a' waves) and a left ventricular type of apical impulse. 
*   **Auscultation:** 
    *   A **single second heart sound** is characteristically heard. 
    *   A systolic murmur at the mid-left sternal edge may be present, originating from flow across the VSD or from sub-pulmonary obstruction.

---

### Investigations and Diagnosis

| Investigation | Key Findings in Tricuspid Atresia |
| :--- | :--- |
| **Electrocardiogram (ECG)** | Shows **left axis deviation** (mean QRS axis around -45°) and **left ventricular hypertrophy**. *Note: Left axis deviation in a cyanotic newborn is virtually diagnostic of tricuspid atresia.* |
| **Chest X-ray** | Typically shows a "box-like" cardiac silhouette with pulmonary oligemia (decreased pulmonary vascular markings). |
| **Echocardiography** | The definitive diagnostic tool. It outlines the absent tricuspid valve, the hypoplastic right ventricle, the size of the VSD, and the sub-pulmonary area. It also helps predict the development of obstruction to pulmonary flow. |

> **Mnemonic for ECG finding:** 
> Remember **LAD** in a **LAD** (young boy) who is blue:
> **L**eft **A**xis **D**eviation + Cyanosis = Tricuspid Atresia.

---

### Management

Untreated, infants with severe tricuspid atresia have a very poor prognosis and are unlikely to survive beyond 12 months. Management is staged and follows the pathway for univentricular heart conditions.

**1. Initial Medical Management (Neonatal Period):**
*   **Prostaglandin E Infusion:** Essential in neonates with severe obstruction to pulmonary blood flow to maintain ductal patency (patent ductus arteriosus) and sustain life.

**2. Early Surgical Palliation:**
*   **Modified Blalock-Taussig shunt:** A Gore-Tex tube is surgically interposed between the subclavian artery and the pulmonary artery to secure reliable pulmonary blood flow in excessively cyanotic infants.

**3. Definitive Staged Surgical Palliation (Fontan Pathway):**
The ultimate goal is to separate the systemic and pulmonary venous returns, bypassing the right side of the heart entirely.
*   **Stage II (Bidirectional Glenn shunt):** Usually performed between 4-6 months of age. The superior vena cava is disconnected from the right atrium and connected directly to the pulmonary artery, reducing volume load on the single left ventricle.
*   **Stage III (Fontan operation):** The final procedure, redirecting the inferior vena cava flow directly to the pulmonary circulation, usually via an extracardiac conduit. This ensures almost all deoxygenated blood reaches the lungs directly, eliminating cyanosis.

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
