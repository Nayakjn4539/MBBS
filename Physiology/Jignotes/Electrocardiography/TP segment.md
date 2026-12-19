---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 249
---

### TP Segment

The **TP segment** is a specific flat, horizontal line on an **electrocardiogram** (**ECG**) tracing that extends from the end of the **[[T wave]]** to the beginning of the subsequent **[[P wave]]**. It represents the period of time between the completion of ventricular repolarization and the onset of the next atrial depolarization. 

> [!warning] Diagram Alert
> an ECG tracing highlighting the TP segment between the T wave and the next P wave to demonstrate the isoelectric baseline

#### Physiological and Mechanical Correlation
*   **Electrical Inactivity:** The TP segment represents a period of complete electrical inactivity in the **myocardium**. During this time, the entire **[[heart]]** is electrically polarized and resting.
*   **Mechanical Phase:** Mechanically, this segment corresponds to the later portion of **ventricular diastole** (specifically, the phase of slow ventricular filling or diastasis). 

#### Clinical Significance
The TP segment holds critical value in clinical **electrocardiography** for two primary reasons:

**1. The True Isoelectric Baseline**
*   Because there is no electrical activity occurring during this phase, the TP segment is used as the standard **isoelectric line** (the baseline reference point at 0 millivolts). 
*   Clinicians use this baseline to evaluate and measure deviations in other parts of the ECG, most notably **ST segment elevation** or **ST segment depression**, which are crucial for diagnosing **myocardial ischemia** and **[[Myocardial Infarction)|myocardial infarction]]**. 

**2. Indicator of Heart Rate Variations**
*   The duration of the cardiac cycle is primarily dependent on the duration of diastole. Therefore, the length of the TP segment is highly variable and inversely proportional to the **heart rate**.
*   ***[[Tachycardia]]:*** When the heart rate increases, the cardiac cycle shortens almost entirely at the expense of the diastolic period. Consequently, the TP segment shortens significantly. In severe tachycardia, the TP segment may disappear entirely as the P wave merges with the preceding T wave.
*   ***[[Bradycardia]]:*** When the heart rate slows down, the TP segment becomes visibly prolonged.

#### Summary of TP Segment Characteristics

| Feature | Description |
| :--- | :--- |
| **Location** | Between the end of the T wave and the start of the next P wave |
| **Electrical State** | Complete electrical silence / resting state |
| **Mechanical State** | Late ventricular diastole (ventricular filling) |
| **Primary Utility** | Serves as the true isoelectric line to evaluate [[ST segment]] and [[PR segment]] deviations |
| **Effect of Heart Rate** | Shortens during tachycardia; lengthens during bradycardia |

#### Mnemonic
To remember the function of the TP segment:
**T**rue **P**ause = **TP** segment. It is the *true pause* (electrical silence) between the end of one heartbeat and the start of the next.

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
