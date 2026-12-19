---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 238
---

# Q wave

### Definition and Genesis
The Q wave is the first negative (downward) deflection of the QRS complex on an electrocardiogram. It represents the initial phase of ventricular depolarization, specifically the depolarization traveling along the bundle branches, Purkinje fibres, and the interventricular septum. 

Because septal depolarization normally spreads from the left side of the septum to the right side, the net electrical dipole moves away from the left-sided exploring electrodes, which produces this small initial negative deflection on the ECG tracing.

### Normal Q Wave Characteristics
Normal Q waves reflect healthy physiological depolarization sequences and possess specific size and location constraints.
*   **Common Locations:** Normally present as small deflections in Lead I, Lead aVL, Lead V5, and Lead V6.
*   **Lead aVR:** A QS complex (a single deep negative deflection with no R wave) is a standard normal finding in this lead.
*   **Lead III:** Isolated deep Q waves can sometimes be seen in normal individuals. These benign Q waves typically become less prominent upon deep inspiration.
*   **Leads V1 and V2:** Occasionally, deep Q waves can be found normally in these leads, though they typically show no Q wave.
*   **Normal Amplitude:** The depth of a physiological Q wave is strictly less than 25% of the height of the ensuing [[R wave]] in most leads, although it can reach up to 50% in Lead aVL. 

### Pathological Q Waves
When a Q wave exceeds the standard physiological dimensions, it is deemed pathological and indicates underlying cardiac structural abnormalities or muscle death.

**Diagnostic Criteria for Pathological Q Waves:**
1.  **Duration (Width):** Greater than 0.04 seconds (which corresponds to more than one small square on standard ECG paper).
2.  **Depth (Amplitude):** Greater than 25% of the height of the ensuing R wave.

**Common Clinical Causes:**
*   Acute or old [[Myocardial Infarction)|myocardial infarction]] (MI)
*   [[Dilated cardiomyopathy]]
*   [[Hypertrophic cardiomyopathy]]

### Q Waves in Myocardial Infarction
A deep, prominent Q wave is a hallmark sign of a previous or evolving myocardial infarction. 
*   **Pathophysiology:** Following an infarction, dead [[cardiac muscle]] and scar tissue become electrically silent. Because the infarcted area cannot depolarize, it remains negative relative to the healthy, depolarizing myocardium. Consequently, the electrical recording "looks through" the dead tissue to the depolarization vectors of the opposite healthy wall moving away from the electrode, causing a deep negative wave.
*   **Timeline:** While ST segment elevation is an acute phenomenon, the appearance of a new Q wave (or deepening of an existing one) signifies established muscle necrosis. These abnormal Q waves and QS complexes typically persist for weeks, months, or even for the remainder of the patient's life.

### Summary Table: Normal vs. Pathological Q Waves

| Feature | Normal Q Wave | Pathological Q Wave |
| :--- | :--- | :--- |
| **Duration** | < 0.04 seconds | > 0.04 seconds |
| **Depth** | < 25% of ensuing R wave | > 25% of ensuing R wave |
| **Significance** | Normal interventricular septum depolarization | Myocardial infarction, hypertrophic cardiomyopathy, or dilated cardiomyopathy |

*Mnemonic:* 
To easily remember the baseline criteria for a pathological Q wave, use the rule of **"25-4"**: 
Depth > **25**% of R wave, Duration > 0.0**4** seconds.

> [!warning] Diagram Alert
> Normal QRS complex showing the Q, R, and S deflections compared directly next to a wide, deep pathological Q wave commonly seen in Myocardial Infarction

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
