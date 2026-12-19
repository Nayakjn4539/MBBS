---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Assessment Of Fetal Wellbeing
up: 76
---

# investigations in late Pregnancy

### Clinical Assessment of Fetal Wellbeing

Clinical monitoring forms the first line of antenatal assessment in late pregnancy. It helps to identify fetuses at risk of fetal compromise or intrauterine growth restriction (IUGR).

*   **Maternal weight gain**: Assessed at each visit. A stationary or falling weight in the last trimester raises suspicion of intrauterine growth restriction.
*   **Abdominal examination**: 
    *   **Symphysio-fundal height (SFH)**: Evaluated to document the progressive fetal growth. Discrepancy between gestational age and SFH indicates possible growth abnormalities or amniotic fluid volume disturbances.
    *   **Abdominal girth**: Measured at the level of the umbilicus. Normally, it increases steadily up to term (reaching ~95–100 cm). Gradual diminution in the last trimester arouses suspicion of placental insufficiency.
*   **Fetal movement count / Kick count**: Passive unstimulated fetal activity commences early, but between 20 and 30 weeks, fetal body movements become organized with rest-activity cycles. By 36 weeks, distinct fetal behavioral states are established. Decreased maternal perception of fetal movements is a crucial early warning sign of fetal jeopardy. 
*   **Auscultation**: Documentation of fetal cardiac activity using a fetoscope or handheld Doppler device.

### Electronic Fetal Monitoring (EFM)

Electronic fetal monitoring employs cardiotocography (CTG) to assess the fetal heart rate (FHR) response to various stimuli or uterine activity. 

*   **Nonstress test (NST)**: 
    *   This is the most widely used primary method for evaluating fetal well-being.
    *   It measures the baseline fetal heart rate and its accelerations in response to fetal movements. A reactive trace (showing accelerations) is a reassuring sign of a healthy, well-oxygenated fetus. 
*   **Contraction stress test (CST)**: 
    *   Also known as the oxytocin challenge test.
    *   It evaluates the fetal heart rate response to uterine contractions (either spontaneous or oxytocin-induced). 
    *   The occurrence of late decelerations during the test suggests uteroplacental insufficiency and poor fetal reserve.
*   **Acoustic stimulation test**: 
    *   Uses a vibroacoustic stimulus applied to the maternal abdomen to evoke a startle response in the fetus.
    *   This results in a subsequent fetal heart rate acceleration, confirming fetal health and reducing the time required for a standard NST.

### [[Ultrasonography]] and Amniotic Fluid Volume Assessment

Real-time ultrasonography is indispensable in late pregnancy to evaluate fetal anatomy, growth, and the intra-uterine environment. 

*   **[[Ultrasonography#Fetal Biometry|Fetal biometry]]**: Combines parameters like Biparietal Diameter (BPD), Head Circumference (HC), Abdominal Circumference (AC), and Femur Length (FL) to calculate the Estimated Fetal Weight (EFW).
*   **Amniotic fluid volume (AFV) evaluation**: 
    *   AFV is a critical marker of [[placental function]]. Decreased uteroplacental perfusion leads to diminished fetal renal blood flow, decreasing fetal urine production, and resulting in [[oligohydramnios]].
    *   **Diagnostic Criteria for AFV**:

| Measurement Parameter | Normal Range | Criteria for Oligohydramnios | Criteria for [[Polyhydramnios]] |
| :--- | :--- | :--- | :--- |
| **[[Biophysical Assessment of foetal Wellbeing\|Amniotic Fluid Index]] (AFI)** | 5 – 25 cm | < 5 cm | > 25 cm |
| **Single Deepest Pocket (SDP)** | 2 – 8 cm | < 2 cm | > 8 cm |

*Sources:*

### Biophysical Profile (BPP)

The Biophysical Profile (Manning's score) combines multiple fetal biophysical variables to provide a comprehensive assessment of fetal health and risk of fetal acidemia. 

*   **Mnemonic to remember BPP components**: **TBM AN** (Always Notorious)
    *   **T** - Fetal Tone (≥1 episode of extension/flexion)
    *   **B** - Fetal Breathing Movements (≥1 episode lasting ≥30 seconds within a 30-minute window)
    *   **M** - Gross Body Movement (≥3 body/limb movements within 30 minutes)
    *   **A** - Amniotic Fluid Volume (AFI > 5 cm or SDP ≥ 2 cm)
    *   **N** - Nonstress test (Reactive)

**Interpretation of BPP Score (Total Score = 10, Each variable = 0 or 2)**
*   **Score 8/10 or 10/10**: Highly reassuring of normal fetal pH; no immediate intervention required.
*   **Score 6/10**: Equivocal. Management depends on amniotic fluid volume. If AFV is normal, repeat the test in 24 hours. If AFV is abnormal, delivery is indicated if the pregnancy is term.
*   **Score 4/10 or less**: Highly suggestive of fetal acidemia/hypoxia. Strongly indicates the need for immediate delivery.

**Modified Biophysical Profile**: 
This is a streamlined screening test combining the Nonstress Test (NST) and Amniotic Fluid Volume assessment (AFI or SDP). It is widely utilized as the primary surveillance tool for high-risk pregnancies.

### Doppler Velocimetry

[[Doppler ultrasound]] is employed to study the hemodynamics of the maternal-fetal and placental circulations. It is highly informative for the management of intrauterine growth restriction and Rh isoimmunization.

*   **Umbilical Artery (UA) Doppler**: Evaluates the resistance in the placental vascular bed. Progression from normal forward diastolic flow to decreased, absent, or reversed end-diastolic flow (REDF) indicates worsening placental insufficiency and severe fetal jeopardy.
*   **Middle Cerebral Artery (MCA) Doppler**: 
    *   Evaluates for the brain-sparing effect seen in chronic hypoxia (decreased pulsatility index due to cerebral vasodilation).
    *   **MCA Peak Systolic Velocity (PSV)** is strictly monitored in cases of Rh isoimmunization to non-invasively detect fetal anemia. A PSV > 1.5 multiples of the median (MoM) indicates severe anemia requiring intrauterine blood transfusion or early delivery. 

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step approach to antenatal fetal surveillance combining NST, AFI, full Biophysical Profile, and Doppler Ultrasound to guide delivery decisions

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
