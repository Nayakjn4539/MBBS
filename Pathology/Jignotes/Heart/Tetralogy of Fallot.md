---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 398
---

# Tetralogy of Fallot

### Tetralogy of Fallot (TOF)

[[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]] is the most common form of [[Congenital Heart disease#Cyanotic Congenital Heart Disease|cyanotic congenital heart disease]] and is classically characterized by a right-to-left shunt of blood within the heart. 

*(Please note: While the provided sources establish TOF's classification as a right-to-left shunt, its association with pulmonary stenosis, and its genetic link to the 22q11.2 deletion, the specific anatomical breakdown of the four defects, detailed hemodynamics, and clinical signs provided below are derived from standard external medical knowledge and should be independently verified.)*

#### Genetic Associations and Etiology
Tetralogy of Fallot has a strong genetic component and is frequently associated with specific chromosomal abnormalities. 
*   It is classically linked to a chromosome 22q11.2 deletion. 
*   This deletion is responsible for abnormal development of the 4th branchial arch and the derivatives of the 3rd and 4th pharyngeal pouches.
*   It is a hallmark cardiac defect in [[DiGeorge syndrome]].

**Mnemonic: CATCH 22** (For features of chromosome 22q11.2 deletion syndromes)
| Letter | Clinical Feature |
| :--- | :--- |
| **C** | Cleft lip / Cleft palate |
| **A** | Abnormal facies |
| **T** | Thymic hypoplasia (leading to T-cell deficiency) |
| **C** | Cardiac defects (specifically **Tetralogy of Fallot**) |
| **H** | [[Hypocalcemia]] (due to parathyroid hypoplasia) |

#### The Four Classical Anatomical Defects
The condition is termed a "tetralogy" because it consists of four coexisting structural anomalies in the heart. [[Pulmonary stenosis]] is the driving obstructive component of this condition.

**Mnemonic: PROVe**
*   **P** - **Pulmonary stenosis**: Narrowing of the right ventricular outflow tract (subvalvular, valvular, or supravalvular). This is the primary determinant of the severity of the disease.
*   **R** - **Right ventricular hypertrophy**: Thickening of the muscular wall of the right ventricle, developing secondary to the high pressure required to pump blood against the stenotic pulmonary tract.
*   **O** - **Overriding aorta**: The aorta is shifted slightly to the right and lies directly above the [[ventricular septal defect]].
*   **V** - **Ventricular septal defect (VSD)**: A large hole between the right and left ventricles.

> [!warning] Diagram Alert
> anatomical drawing showing the four cardiac defects of tetralogy of fallot pulmonary stenosis right ventricular hypertrophy overriding aorta and ventricular septal defect

#### Pathophysiology and Hemodynamics
*   **Right-to-Left Shunt:** Due to the pulmonary stenosis, resistance to blood flow into the pulmonary artery is extremely high. Deoxygenated blood from the right ventricle is therefore pushed through the ventricular septal defect into the overriding aorta, mixing with oxygenated blood.
*   **Severity of Cyanosis:** The degree of the right-to-left shunt—and therefore the severity of cyanosis—is directly proportional to the severity of the pulmonary stenosis. 

#### Clinical Features
*   **Cyanosis:** Bluish discoloration of the skin and mucous membranes, often present from birth or developing within the first year of life.
*   **Tet Spells (Hypoxic Spells):** Sudden, severe episodes of deep cyanosis and hypoxia, usually triggered by crying, feeding, or agitation (which increase pulmonary vascular resistance or increase oxygen demand).
*   **Squatting:** Older infants and children often instinctively squat during a Tet spell. Squatting kinks the femoral arteries, which increases peripheral systemic vascular resistance. This forces more blood to flow into the pulmonary artery rather than across the VSD, thereby temporarily improving oxygenation.
*   **Clubbing:** Bulbous enlargement of the ends of the fingers and toes, developing as a compensatory mechanism to chronic tissue hypoxia.
*   **Heart Murmur:** A harsh systolic ejection murmur is typically heard at the left upper sternal border, primarily originating from the pulmonary stenosis (not the VSD).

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
