---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 188
---

# Blood Pressure

### Definitions and Key Parameters

Blood pressure (BP) is the lateral pressure exerted by the column of blood on the arterial wall. 

*   **Systolic blood pressure**: The maximum pressure exerted in the arteries during ventricular systole. Normal range is typically 100 to 140 mm Hg.
*   **Diastolic blood pressure**: The minimum pressure in the arteries during ventricular diastole. Normal range is 60 to 79 mm Hg.
*   **Pulse pressure**: The difference between the systolic blood pressure and the diastolic blood pressure. It is primarily determined by stroke volume and arterial compliance.
*   **Mean arterial pressure (MAP)**: The average pressure driving blood through the systemic circulation during the entire cardiac cycle. It is approximated by the formula: MAP = Diastolic BP + 1/3 Pulse Pressure.

**Table: Classification of Adult Blood Pressure (Based on Diastolic Levels)**

| Category | Diastolic Pressure (mm Hg) |
| :--- | :--- |
| Normal | 60 to 79 |
| Prehypertension | 80 to 89 |
| Mild Hypertension | 90 to 104 |
| Moderate Hypertension | 105 to 115 |

### Determinants of Blood Pressure

Systemic blood pressure is determined by the fundamental hemodynamic equation: 
**MAP = [[Cardiac Output]] (CO) × Total Peripheral Resistance (TPR)**.
Any physiological change in blood volume, heart rate, myocardial contractility, or vascular tone will directly influence these parameters to alter blood pressure.

---

### Regulation of Blood Pressure

The body maintains tight homeostatic control over blood pressure through mechanisms operating over varying time scales: seconds (neural), hours (intermediate), and days (renal/hormonal).

#### 1. Short-Term Regulation (Neural Mechanisms)
These mechanisms respond within seconds to adjust blood pressure via the [[autonomic nervous system]].

*   **[[Baroreceptor Reflex]]**: Operates most effectively when MAP is between 60 and 200 mm Hg. It is the critical first line of defense for BP control.
    *   **Sensors**: High-pressure baroreceptors are stretch receptors located in the carotid sinus and the aortic arch.
    *   **Afferent Pathway**: Signals travel via the [[glossopharyngeal nerve]] (CN IX) from the carotid sinus and the vagus nerve (CN X) from the aortic arch to the nucleus tractus solitarius (NTS) in the medulla oblongata.
        *   *Mnemonic for Afferent Nerves:* **A**ortic arch uses **A**lways **X** (Vagus); **C**arotid sinus uses **C**ranial **IX**.
    *   **Integration and Efferent Response**: An increase in BP stretches the receptors, increasing their firing rate. This input stimulates the cardioinhibitory center and inhibits the vasomotor center located in the rostral ventrolateral medulla (RVLM).
    *   **Result**: Increased parasympathetic (vagal) tone and decreased sympathetic tone lead to [[bradycardia]], decreased cardiac contractility, and vasodilation, effectively lowering blood pressure.
*   **[[Chemoreceptor Reflex]]**: Operates primarily when MAP falls between 40 and 100 mm Hg.
    *   Triggered by local hypoxia (decreased pO2), hypercapnia (increased pCO2), or acidosis (increased H+).
    *   Excites the vasomotor center to cause robust vasoconstriction, which raises blood pressure to restore perfusion.
*   **[[CNS Ischemic Response]]**: Operates when MAP falls dangerously low (< 40 mm Hg).
    *   Activated by severe cerebral ischemia and hypercapnia within the vasomotor center itself.
    *   Known as the "last-ditch stand" pressure control mechanism.
    *   Produces a massive, life-saving sympathetic discharge leading to intense vasoconstriction to preserve cerebral blood flow at the expense of peripheral tissues.

> [!warning] Diagram Alert
> neural pathways of the baroreceptor reflex highlighting the carotid sinus, aortic arch, cranial nerves IX and X, and medullary centers

#### 2. Intermediate Regulation (Minutes to Hours)
*   **Capillary fluid shift mechanism**: Alterations in capillary hydrostatic pressure cause fluid to shift between the intravascular space and the interstitial space to regulate circulating volume.
*   **Stress relaxation**: Smooth muscle in blood vessels (especially veins) adapts to increased stretch over time by relaxing, thereby increasing capacity and reducing pressure.

#### 3. Long-Term Regulation (Renal and Hormonal Mechanisms)
These mechanisms operate over days to weeks and primarily target [[Blood Volume Measurement|blood volume]].

*   **[[Renin-Angiotensin-Aldosterone System]] (RAAS)**:
    *   A drop in renal perfusion pressure causes the release of renin from the juxtaglomerular apparatus.
    *   Renin catalyzes the formation of [[Angiotensin|Angiotensin I]], which is converted to Angiotensin II by angiotensin-converting enzyme (ACE).
    *   Angiotensin II is a potent vasoconstrictor and triggers the release of [[aldosterone]] from the [[adrenal cortex]], which promotes renal sodium and water reabsorption, thereby expanding ECF volume and raising BP.
*   **[[Antidiuretic Hormone|Vasopressin]] / Anti-diuretic hormone (ADH)**:
    *   Released from the posterior pituitary in response to hyperosmolarity or severe hypotension (sensed by baroreceptors).
    *   Causes intense vasoconstriction and increases renal water reabsorption via [[aquaporins]] in the collecting ducts.
*   **[[Atrial Natriuretic Peptide]] (ANP)**:
    *   Released from atrial myocytes in response to increased stretch (volume expansion).
    *   Promotes renal sodium excretion (natriuresis) and water excretion (diuresis) while causing mild vasodilation to lower blood pressure.

---

### Pathophysiology of Blood Pressure

#### [[Cardiovascular Diseases|Hypertension]]
Defined as a sustained elevation in systemic arterial pressure.
*   **Primary (Essential) Hypertension**: Accounts for approximately 88% of hypertensive cases. The exact cause is unknown, but it is often linked to chronically increased sympathetic tone, obesity, genetics, and diet.
*   **Secondary Hypertension**: Caused by identifiable underlying pathologies, such as [[Renal Artery Stenosis]] (renovascular hypertension), [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] (catecholamine-secreting tumor), [[Cushing syndrome]], or primary aldosteronism (Conn's syndrome).
*   **Complications**: Chronic hypertension forces the heart to pump against a high afterload, leading to concentric ventricular hypertrophy. It greatly increases the risk for [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], and renal failure.

#### Hypotension
Abnormally low blood pressure, which can compromise tissue perfusion.
*   **Acute Hypotension**: Often seen in states of [[hypovolemic shock]] (e.g., severe hemorrhage) or [[cardiogenic shock]].
*   **Orthostatic hypotension**: A sudden, profound drop in blood pressure upon standing. It is commonly caused by a failure of the baroreceptor reflex to elicit necessary sympathetic compensation or overall sympathetic insufficiency (such as in autonomic neuropathy or multiple system atrophy).

> [!warning] Diagram Alert
> flowchart showing the short-term, intermediate, and long-term regulatory mechanisms of blood pressure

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
