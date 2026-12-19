---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 174
---

# Concepts of Preload and Afterload

### Preload

**Definition & Concept:**
Preload refers to the degree to which the myocardium is stretched before it contracts. It is the initial resting length of the cardiac muscle fiber prior to systole. Clinically, it is best represented by the end-diastolic volume (EDV) or end-diastolic pressure (EDP) of the ventricle. In the right heart, preload is reflected by the central venous pressure or mean right atrial pressure.

**Frank-Starling Law of the Heart:**
The core principle governing preload is the Frank-Starling mechanism. It states that the force of contraction of the [[cardiac muscle]] is directly proportional to its initial length, within physiological limits. 
*   When [[venous return]] increases, the ventricles fill with a larger volume of blood, stretching the myocardial fibers. 
*   This stretching optimizes the overlap between [[actin]] and [[myosin]] filaments, resulting in a more forceful contraction and a larger stroke volume. 
*   This volume-dependent regulation of [[cardiac output]] is termed heterometric autoregulation.

**Factors Increasing Preload:**
*   **Increased [[Blood Volume Measurement|blood volume]]**: (e.g., via fluid administration or renal fluid retention).
*   **Increased venous return**: Facilitated by the skeletal muscle pump (during exercise) and the respiratory pump (changes in intrathoracic pressure).
*   **Increased venomotor tone**: Sympathetic stimulation constricts capacitance vessels (veins), pushing more blood toward the heart.
*   **Atrial systole**: The "atrial kick" significantly contributes to final ventricular filling (end-diastolic volume).

### Afterload

**Definition & Concept:**
Afterload is the resistance or impedance against which the ventricle must expel blood during systole. It is the load that the heart muscle must overcome to open the semilunar valves and eject the stroke volume.

**Determinants of Afterload:**
*   **Peripheral vascular resistance**: The primary determinant for the left ventricle. Constriction of arterioles drastically increases the resistance blood faces when leaving the heart.
*   **Aortic pressure**: Higher mean arterial pressure requires the ventricle to generate higher pressures to open the aortic valve.
*   **Blood viscosity**: Increased thickness of blood increases resistance to flow.
*   **Aortic valve pathology**: Conditions like [[aortic stenosis]] create a fixed anatomical obstruction, severely increasing the afterload.

**Effect on Cardiac Function:**
If afterload increases without a compensatory increase in preload or myocardial contractility, the stroke volume will decrease. The heart possesses an intrinsic mechanism to partially compensate for acute increases in afterload by increasing contractility, a phenomenon known as the #ininov26 ==Anrep effect==^[Unlike the immediate Frank-Starling mechanism (which acts almost instantly via sarcomere stretch), the Anrep effect builds up gradually over about **10 to 15 minutes**. A sudden rise in afterload causes an initial increase in end-systolic volume and wall stress. It adjusts contractility independently of changes in initial preload (muscle stretch) or heart rate.] or homometric autoregulation^[It adjusts contractility independently of changes in initial preload (muscle stretch) or heart rate].

---

### Comparison of Preload and Afterload

| Feature | Preload | Afterload |
| :--- | :--- | :--- |
| **Definition** | Stretch of the ventricular muscle prior to contraction | Resistance against which the ventricle pumps blood |
| **Clinical Indicator** | End-diastolic volume / Central venous pressure | Mean arterial pressure / Total peripheral resistance |
| **Effect on Stroke Volume** | Directly proportional (↑ Preload = ↑ Stroke Volume) | Inversely proportional (↑ Afterload = ↓ Stroke Volume) |
| **Cardiac Adaptation** | Heterometric autoregulation (Frank-Starling law) | Homometric autoregulation (Anrep effect) |
| **Pathological Overload** | Leads to eccentric hypertrophy (chamber dilation) | Leads to concentric hypertrophy (wall thickening) |

---

### Clinical Significance and Pathophysiology

**1. [[Heart Failure]] and Ventricular Remodeling**
*   **Volume Overload (High Preload):** Conditions like [[aortic regurgitation]] chronically increase preload. The heart compensates via eccentric hypertrophy (dilation of the ventricular cavity), which ultimately increases ventricular wall stress and can precipitate heart failure.
*   **Pressure Overload (High Afterload):** Conditions like chronic [[Systemic hypertension|hypertension]] or aortic stenosis force the heart to pump against high resistance. This results in concentric hypertrophy (thickening of the ventricular walls without cavity dilation). Over time, the stiff, thickened muscle causes diastolic dysfunction.

**2. Pharmacological Manipulation**
*   **Diuretics:** Reduce total blood volume, thereby decreasing venous return and safely lowering preload in congested states like [[Hemodynamic Pulmonary Edema|pulmonary edema]].
*   **ACE Inhibitors:** Act as potent vasodilators that decrease both preload (via venodilation) and afterload (via arteriolar dilation), effectively reducing the workload of a failing heart.
*   **Nitrates:** Primarily act as venodilators to reduce preload, relieving myocardial oxygen demand in [[angina pectoris]].

---
> **Mnemonic for Preload vs. Afterload:**
> *   **P**reload = **P**our in (The volume of blood *pouring into* the heart, stretching the fibers).
> *   **A**fterload = **A**gainst (The resistance the heart must pump *against* to eject blood).
---

> [!warning] Diagram Alert
> pressure-volume loop showing normal cardiac cycle and the specific effects of increased preload shifting the right border outward and increased afterload raising the top border of the loop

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
