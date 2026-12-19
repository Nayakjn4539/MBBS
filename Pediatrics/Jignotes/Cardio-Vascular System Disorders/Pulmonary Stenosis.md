---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 346
---

# Pulmonary Stenosis

Pulmonary Stenosis (PS) is a congenital heart defect characterized by an obstruction to blood flow from the right ventricle to the pulmonary artery. 

#### Anatomical Classification
The obstruction can occur at multiple levels within the right ventricular outflow tract:
*   **Valvar**: At the level of the pulmonary valve (most common).
*   **Subvalvar (Infundibular)**: Below the valve.
*   **Supravalvar / Peripheral**: Above the valve or in the main right/left branches.

> [!warning] Diagram Alert
> Anatomical levels of Pulmonary Stenosis (Valvar, Subvalvar, Supravalvar) with associated pressure gradients

#### Pathophysiology and Hemodynamics
*   **Pressure Overload**: The narrow pulmonary valve impedes forward flow, causing the right ventricle to increase its systolic pressure to maintain normal pulmonary blood flow.
*   **Hypertrophy**: This chronic pressure overload leads to concentric right ventricular hypertrophy without an initial increase in chamber size. 
*   **Right Atrial Changes**: In severe cases, the hypertrophied right ventricle becomes stiff (reduced compliance), causing an increase in right atrial pressure to fill the ventricle, resulting in a prominent 'a' wave in the [[jugular venous pulse]].
*   **Right-to-Left Shunt**: If the foramen ovale is patent, severe right-sided pressures can force a right-to-left shunt at the atrial level, leading to central cyanosis.
*   **Duct-Dependent Circulation**: In neonates with critical/severe pulmonary stenosis, pulmonary blood flow relies entirely on the arterial duct ([[patent ductus arteriosus]]). Closure of the duct leads to abrupt hypoxia, acidosis, and rapid clinical deterioration.

#### Clinical Features
**Symptoms**
*   **Mild to Moderate PS**: Typically asymptomatic. Often detected during routine evaluation. May improve spontaneously with growth in some infants.
*   **Severe PS**: Presents with dyspnea on exertion, fatigue, palpitation, and sometimes chest pain.
*   **Neonatal Presentation**: Critical PS presents in the newborn period with severe [[Cyanosis in newborn|cyanosis]] once the arterial duct begins to close.

**Physical Signs**
*   **General**: Look for dysmorphic features of Noonan syndrome (often associated with dysplastic pulmonary valves). Cyanosis and clubbing may be seen if an atrial right-to-left shunt is present.
*   **Palpation**: Left parasternal heave (due to right ventricular hypertrophy). A systolic thrill is palpable in the second left intercostal space and suprasternal notch.
*   **Auscultation**:
    *   **Murmur**: A harsh ejection systolic murmur (diamond-shaped) heard best in the pulmonary area (left second interspace) radiating to the back. The duration and peak of the murmur indicate severity (later peak = more severe).
    *   **Heart Sounds**: The first heart sound (S1) is normal. The second heart sound (S2) is widely split (due to prolonged right ventricular emptying) with a soft and delayed pulmonary component (P2). 
    *   **Click**: A pulmonary ejection click is audible just before the murmur during expiration and characteristicly disappears or becomes softer during inspiration.
    *   **Added Sounds**: A fourth heart sound (S4) may be heard in severe stenosis. A right ventricular third sound (S3) or [[tricuspid regurgitation]] may appear if the right ventricle fails.

#### Valvar vs. Infundibular Pulmonary Stenosis
| Feature | Valvar Pulmonary Stenosis | Infundibular Pulmonary Stenosis |
| :--- | :--- | :--- |
| **Pulmonary Ejection Click** | Present (decreases on inspiration) | Absent |
| **Post-stenotic dilatation on X-ray** | Present | Absent |
| **Murmur Maximum Intensity** | 2nd left intercostal space | Lower (3rd–4th left intercostal space) |

*Table data derived from sources*

#### Investigations
*   **Electrocardiogram (ECG)**: Shows right axis deviation and right ventricular hypertrophy (pure 'R' or 'qR' wave in V1 indicates systolic overload). In severe cases, P pulmonale (indicating right atrial enlargement) and partial right bundle branch block may be present.
*   **Chest X-Ray**: Heart size is typically normal. A characteristic bulge around the left hilum indicates post-stenotic dilatation of the main pulmonary artery. Oligaemic lung fields (decreased pulmonary vascular markings) are seen in severe cases.
*   **Echocardiography**: Confirms the diagnosis, outlines valve morphology, and estimates the pressure gradient and severity using Doppler ultrasound. 

#### Management
*   **Neonates (Duct-Dependent)**: Requires immediate resuscitation and continuous prostaglandin E infusion to maintain patency of the arterial duct for pulmonary blood flow.
*   **Catheter Intervention**: Transcatheter balloon valvuloplasty is the treatment of choice for typical valvar PS. It provides excellent relief of obstruction and has a low requirement for re-intervention.
*   **Surgical Management**: Open surgical valvotomy or valve replacement is rarely needed in childhood. It is primarily indicated for patients with Noonan syndrome who possess severely thickened and dysplastic valves that do not respond to balloon dilatation. 

> **Mnemonic for the Clinical Signs of Valvar Pulmonary Stenosis: "P-S-P-S"**
> *   **P**rominent 'a' wave in JVP & **P**ost-stenotic dilatation (on CXR)
> *   **S**plit S2 (wide) with Soft and delayed P2
> *   **P**ulmonary Ejection Click (decreases on inspiration)
> *   **S**ystolic murmur (Ejection type, radiating to the back)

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
