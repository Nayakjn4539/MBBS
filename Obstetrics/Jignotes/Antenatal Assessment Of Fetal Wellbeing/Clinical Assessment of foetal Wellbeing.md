---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Assessment Of Fetal Wellbeing
up: 73
---

# Clinical Assessment of foetal Wellbeing

### Clinical Assessment of Maternal Parameters
The initial clinical assessment of fetal wellbeing begins with monitoring maternal health markers that directly impact fetal growth and oxygenation:
*   **Maternal weight gain**: During the second half of pregnancy, the average weight gain is 1 kg per fortnight. 
    *   *Inadequate weight gain* (stationary or falling) is a primary clinical indicator of intrauterine growth restriction (IUGR).
    *   *Excessive weight gain* due to fluid retention can be the earliest sign of [[pre-eclampsia]].
*   **[[Blood pressure]]**: Monitored regularly to rule out [[Hypertensive Disorders in Pregnancy|hypertensive disorders of pregnancy]] which can cause uteroplacental insufficiency.

### Abdominal Examination
Clinical examination of the abdomen is essential in the second and third trimesters to physically assess the gravid uterus and the fetus. 
*   **Symphysio-fundal height**: The height of the uterine fundus above the symphysis pubis is measured to track fetal growth. Discrepancies between fundal height and gestational age can indicate [[oligohydramnios]], [[polyhydramnios]], or growth restriction.
*   **Abdominal girth**: Measured at the level of the umbilicus. It increases by approximately 2.5 cm per week beyond 30 weeks, reaching about 95–100 cm at term.
*   **Palpation of Fetal parts**: Determines fetal lie, fetal presentation, and fetal position. 
*   **Auscultation of Fetal heart sounds (FHS)**: Documented using a stethoscope, fetoscope, or handheld Doppler device. The location of maximum intensity helps confirm the fetal presentation.

### Subjective Fetal Assessment
*   **Fetal movement count / Kick count**: Passive unstimulated fetal activity begins at 7 weeks, and by 20 to 30 weeks, the fetus establishes organized rest-activity cycles. Mothers are advised to track a Daily fetal movement count (DFMC) to subjectively monitor fetal wellbeing. A decrease in perceived movements necessitates immediate objective testing.

### Objective Biophysical Tests (Non-Invasive)

#### 1. Nonstress test (NST)
The NST assesses the fetal heart rate (FHR) response to fetal movements, serving as a primary screening tool for fetal asphyxia.
*   **Reactive NST (Normal)**: Shows 2 or more fetal heart rate accelerations reaching a peak of at least 15 bpm above the baseline and lasting for at least 15 seconds within a 20-minute window.
*   **Non-reactive NST**: Lacks sufficient accelerations over a 40-minute period. This could indicate fetal hypoxemia, fetal acidosis, maternal narcotic use, or simply a fetal sleep state.

#### 2. Contraction stress test (CST)
Also known as the oxytocin challenge test, it evaluates fetal tolerance to transient hypoxia during uterine contractions. 
*   **Negative CST**: No late decelerations are observed (Reassuring).
*   **Positive CST**: Persistent late decelerations follow 50% or more of the contractions, indicating uteroplacental insufficiency.

#### 3. Biophysical profile (BPP)
Introduced by Manning, the BPP utilizes five fetal biophysical variables regulated by the fetal nervous system to comprehensively evaluate fetal health. The fetal central nervous system is highly sensitive to hypoxia, leading to predictable depression of these biophysical activities.

**Mnemonic to remember BPP variables:** *TBM Always Notorious*
*   **T** = Fetal Tone
*   **B** = Fetal Breathing movements
*   **M** = Fetal gross body Movements
*   **A** = Amniotic Fluid volume
*   **N** = Nonstress test

| Biophysical Variable | Normal Score = 2 | Abnormal Score = 0 |
| :--- | :--- | :--- |
| **Nonstress test** | Reactive pattern | Non-reactive pattern |
| **Fetal breathing movements** | ≥ 1 episode lasting > 30 seconds | Absent or < 30 seconds |
| **Fetal gross body movements** | ≥ 3 discrete body/limb movements | ≤ 2 movements |
| **Fetal tone** | ≥ 1 episode of extension with return to flexion | Slow/absent extension/flexion |
| **Amniotic fluid volume** | ≥ 1 pocket measuring 2x2 cm | Largest pocket < 2 cm |

*Table data adapted from Source*

**Interpretation of BPP Score:**
*   **Score 8–10**: Normal, no fetal asphyxia. Repeat testing at weekly intervals.
*   **Score 6**: Equivocal, suspect chronic asphyxia. If > 36 weeks, deliver; if < 36 weeks, repeat in 4–6 hours.
*   **Score 0–4**: Strongly suspect asphyxia. Requires immediate delivery regardless of gestational age.

#### 4. Modified biophysical profile
A streamlined version of the BPP that combines the Nonstress test with ultrasonographic estimation of the [[Biophysical Assessment of foetal Wellbeing|Amniotic fluid index]] (AFI). An AFI < 5 cm or a maximum vertical pocket < 2 cm triggers intervention.

> [!warning] Diagram Alert
> Flowchart detailing the clinical algorithm for managing a fetus based on BPP and Modified BPP scoring outcomes across different gestational ages

### Ultrasonographic and Doppler Assessment

#### Amniotic fluid assessment
The volume of [[amniotic fluid]] is an excellent proxy for fetal renal blood flow and uteroplacental perfusion.
*   **Amniotic fluid index (AFI)**: Calculated by dividing the uterus into four quadrants and summing the largest vertical pockets of fluid. Normal range is 5–25 cm. AFI < 5 cm diagnoses oligohydramnios; AFI > 25 cm diagnoses polyhydramnios.
*   **Single deepest pocket (SDP)**: Depth of a single cord-free pocket. Normal is 2–8 cm.

#### Doppler velocimetry
Used to assess the hemodynamic status of the [[fetal circulation]] and detect fetal compromise earlier than CTG.
*   **Umbilical artery Doppler**: Evaluates resistance in the placental vascular bed. The absence or reversal of end-diastolic velocity is a critical sign of severe fetal jeopardy requiring urgent intervention.
*   **Middle cerebral artery Doppler**: Used primarily to assess fetal anemia (e.g., in Rhesus isoimmunization). An elevated peak systolic velocity (PSV) greater than 1.5 multiples of the median indicates moderate to severe anemia. It also detects the "brain-sparing effect" in chronic hypoxia where vascular resistance drops to preferentially perfuse the brain.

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
