---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 88
---

# Partograph

### Partograph (Partogram)

A partograph is a composite graphical record of labor events concerning both the fetal condition and maternal condition entered against time on a single sheet of paper. It provides a visual, objective documentation of the progress of labor, serving as a vital tool for the early recognition of dysfunctional labor and ensuring timely medical intervention.

#### Components of the Partograph
The partograph is systematically divided into distinct sections to monitor specific variables during labor.

**1. Patient Identification**
This section records the patient's name, parity, gravida, hospital number, date, time of admission, and the time of membrane rupture. 

**2. Upper Section: Fetal Condition**
This segment tracks markers indicative of fetal well-being and fetal distress.
*   **Fetal Heart Rate (FHR):** Recorded every 30 minutes and represented by a dot or circle. The normal baseline FHR is 120–160 bpm. 
*   **State of Membranes and Liquor Amnii:** Documented to observe signs of fetal hypoxia. The [[amniotic fluid]] is coded as:
    *   **I**: Intact membranes
    *   **C**: Clear liquor
    *   **M**: Meconium-stained liquor (potential sign of fetal distress)
    *   **A**: Absent liquor
    *   **B**: Blood-stained liquor.
*   **Moulding of fetal skull:** Assessed to detect overlapping of the fetal skull bones, indicating the degree of pelvic accommodation or [[cephalopelvic disproportion]].

**3. Middle Section: Labor Progress (Cervicogram)**
This is the core of the partograph, graphically mapping the mechanical progress of labor.
*   **X-axis (Time):** Recorded at hourly intervals. Each large square represents 1 hour; each small square is 30 minutes. Zero time is the time of admission for spontaneous labor or the time of induction for induced labor.
*   **Y-axis:** Represents cervical dilatation in centimeters and fetal head descent in fifths.
*   **Cervical Dilatation:** Marked with a cross (**x**). In the modified WHO partograph, the recording skips the latent phase of labor (up to 3 cm) and directly starts charting at the active phase of labor (4 cm dilatation).
*   **Descent of Head:** Assessed abdominally in terms of "fifths" above the pelvic brim (using the Crichton method) and marked with an "**O**".
*   **Alert Line:** A straight diagonal line starting at 4 cm of cervical dilatation and continuing to full dilatation (10 cm) at a rate of 1 cm/hour. It acts as a guide for normal labor progress.
*   **Action Line:** Drawn parallel to the alert line and situated 4 hours to the right of it. If the plotting of cervical dilatation crosses the alert line and reaches the action line, it indicates abnormal labor progress (secondary arrest or protraction), warranting immediate intervention or [[cesarean section]].

> [!warning] Diagram Alert
> Graphical representation of a Cervicogram plotting Cervical Dilatation (with an X) against Time, clearly marking the Alert Line starting at 4 cm and the Action Line 4 hours to its right, along with Head Descent (marked with an O)

**4. Lower Section: Maternal Condition**
This tracks the physiological status of the mother and the quality of the uterine powers.
*   **Uterine Contractions:** Assessed every 30 minutes for frequency (number of contractions per 10 minutes) and duration. Plotted in vertical columns using shading techniques based on contraction duration:
    *   *Dots/Stippled:* Duration < 20 seconds (Mild)
    *   *Diagonal lines:* Duration 20–40 seconds (Moderate)
    *   *Solid block coloring:* Duration > 40 seconds (Strong).
*   **Drugs and Fluids:** Records any given medications, including oxytocin infusion. The oxytocin concentration is written in the upper box, and the dose (in mIU/min or drops/min) is noted in the lower box.
*   **Maternal Vitals:**
    *   **[[Blood Pressure]]:** Recorded every 2 hours and marked with vertical arrows (↕).
    *   **Maternal Pulse:** Recorded every 30 minutes and marked with a dot (•).
    *   **Temperature:** Recorded every 2 hours.
*   **[[Routine urine analysis|Urine Analysis]]:** Assessed for volume, [[proteinuria]] (suggestive of [[pre-eclampsia]]), and acetone (indicative of maternal dehydration or [[Metabolic Acidosis\|ketoacidosis]]).

#### Advantages of the Partograph
| Benefit Category | Description |
| :--- | :--- |
| **Early Detection** | Facilitates immediate recognition of [[prolonged labor]], dysfunctional labor, and impending [[obstructed labor]] before maternal or fetal morbidity occurs. |
| **Objectivity** | Offers a quantitative, graphical, and easily reproducible assessment of labor, effectively replacing arbitrary clinical judgment. |
| **Reduced Interventions** | Prevents unnecessary, repeated vaginal examinations and curbs premature surgical interventions by providing visual proof of a normal trajectory. |
| **Communication** | Allows for seamless clinical handover between shifts and is an essential permanent record for medicolegal purposes. |

#### Recent Updates: Labor Care Guide (LCG)
Based on the newer 2030 WHO guidelines, the traditional partograph is transitioning to the **Next Generation Partogram** or **Labor Care Guide**. 
*   The active phase of labor is now recognized to begin at **5 cm** of cervical dilatation rather than 4 cm.
*   If the mother and fetus are stable, a cervical dilatation slower than 1 cm/hour can be considered acceptable, avoiding strictly rigid action thresholds that lead to premature interventions. 

#### Quick Mnemonic
To remember the core parameters recorded on the Partograph, remember **"FLAMingo CUV"**:
*   **F** - Fetal Heart Rate
*   **L** - Liquor Amnii status
*   **A** - Alert Line / Action Line (Labor progress)
*   **M** - Moulding
*   **C** - Contractions
*   **U** - Urine analysis
*   **V** - Vitals (Pulse, BP, Temp)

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
