---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 80
---

# Events of the First Stage of Labor

### Physiology and Events of the [[Clinical Course of Labor#First Stage of Labor|First Stage of Labor]]

The first stage of labor starts from the onset of true labor pain and ends with the full dilatation of the cervix. This stage is chiefly concerned with the progressive cervical dilatation and cervical effacement, driven by regular, painful uterine contractions. 

The average duration of this stage varies based on parity:
*   **Primigravidae**: Approximately 12 hours.
*   **Multiparae**: Approximately 6 hours.

#### Phases of the First Stage of Labor
The first stage of labor is clinically divided into two distinct phases: the latent phase and the active phase. 

| Phase | Description | Key Characteristics |
| :--- | :--- | :--- |
| **Latent phase** | The initial, slower phase of labor. | Starts with the perception of true labor pains and lasts until the cervix is approximately 3 to 4 cm dilated. Average duration is 8.6 hours in nulliparous and 5.6 hours in multiparous women. |
| **Active phase** | The phase of rapid cervical change. | Starts at 3 to 4 cm of cervical dilatation and ends at full dilatation (10 cm). The normal rate of cervical dilatation should be at least 1 cm per hour. |

### Core Physiological Events

#### 1. Uterine Contractions
Throughout pregnancy, irregular, involuntary, and painless spasmodic contractions known as Braxton-Hicks contractions occur without affecting cervical dilatation. With the onset of true labor, the character of these contractions changes significantly:
*   **Origin and Spread:** The pacemaker of uterine contractions is located in the region of the tubal ostia. From here, waves of contraction spread downwards through the myometrium.
*   **Pattern:** Labor is characterized by rhythmic periods of contraction followed by periods of relaxation. 
*   **Function of Relaxation:** The relaxation phase between contractions is critical as it allows for the restoration of [[placental circulation]], which is essential for fetal oxygenation and well-being. 
*   **Pain Pathway:** The pain of early labor is primarily uterine in origin, caused by ischemic changes and muscular contractions, and is transmitted along the cutaneous nerve distribution of the T10 to L1 spinal segments.

#### 2. Cervical Effacement and Dilatation
Progressive anatomical changes occur in the cervix in response to uterine contractions and the downward pressure of the presenting part. 

*   **Cervical Effacement:** This is the process where the muscular fibers of the cervix are pulled upwards and merge with the lower uterine segment. It is determined by the shortening of the cervical canal. 
*   **Cervical Dilatation:** Relates to the widening of the external os and internal os, measured in centimeters up to a fully dilated state of 10 cm.

**Differences Based on Parity:**
*   **In Primigravidae:** The cervix may become completely effaced (feeling paper-thin) before it begins to dilate significantly. 
*   **In Multiparae:** Dilatation and effacement generally occur simultaneously. 
*   *Note:* The anterior lip of the cervix is typically the last structure to become effaced.

> [!warning] Diagram Alert
> diagrammatic representation showing dilatation of the cervix by the pull of the longitudinal muscles of the uterus before and after labor

#### 3. Formation of the Bag of Membranes
As the fetal head descends, its spherical shape creates a "girdle of contact" with the lower uterine segment, dividing the amniotic cavity into two compartments:
*   **Hindwaters:** The larger compartment above the girdle of contact containing the fetus and the bulk of the liquor amnii.
*   **Forewaters:** The smaller compartment below the girdle of contact containing a small amount of liquor. 

*Mechanism of Action:* With the onset of labor, the membranes attached to the lower uterine segment detach. Uterine contractions cause a rise in intrauterine pressure, pushing the forewaters through the cervical canal. This creates a hydrostatic wedge effect that aids in centrifugally dilating the cervix. 

#### 4. Fetal Axis Pressure
In longitudinal lies, uterine contractions straighten the fetal spine, transmitting pressure down the fetal axis directly to the presenting part. When the bag of forewaters is absent (e.g., following premature rupture of membranes), this direct pressure of the presenting part mechanically stretches and pushes the cervix centrifugally.

#### 5. Rupture of the Membranes
The first stage of labor typically concludes with the spontaneous rupture of the fetal membranes once the cervix is fully dilated, resulting in the escape of [[amniotic fluid]].

---

### Clinical Assessment and Diagnosis of the First Stage

To effectively manage the first stage, it is critical to distinguish between true and false labor. 

**Mnemonic to remember True Labor Pains:** **"R-P-D-S"**
*   **R**egular intervals 
*   **P**rogressive intensity and duration
*   **D**ilating cervix
*   **S**how is present

| Clinical Feature | True Labor Pain | False Labor Pain |
| :--- | :--- | :--- |
| **Contraction Rhythm** | Regular intervals, progressively shortening. | Irregular and infrequent intervals. |
| **Intensity** | Progressively increases in intensity and duration. | Intensity remains dull and constant. |
| **Pain Radiation** | Experienced in the lower back and radiates to the abdomen. | Confined to the lower abdomen and groin. |
| **Effect on Cervix** | Progressive cervical dilatation and effacement. | No effect on the cervix. |
| **Vaginal Show** | Present (expulsion of cervical mucus plug mixed with blood). | Absent. |
| **Response to Sedation** | Pain is not relieved by sedation or enema. | Discomfort is usually relieved by sedation or enema. |

#### Labor Monitoring via [[Partograph]]
The partograph is an essential graphical tool utilized to monitor maternal and fetal events against time, ensuring early detection of prolonged or obstructed labor. 
*   **Alert Line:** Starts at the end of the latent phase (3 to 4 cm dilatation) and extends to 10 cm at a rate of 1 cm/hour.
*   **Action Line:** Drawn parallel to and 4 hours to the right of the alert line. 
*   Intervention is required if the cervicograph crosses the action line, indicating abnormal labor progression.

> [!warning] Diagram Alert
> a composite graphical record partograph showing cervical dilatation descent of head fetal heart rate and uterine contractions against time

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
