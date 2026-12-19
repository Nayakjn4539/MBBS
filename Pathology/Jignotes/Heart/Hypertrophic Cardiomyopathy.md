---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 427
---

# Hypertrophic Cardiomyopathy

### Definition
Hypertrophic cardiomyopathy (HCM) is a primary genetic myocardial disease characterized by massive myocardial hypertrophy, usually without ventricular dilation, which results in significant diastolic dysfunction. 

### Etiology and Genetics
*   **Inheritance:** Most cases are inherited as an **autosomal dominant** trait.
*   **Mutations:** The condition is primarily caused by genetic mutations in sarcomere proteins.
*   **Common Genes Involved:** 
    *   Beta myosin heavy chain (most common mutation).
    *   Myosin binding protein C.
    *   Cardiac troponin-T and cardiac troponin-I.

### Pathophysiology
The core functional defect in HCM is **diastolic dysfunction** (the ventricle cannot fill properly during diastole) due to a massively thickened and stiff left ventricle.
*   **Reduced Cardiac Output:** The reduced chamber size and poor compliance of the hypertrophied ventricle lead to impaired diastolic filling and a reduced stroke volume.
*   **Dynamic Outflow Obstruction:** Approximately 25% of patients develop dynamic obstruction to the left ventricular outflow tract (LVOT). This occurs because the anterior mitral leaflet moves toward the massive ventricular septum during systole, a phenomenon known as **systolic anterior motion**.
*   **Myocardial Ischemia:** Despite the absence of coronary artery disease, the massively increased muscle mass, high ventricular chamber pressure, and fibrotic narrowing of small intramural arteries cause focal myocardial ischemia.

### Morphology
#### Gross Features
*   **Asymmetric septal hypertrophy:** The classic pattern involves disproportionate thickening of the ventricular septum relative to the left ventricular free wall. Only about 10% of cases show concentric and symmetrical hypertrophy.
*   **"Banana-like" configuration:** On longitudinal sectioning, the normally round-to-ovoid left ventricular cavity is compressed into a slit-like or banana shape by the bulging ventricular septum.
*   **Endocardial plaques:** The left ventricular outflow tract often exhibits a fibrous endocardial plaque and thickening of the anterior mitral leaflet due to constant systolic contact between them.

> [!warning] Diagram Alert
> cross section of the heart demonstrating asymmetric septal hypertrophy bulging into the left ventricular cavity creating a banana like configuration

#### Microscopic Features
The histological triad of HCM includes:
1.  **Massive myocyte hypertrophy:** Transverse myocyte diameters frequently exceed 40 µm, compared to the normal size of approximately 15 µm.
2.  **Myofiber disarray:** There is a haphazard, "helter-skelter" arrangement of bundles of myocytes, individual myocytes, and contractile elements within the sarcomeres.
3.  **Interstitial and replacement [[fibrosis]]**.
4.  **Vascular changes:** Fibrotic narrowing of small intramural arteries is frequently observed.

### Clinical Features
*   **Exertional dyspnea:** Caused by compromised [[cardiac output]] combined with a secondary increase in pulmonary venous pressure.
*   **[[Syncope]] with exercise:** Arises due to subaortic hypertrophy resulting in functional [[aortic stenosis]] and dynamic LVOT obstruction.
*   **Harsh systolic ejection murmur:** Detected on auscultation, caused by the ventricular outflow obstruction.
*   **[[Sudden cardiac death]]:** HCM is one of the most common causes of sudden, otherwise unexplained death in young athletes, typically triggered by fatal [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]].

| Clinical Feature | Underlying Mechanism |
| :--- | :--- |
| **Dyspnea** | Impaired diastolic filling and elevated pulmonary venous pressure |
| **Syncope** | Dynamic left ventricular outflow tract obstruction |
| **Angina** | Massive muscle mass outgrowing blood supply combined with narrowed intramural arteries |
| **Sudden Death** | Fatal ventricular arrhythmias due to myocardial irritability |

> **Mnemonic:** Remember **SAD** for the classic clinical presentation of HCM!
> **S** - Syncope
> **A** - Angina / Arrhythmias
> **D** - Dyspnea (and Sudden Death)

### Complications
*   **Ventricular arrhythmias** (leading to sudden death).
*   **[[Atrial fibrillation]]** (due to left atrial enlargement from elevated filling pressures).
*   **Mural thrombus** formation (secondary to atrial fibrillation) leading to embolization and potential [[Stroke and Rheumatic Heart Disease|stroke]].
*   Intractable cardiac failure.

### Management Principles
*   **Pharmacologic:** Beta-adrenergic blockade to decrease heart rate and contractility, which gives the ventricle more time to fill during diastole.
*   **Devices:** Implantable cardioverter defibrillators (ICDs) are warranted for patients at high risk for ventricular arrhythmias.
*   **Interventions:** Surgical excision of septal muscle (myectomy) or catheter-based infusion of alcohol to induce controlled septal infarction (alcohol septal ablation) can relieve the outflow obstruction.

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
