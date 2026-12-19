---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 37
---

# Cardiovascular Changes during Pregnancy

### Anatomical Changes in the Heart
During pregnancy, the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] undergoes profound anatomical and functional adaptations to meet the increased metabolic demands and maximize oxygen delivery to the fetus.

*   **Displacement:** Due to the progressive elevation of the diaphragm by the enlarging gravid uterus, the [[heart]] is pushed upwards and outwards, with a slight rotation to the left.
*   **Apex Beat:** The apex beat is shifted to the 4th intercostal space, approximately 2.5 cm outside the midclavicular line. 
*   **Structural Remodeling:** Normal pregnancy induces a physiological spherical remodeling (eccentric hypertrophy) of the left ventricle, representing cardiac plasticity to accommodate increased volume without causing high-output pathological states. 
*   **Imaging:** 
    *   *Chest X-ray:* May show mild apparent cardiomegaly due to positional displacement.
    *   *Echocardiography:* Demonstrates increased left ventricular end-diastolic diameter, as well as increased left and right atrial diameters. The left ventricular ejection fraction (LVEF) remains normal.

### Hemodynamic Adaptations

> [!warning] Diagram Alert
> Graph plotting the progressive physiological changes in Cardiac Output, Heart Rate, and Stroke Volume across the three trimesters of pregnancy

Pregnancy induces a hypervolemic state that peaks around 28-32 weeks. This leads to marked alterations in vascular and cardiac hemodynamics.

| Hemodynamic Parameter | Non-pregnant State | Pregnancy (Near Term) | Expected Change |
| :--- | :--- | :--- | :--- |
| **[[Cardiac output]]** | 4.5 L/min | 6.26 L/min | **+ 40 to 50%** |
| **Stroke volume** | 65 mL | 75 mL | **+ 27%** |
| **Heart rate** | 70 bpm | 85 bpm (increases by 10-15 bpm) | **+ 17%** |
| **Systemic vascular resistance (SVR)** | Normal | Decreased | **- 21%** |
| **Pulmonary vascular resistance (PVR)** | Normal | Decreased | **- 34%** |
| **Venous pressure (femoral)** | 10 cm H2O | 20–25 cm H2O | **+ 100%** |
| **Colloid oncotic pressure** | 20 mm Hg | 18 mm Hg | **- 14%** |
| **Pulmonary capillary wedge pressure (PCWP)** | 6.3 mm Hg | 7.5 mm Hg | **+ 18%** |
| **Central venous pressure (CVP)** | 3.7 mm Hg | 3.6 mm Hg | **- 2%** |

*   **Cardiac Output (CO):** Increases by 40-50%, reaching a peak around 28-32 weeks. The early increase (maximal by 8 weeks) is primarily driven by augmented stroke volume secondary to decreased systemic vascular resistance. Later in pregnancy, the increase is sustained by an elevated resting heart rate and increased end-diastolic ventricular volume from pregnancy hypervolemia.
*   **[[Blood Pressure]] (BP):** Remains largely unaffected or experiences a mid-pregnancy drop of 5–10 mm Hg. The fall in diastolic blood pressure is characteristically greater than the fall in systolic blood pressure.

### Clinical Findings & Auscultation
Due to the hyperdynamic circulation and anatomical shifts, several physiological findings may emerge that mimic organic cardiac disease. A cautious approach is necessary to distinguish these normal physiological adaptations from pathology.

*   **[[Heart Sounds]]:** 
    *   Exaggerated splitting of the first heart sound (S1) with both components appearing loud.
    *   A prominent physiological third heart sound (S3) is commonly audible due to rapid diastolic filling. 
    *   A fourth heart sound (S4) is rarely heard.
*   **Murmurs:**
    *   **Ejection systolic murmur:** Usually < 3/6 grade, audible in the apical or pulmonary area. This occurs secondary to decreased blood viscosity and torsion of the great vessels.
    *   **Continuous murmurs:** A venous hum or a continuous hissing murmur known as the **mammary murmur** may be auscultated over the tricuspid area in the left 2nd and 3rd intercostal spaces, resulting from increased blood flow through the internal mammary vessels.
*   **Electrocardiogram (ECG):** Exhibits a normal pattern except for evidence of left axis deviation (due to upward shift of the heart).

### Supine Hypotension Syndrome
Also known as aortocaval compression, this occurs in about 10% of pregnant women during the latter half of pregnancy.

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiology of Supine Hypotension Syndrome from uterine compression to maternal syncope

*   **Pathophysiology:** In the supine position, the enlarged gravid uterus compresses the inferior vena cava and the aorta against the spine. If the collateral circulation (paravertebral and azygos veins) fails to open up adequately, the venous return to the heart is sharply curtailed.
*   **Clinical Features:** Sudden onset of hypotension, tachycardia, lightheadedness, and [[syncope]]. This also diminishes placental perfusion, causing transient fetal hypoxia and fetal bradycardia.
*   **Management:** Turning the patient to the **left lateral decubitus position** immediately relieves the compression and restores normal blood pressure. 

### Cardiovascular Strain During Labor and Postpartum
The cardiovascular system faces extreme dynamic shifts during parturition, posing the highest risk periods for patients with underlying structural heart disease.

*   **Intrapartum (During Labor):** Cardiac output increases by an additional 50% during each uterine contraction. This is driven by pain-induced catecholamine release and the auto-transfusion of 300-500 mL of blood from the contracting uterus into the systemic circulation.
*   **Immediate Postpartum:** Cardiac output rises by up to 80% immediately following delivery. This occurs because the sudden decompression of the inferior vena cava and the massive auto-transfusion of blood from the involuting uterus drastically increase cardiac preload.

*   **Timeline of Maximum Risk for Cardiac failure:** 
    1.  **Immediate postpartum** (Highest risk)
    2.  **During active labor and delivery**
    3.  **28–32 weeks of gestation** (When hemodynamic volume expansion peaks)

### Symptoms Mimicking Cardiac Disease
Clinicians must be aware that standard physiological changes often produce symptomatology that mimics heart disease:
*   [[Common Respiratory symptoms#Dyspnea|Dyspnea]] (breathlessness) on exertion 
*   Palpitations (due to slight tachycardia and extrasystoles)
*   Easy fatigability and lightheadedness
*   Pedal edema (due to increased venous pressure in lower extremities and reduced colloid oncotic pressure)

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
