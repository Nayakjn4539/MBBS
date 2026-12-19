---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 400
---

### Tricuspid Atresia

**Definition and Classification**
Tricuspid atresia is a morphological developmental defect of the heart classified under **[[Congenital Heart disease#Cyanotic Congenital Heart Disease|cyanotic congenital heart disease]]**. It acts as a primary **right-to-left shunt** and accounts for approximately 1-3% of all cases of [[congenital heart disease]]. 

*Note: The detailed pathophysiology, morphology, and clinical features provided below are drawn from general medical knowledge to provide a comprehensive explanation, as the provided sources only outline the classification and incidence of this condition. You may want to independently verify this information.*

**Pathophysiology and Hemodynamics**
In tricuspid atresia, there is a complete failure of formation of the tricuspid valve.
*   **Lack of Communication:** There is no direct communication between the right atrium and the right ventricle.
*   **Obligatory Shunts:** For the neonate to survive, the venous blood returning to the right atrium must be able to bypass the atretic valve. This necessitates the presence of a right-to-left shunt at the atrial level, typically a **[[patent foramen ovale]]** or an **atrial septal defect** (ASD).
*   **Pulmonary Circulation:** Once the deoxygenated blood reaches the left atrium and mixes with oxygenated blood in the left ventricle, it must find a way to the lungs for oxygenation. This usually occurs via a **[[ventricular septal defect]]** (VSD) connecting the left ventricle to the hypoplastic right ventricle and into the pulmonary artery, or through a **[[patent ductus arteriosus]]** (PDA).

> [!warning] Diagram Alert
> Flowchart tracing the abnormal path of blood in tricuspid atresia from the right atrium, through an ASD to the left atrium, into the left ventricle, and subsequently through a VSD into the pulmonary circulation.

**Morphological Features**
The structural anomalies in the heart are distinct and feature compensatory changes:
*   **Tricuspid Valve**: Completely absent or imperforate, often appearing as a dimple or a localized fibrous thickening in the floor of the right atrium.
*   **Right Ventricle**: Markedly hypoplastic (underdeveloped) because it does not receive normal blood flow during embryogenesis.
*   **Left Ventricle**: Hypertrophied and dilated, as it must pump blood to both the systemic and pulmonary circulations.
*   **Right Atrium**: Dilated and hypertrophied due to volume and pressure overload.

**Clinical Features**
*   **Cyanosis**: Presents immediately at birth or shortly after, due to the obligatory mixing of deoxygenated and oxygenated blood in the left heart.
*   **Heart Failure**: Signs of right-sided overload and generalized cardiac failure.
*   **Murmurs**: A holosystolic murmur may be heard if a ventricular septal defect is present.
*   **ECG Findings**: Unlike most cyanotic congenital heart diseases that show right ventricular hypertrophy, tricuspid atresia classically presents with **left axis deviation** and **left ventricular hypertrophy**.

**Mnemonic**
To remember the core defects in Tricuspid Atresia, remember **"TRIAL"**:
*   **T** - **T**ricuspid valve is absent/atretic
*   **R** - **R**ight ventricle is hypoplastic
*   **I** - **I**nteratrial communication (ASD/PFO) is obligatory
*   **A** - **A**dmixture of blood in the Left Atrium/Ventricle causes cyanosis
*   **L** - **L**eft ventricular hypertrophy is seen on ECG (unique for cyanotic heart diseases)

**Comparison of Common Cyanotic Congenital Heart Diseases**

| Disease | Primary Defect | Shunt Direction | Ventricular Morphology |
| :--- | :--- | :--- | :--- |
| **[[Pathology/Jignotes/Heart/Tetralogy of Fallot\|Tetralogy of Fallot]]** | Anterosuperior displacement of the infundibular septum | Right-to-Left | Right ventricular hypertrophy |
| **[[Transposition of Great Arteries]]** | Aorta arises from RV, Pulmonary artery from LV | Right-to-Left (requires mixing to survive) | Hypertrophied RV, Thin LV |
| **Tricuspid Atresia** | Complete occlusion of tricuspid valve orifice | Right-to-Left (atrial level) | Hypoplastic RV, Left ventricular hypertrophy |
| **Truncus Arteriosus** | Failure of truncus to divide | Right-to-Left | Combined ventricular hypertrophy |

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
