---
status: pending
tags: []
subject: Psychiatry
topic: Emergency And Somatic Psychiatry
up: 219
---

# Light Therapy

# Light Therapy (Phototherapy) in Psychiatry

Light therapy, or phototherapy, is a highly effective, non-invasive somatic treatment primarily utilizing artificial, full-spectrum, ultraviolet (UV)-filtered white light. Originally popularized for mood disorders with seasonal patterns, its indications have expanded widely across somatic and emergency psychiatry due to its rapid onset of action and excellent safety profile compared to psychopharmacological interventions.

### Mechanism of Action
Light therapy exerts its effects by manipulating the brain's biological clock and neurotransmitter pathways. 

*   **Circadian Rhythm Resynchronization:** The suprachiasmatic nucleus (SCN) of the anterior hypothalamus serves as the master circadian pacemaker. Photic signals hit the retina and travel via the retinohypothalamic tract to the SCN, which subsequently inhibits the pineal gland's secretion of melatonin. 
*   **Phase Shifting:** The timing of light exposure alters the circadian set-point, utilizing the core body temperature nadir (usually occurring around 5:00 AM) as an inflection point. 
    *   *Phase Advance:* Light exposure *after* the temperature nadir (early morning) shifts the sleep-wake cycle earlier.
    *   *Phase Delay:* Light exposure *before* the temperature nadir (evening) shifts the sleep-wake cycle later.
*   **Neurotransmitter Modulation:** Bright light exposure directly modulates both the serotonin and melatonin systems, enhancing mood and regulating arousal. 

### Clinical Indications

**1. Seasonal Affective Disorder (SAD)**
Light therapy is the gold-standard treatment for Winter Seasonal Mood Disorder (SAD). Patients with SAD frequently exhibit a delayed circadian clock and an extended profile of nocturnal melatonin secretion. Early morning bright light acutely suppresses this extended melatonin secretion, resynchronizing the patient's biological rhythms with the environment.

**2. Non-seasonal Unipolar Depression**
Many patients with non-seasonal depression also demonstrate delayed circadian rhythms and flattened core body temperature cycles. Light therapy is utilized as an effective adjunctive treatment to standard antidepressants to accelerate recovery. It is especially potent when combined with *wake therapy* (sleep deprivation) for a rapid, synergistic antidepressant effect. 

**3. Circadian Rhythm Sleep-Wake Disorders**
*   **Delayed Sleep Phase Syndrome (DSPS):** Treated with *early morning* bright light to induce a phase advance.
*   **Advanced Sleep Phase Syndrome (ASPS):** Treated with *evening* bright light to induce a phase delay.
*   **Shift-Work and Jet Lag:** Used to actively re-entrain the circadian rhythm to novel and erratic environmental schedules.

**4. Dementia and Alzheimer's Disease**
Patients with dementia often suffer from severe circadian misalignment, leading to disrupted sleep architectures and "sundowning" (agitation and confusion peaking in the late afternoon/evening). Timed light therapy improves sleep continuity, normalizes cognitive scores, and reduces the behavioral burden of sundowning.

**5. Pregnancy and Postpartum Depression**
Because it avoids the systemic and teratogenic risks of psychotropic medications, light therapy is a highly valuable, safe alternative or adjunct for pregnant and nursing women suffering from perinatal mood disorders.

### Administration and Guidelines

Proper administration is crucial for therapeutic efficacy and patient compliance.

*   **Intensity:** A broad-spectrum, white light source of 2,500 to 10,000 lux is utilized. Currently, 10,000 lux is the clinical standard to minimize the required treatment time.
*   **Duration:** Sessions generally last between 15 and 90 minutes daily. Standard 10,000 lux treatments typically require 30 to 40 minutes.
*   **Timing:** For the vast majority of psychiatric indications (like SAD and DSPS), therapy is administered in the early morning immediately upon awakening.
*   **Positioning:** The patient must keep their eyes open but should *never* stare directly into the light source. The light box should be positioned at an oblique angle (approximately 45 degrees) to minimize eye strain and glare.
*   **Equipment Safety:** The light box must have a UV filter to prevent retinal and dermatological damage. Traditional "sun lamps" (which emit UV rays) are strictly contraindicated.

### Adverse Effects & Contraindications

While generally well-tolerated, light therapy is not without risks. 

*   **Psychiatric Complications:** The most severe risk is the induction of **hypomania or mania**, particularly in patients with bipolar disorder or severe winter depression. Additionally, if bright light is administered too late in the evening, it can cause severe **insomnia**.
*   **Somatic Side Effects:** Patients may experience mild jitteriness, headaches (occurring in approximately 10% of users), and mild nausea (occurring in approximately 16% of users). 

---

### Mnemonic Corner

To remember the clinical indications for Light Therapy, remember the **SAD PANDAS**:
*   **S** - **S**easonal Affective Disorder (SAD)
*   **A** - **A**lzheimer's disease (Sundowning)
*   **D** - **D**elayed sleep phase syndrome
*   **P** - **P**regnancy & Postpartum depression
*   **A** - **A**dvanced sleep phase syndrome
*   **N** - **N**on-seasonal unipolar depression
*   **D** - **D**esynchronization (Jet lag)
*   **A** - **A**ugmentation for resistant depression
*   **S** - **S**hift-work sleep disorder

To remember the Side Effects and Safety Rules, think of **HI JINX**:
*   **H** - **H**ypomania/Mania induction
*   **I** - **I**nsomnia (if used in the evening)
*   **J** - **J**itteriness
*   **I** - **I**rritation of the eyes (requires 45-degree angle)
*   **N** - **N**ausea
*   **X** - **X**-clude UV rays (Must use UV-filtered box)

---

### Summary Table of Light Therapy Parameters

| Parameter | Clinical Guidelines |
| :--- | :--- |
| **Light Intensity** | 2,500 to 10,000 lux (10,000 lux is the standard) <br> • Must be full-spectrum white light <br> • Must be strictly UV-filtered |
| **Duration of Session** | 15 to 90 minutes daily <br> • Usually 30–40 mins for 10,000 lux |
| **Patient Positioning** | • Eyes must remain open <br> • Do not stare directly into the light <br> • Place device at a 45-degree oblique angle |
| **Phase Shifting Rules** | • To phase *advance* (shift sleep earlier): Expose to light in early morning <br> • To phase *delay* (shift sleep later): Expose to light in the evening |
| **Core Side Effects** | • Headaches (10%) <br> • Nausea (16%) <br> • Jitteriness <br> • Insomnia <br> • Hypomania/Mania switch |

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
