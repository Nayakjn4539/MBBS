---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 78
---

# True Labor Pain versus False Labor Pain

### Clinical Overview: Labor Pain

Labor is a physiological process characterized by a series of events taking place in the genital organs to expel the viable products of conception (the [[Human Chorionic Gonadotropin|fetus]], placenta, and fetal membranes) out of the womb through the [[vagina]]. Accurate diagnosis of the onset of labor is crucial to prevent premature admissions, unnecessary interventions, and maternal anxiety. 

A critical clinical skill in the labor room is differentiating between **[[True Labor Pain versus False Labor Pain#True Labor Pain|true labor pain]]** and **false labor pain** (often referred to as Braxton-Hicks contractions or prelabor). 

---

### False Labor Pain (Spurious Labor)

False labor pain typically occurs 1 to 2 weeks prior to the onset of true labor in a primigravida and a few days prior in a multigravida. It is a premonitory stage directly related to the anatomical preparations of the [[uterus]] and cervix for actual labor.

*   **Pathophysiology:** The pain is related to the formation of the lower uterine segment and the "taking up" of the cervix. This causes cervical stretching and irritation of the surrounding ganglia, producing discomfort.
*   **Nature of Pain:** Usually a dull, aching sensation confined strictly to the lower abdomen and groin. 
*   **Pattern:** Occurs at irregular intervals with a steady, unchanging intensity. Over time, these contractions may even become shorter in duration and less intense.
*   **Response to Intervention:** Discomfort is easily relieved by the administration of an enema or mild [[sedation]] (e.g., [[morphine]] for therapeutic rest). 
*   **Clinical Findings:** Does *not* cause progressive cervical dilatation or cervical effacement. There is no show (blood-tinged cervical mucus plug) and no descent of the presenting part.

---

### True Labor Pain

True labor pain marks the definitive onset of the [[Clinical Course of Labor#First Stage of Labor|first stage of labor]]. It is driven by synchronized, rhythmic myometrial contractions that functionally change the architecture of the cervix and push the fetus downward.

*   **Pathophysiology:** Pacemakers situated near the tubal ostia initiate waves of powerful uterine contractions that spread downwards. These contractions pull the cervix open (dilatation) and thin it out (effacement).
*   **Nature of Pain:** The pain typically starts in the lower back and radiates circumferentially to the lower abdomen and thighs.
*   **Pattern:** The contractions are highly regular. As labor progresses, the interval between contractions progressively decreases, while the intensity and duration of the contractions progressively increase. 
*   **Response to Intervention:** Contractions and pain are *not* relieved by [[sedatives]] or an enema. Ambulation (walking) often intensifies the contractions. 
*   **Clinical Findings:** Accompanied by progressive cervical dilatation and cervical effacement. A show is frequently present. The bag of membranes forms and bulges through the cervical canal during contractions, and there is a steady descent of the fetal presenting part.

---

### Diagnostic Comparison: True vs. False Labor

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for a patient presenting with labor pains, branching into true labor and false labor based on cervical changes and contraction patterns

| Clinical Parameter | True Labor Pain | False Labor Pain |
| :--- | :--- | :--- |
| **Uterine Contractions** | Regular rhythm | Irregular or constant pattern |
| **Interval** | Progressively decreases | Remains long and constant |
| **Intensity** | Progressively increases | Remains the same; usually dull |
| **Duration of Contraction** | Progressively increases | Remains the same or shortens |
| **Location of Pain** | Starts in the lower back and radiates to the abdomen | Confined to the lower abdomen and groin |
| **Effect of Movement** | Pain and contractions intensify with walking | Pain is unaffected or relieved by walking |
| **Cervical Dilatation** | Progressive | Absent |
| **Cervical Effacement** | Progressive | Absent |
| **Show (Mucus Plug)** | Present | Absent |
| **Bag of Membranes** | Present and palpable | Absent |
| **Descent of Presenting Part** | Progressive descent | No descent |
| **Response to Sedation/Enema** | Not relieved | Discomfort is usually relieved |

---

### Clinical Management & Decision Making

1.  **Observation & Triage:** If a definitive diagnosis cannot be made with certainty (especially when a woman is in the early latent phase of labor), the parturient should be observed for a few hours in the triage area rather than formally admitted. Admitting women in false labor is discouraged as it often leads to a cascade of unnecessary medical interventions.
2.  **Therapeutic Rest:** To actively differentiate false labor from the latent phase of true labor, therapeutic rest can be employed. The patient is given sedation (e.g., morphine).
    *   *Result A:* If contractions and pain cease, the diagnosis is **false labor**.
    *   *Result B:* If contractions persist and strengthen, the diagnosis is **true labor**.

---

### Memory Aid / Mnemonic

To quickly remember the clinical hallmarks of active, true labor, use the mnemonic **TRUE**:

*   **T** - **T**iming of contractions is regular (intervals shorten, duration lengthens).
*   **R** - **R**adiating pain (starts in the back, moves to the front).
*   **U** - **U**nrelieved by sedation, enema, or rest.
*   **E** - **E**ffacement and dilatation of the cervix are progressive (along with fetal descent and show).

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
