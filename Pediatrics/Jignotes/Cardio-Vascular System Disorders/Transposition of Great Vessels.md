---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 340
---

# Transposition of Great Vessels

### Transposition of Great Vessels (TGA)

Transposition of the great arteries (TGA) is the most common cause of cyanotic [[congenital heart disease]] presenting at birth (within the first 24 hours of life). It is characterized by ventriculoarterial discordance, where the aorta arises from the right ventricle and the pulmonary artery arises from the left ventricle. In the classic form (D-TGA), the aorta lies anterior and to the right of the pulmonary artery. 

#### Pathophysiology and Hemodynamics
In normal physiology, the systemic and pulmonary circulations function in series. In TGA, they function as two parallel, independent circulations,:
*   **Systemic circuit:** Deoxygenated blood from the body returns to the right atrium, enters the right ventricle, and is pumped directly back into the systemic circulation via the aorta.
*   **Pulmonary circuit:** Oxygenated blood from the lungs returns to the left atrium, enters the left ventricle, and is pumped back to the lungs via the pulmonary artery.

Because oxygenated pulmonary venous blood recirculates only in the lungs and deoxygenated systemic venous blood recirculates only in the body, **survival is absolutely dependent on the mixing of blood** between the two circuits. This mixing can occur at the atrial level (via a [[patent foramen ovale]] or atrial septal defect), the ventricular level (via a [[ventricular septal defect]]), or the great vessel level (via a [[patent ductus arteriosus]]). 

> [!warning] Diagram Alert
> flowchart showing the two parallel independent circulations in transposition of great vessels compared to normal in-series circulation

#### Classification and Clinical Features
TGA is broadly classified based on the presence or absence of a ventricular septal defect (VSD).

| Feature | TGA with Intact Ventricular Septum (IVS) | TGA with Ventricular Septal Defect (VSD) |
| :--- | :--- | :--- |
| **Mixing** | Poor (relies mainly on the patent foramen ovale). | Better (due to the presence of the VSD). |
| **Onset of Symptoms** | Rapid deterioration within the first few days of life. | Slower onset, congestive [[heart failure]] develops around 4 to 10 weeks of age as pulmonary vascular resistance drops. |
| **Cyanosis** | Severe and prominent at birth. | Mild to moderate; oxygen saturations may be in the low 90s initially. |
| **Auscultation** | Normal S1, single S2. Insignificant (grade 1-2) ejection systolic murmur. | Normal S1, single or normally split S2. Grade II-IV ejection systolic murmur, S3 gallop, or mid-diastolic rumble. |

*Note: TGA with VSD can also be associated with [[pulmonary stenosis]], which presents similarly to [[Pediatrics/Jignotes/Cardio-Vascular System Disorders/Tetralogy of fallot|Tetralogy of fallot]] but with more intense cyanosis.*

#### Investigations
*   **Chest X-Ray (CXR):** Classically shows an "egg-on-side" appearance. There is a narrow superior mediastinum due to the abnormal anteroposterior relationship of the great vessels and a lack of normal thymic tissue. Lung vascularity may be increased, decreased, or normal depending on associated defects.
*   **Electrocardiogram (ECG):** Shows right axis deviation and right ventricular hypertrophy. If a large VSD is present, biventricular or left ventricular hypertrophy may be seen.
*   **Echocardiography:** This is the diagnostic modality of choice. It confirms ventriculoarterial discordance and defines the patency of the ductus arteriosus, the adequacy of the foramen ovale, coronary artery anatomy, and the presence of any VSD.

#### Management
TGA is a duct-dependent cardiac lesion, making it a medical emergency requiring rapid stabilization and coordinated surgical intervention.

**1. Immediate Medical Management**
*   **Prostaglandin E1 (PGE1) Infusion:** Initiated urgently (starting at 50–100 ng/kg/minute) to maintain the patency of the ductus arteriosus. If the infant's condition improves, the dose can be reduced to 5–10 ng/kg/minute.
*   *Side Effect Warning:* PGE1 frequently causes apnea; the patient may require intubation and mechanical ventilation. 
*   Avoid excess oxygen administration initially, as it can encourage ductal closure.

**2. Interventional Management**
*   **Balloon Atrial Septostomy (Rashkind procedure):** If mixing is inadequate and the infant remains severely hypoxic, this procedure is performed under echocardiographic guidance. A special balloon catheter is advanced through the umbilical or femoral vein into the right atrium, passed across the foramen ovale into the left atrium, inflated, and sharply pulled back to tear the atrial septum. This creates an unrestrictive atrial communication, allowing for life-saving intercirculatory mixing and relief of left atrial pressure.

**3. Definitive Surgical Management**
*   **Arterial Switch Operation:** The current treatment of choice. The aorta and pulmonary artery are transected and switched to their anatomically correct ventricles (neo-aorta to LV, neo-pulmonary artery to RV). The coronary arteries are also carefully translocated to the neo-aortic root. 
*   *Timing is critical:* For TGA with IVS, the surgery must be performed within the first 1 to 4 weeks of life. If delayed, the left ventricle "detrains" (loses muscle mass) due to pumping against the low-resistance pulmonary circulation and will fail if suddenly asked to support the high-resistance systemic circulation.
*   *For TGA with VSD:* The switch operation and VSD closure should be done within 2 to 3 months. Delaying surgery carries a high risk of developing accelerated pulmonary vascular obstructive disease ([[Heart Disease in Pregnancy#Eisenmenger Syndrome|Eisenmenger syndrome]]).
*   *Historical/Alternative Surgeries:* The Senning operation or Mustard procedure (atrial switch operations) were used previously. These are generally avoided now because the right ventricle remains the systemic ventricle, leading to late heart failure, severe [[tricuspid regurgitation]], and atrial arrhythmias.

#### Long-Term Complications
Even following a successful arterial switch operation (which boasts a >90% 20-year survival rate), patients require lifelong cardiologic follow-up. Long-term concerns include:
1.  **Aortic root dilation** and subsequent [[aortic regurgitation]].
2.  **Right ventricular outflow tract obstruction**.
3.  **Silent coronary artery occlusion** (due to the translocation of coronary arteries during the switch).

**Mnemonic to remember TGA basics:** 
**TGA**
*   **T**wo parallel circulations
*   **G**ive [[Prostaglandins]] (PGE1) immediately
*   **A**rterial switch operation is the cure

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
