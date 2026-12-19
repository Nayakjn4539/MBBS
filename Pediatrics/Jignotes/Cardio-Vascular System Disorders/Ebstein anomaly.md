---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 339
---

# Ebstein anomaly

### **Pathophysiology and Anatomy**
Ebstein anomaly is a rare congenital malformation of the heart characterized by the downward (apical) displacement of the septal and posterior leaflets of the tricuspid valve into the right ventricle. 

*   **Anatomical Changes:** The displacement of the valve annulus divides the right ventricle into two parts: a proximal atrialized right ventricle (which functions identically to the right atrium) and a smaller, distal functional right ventricle.
*   **Hemodynamic Consequences:** The structural defect leads to mild to gross [[tricuspid regurgitation]] and massive enlargement of the right atrium. 
*   **Shunting:** The condition is almost always associated with a [[patent foramen ovale]] or an atrial septal defect (ASD). Due to the elevated pressure in the right atrium and the obstructed forward flow, unoxygenated blood shunts from right-to-left across the atrial septum, leading to [[Cyanosis in newborn|cyanosis]].
*   **Maternal Association:** There is a well-documented association between maternal [[Lithium]] use during pregnancy and the development of this anomaly.

> [!warning] Diagram Alert
> anatomical comparison of a normal heart versus Ebstein anomaly showing the downward displacement of the tricuspid valve, the atrialized right ventricle, and the grossly enlarged right atrium

### **Clinical Features**
The clinical presentation is highly variable and depends on the severity of the valve displacement and the degree of tricuspid regurgitation. Severe cases may present in utero with massive cardiomegaly impairing lung development, or in the neonatal period with profound cyanosis.

*   **Symptoms:**
    *   Cyanosis (often progressive as right-sided pressures increase).
    *   Fatigue, dyspnea, and effort intolerance.
    *   History of paroxysmal attacks of tachycardia or palpitations.
*   **Signs:**
    *   **Inspection/Palpation:** The precordium is typically quiet. [[Clubbing]] of the fingers may be present due to chronic hypoxia.
    *   **Auscultation:** 
        *   **Heart Sounds:** The first heart sound (S1) is split, but the tricuspid component may be soft or inaudible. The second heart sound (S2) is widely split with a soft pulmonic component (P2). 
        *   **Additional Sounds:** A right ventricular third heart sound (S3) and/or a right atrial fourth heart sound (S4) are frequently audible, producing a characteristic triple or quadruple rhythm (gallop rhythm). A mid-systolic click from the abnormal tricuspid valve may be heard.
        *   **Murmurs:** A mid-systolic ejection murmur or a loud pansystolic murmur at the lower left sternal edge (due to tricuspid regurgitation). A short delayed diastolic murmur may also be heard.

### **Investigations**

#### **Electrocardiogram (ECG)**
The ECG findings are often highly characteristic and diagnostic:
*   Tall, notched P waves indicating massive right atrial enlargement (P pulmonale).
*   Right bundle branch block (RBBB) pattern, characteristically with a low-voltage R wave in lead V1 (typically less than 7 mm).
*   Pre-excitation changes: Short PR interval and a delta wave, indicative of associated Wolff-Parkinson-White syndrome (WPW), which occurs due to a high prevalence of right-sided accessory pathways.

#### **Chest X-Ray**
*   Marked cardiomegaly yielding a classic "globular" or "box-shaped" cardiac silhouette. This is primarily due to massive right atrial enlargement.
*   The pulmonary vascularity is typically reduced (oligaemic lung fields) because of decreased forward flow into the pulmonary artery.

#### **Echocardiography**
*   The definitive diagnostic modality.
*   Confirms the downward displacement of the septal leaflet of the tricuspid valve.
*   Allows quantification of the size of the atrialized right ventricle, the severity of tricuspid regurgitation, and the degree of right-to-left atrial shunting.

### **Management**

#### **Medical Management**
*   **Arrhythmia Control:** Management of tachyarrhythmias (such as supraventricular tachycardia) using anti-arrhythmic medications. 
*   **Intervention:** Radiofrequency ablation is frequently required to eliminate accessory pathways associated with Wolff-Parkinson-White syndrome.

#### **Surgical Management**
Surgical intervention is indicated for symptomatic patients or to prevent long-term right ventricular failure.
*   **Definitive Repair:** The surgical goal is to obliterate the atrialized right ventricle and repair the incompetent valve. 
*   **Cone Repair:** The cone repair is currently the preferred surgical technique. It involves the extensive mobilization of the displaced tricuspid leaflets to construct a funnel-like (cone) valve at the true anatomic annulus.
*   Early repair is increasingly advocated, even in mildly symptomatic patients, to facilitate proper right ventricular remodeling and preserve ventricular function.

### **Mnemonic for Ebstein Anomaly**
**EBSTEIN**
*   **E**nlarged right atrium (box-shaped heart)
*   **B**ypass tracts (high risk of Wolff-Parkinson-White syndrome)
*   **S**oft P2 and widely split S2
*   **T**ricuspid regurgitation
*   **E**CG shows RBBB and peaked P waves
*   **I**ntra-atrial shunt (atrial septal defect or patent foramen ovale)
*   **N**eonatal presentation with severe cyanosis (in extreme cases)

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
