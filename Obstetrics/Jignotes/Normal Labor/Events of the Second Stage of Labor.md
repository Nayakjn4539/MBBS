---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 81
---

# Events of the Second Stage of Labor

The Second stage of labor is defined as the period that begins with complete Cervical dilatation (10 cm) and ends with the complete expulsion of the Fetus from the Birth canal. It is fundamentally the stage of fetal expulsion.

#### Duration Criteria
The duration of the Second stage of labor varies significantly based on parity and the use of Epidural analgesia. A prolonged second stage requires careful assessment to determine the need for [[Operative vaginal delivery]] or [[Cesarean section]].

| Patient Parity | Without Epidural Analgesia | With Epidural Analgesia |
| :--- | :--- | :--- |
| **Nullipara** | Up to 2 hours | Up to 3 hours |
| **Multipara** | Up to 1 hour | Up to 2 hours |

#### Maternal Physiological Responses and Vaginal Signs

As the Fetus descends through the [[Maternal pelvis]], specific physiological mechanisms and clinical signs manifest:

*   **Uterine contractions:** The character of the contractions changes. The interval between contractions diminishes, often occurring every 1 to 2 minutes, and the duration of each contraction increases to approximately 60 to 90 seconds. 
*   **Bearing down efforts:** The increased pressure on the [[Perineum]] from the descending Fetal head creates a reflexive urge to push. This is achieved by the contraction of the Abdominal muscles simultaneously with forced respiratory efforts against a closed glottis. 
*   **Vaginal and Perineal Signs:** 
    *   With each contraction, the descending head distends the Perineum.
    *   The Vulval opening takes on the appearance of a slit through which Fetal scalp hairs become visible.
    *   During the expulsive phase, the Perineum is markedly distended, with the overlying skin becoming tense and glistening. The adjoining Anal sphincter stretches, and involuntary passage of stool may occur.
    *   The head initially recedes after the contraction passes off but is held slightly more advanced due to uterine retraction.
*   **Crowning:** This occurs when the maximum transverse diameter of the fetal head (the Biparietal diameter) stretches the Vulval outlet. At this point, the head no longer recedes even after the uterine contraction passes off. 

> [!warning] Diagram Alert
> physiological changes and descent of the fetal head during the second stage of labor showing perineal distension and crowning

#### Mechanism of Labor (The Cardinal Movements)

The series of adaptive movements the Fetal head and body undergo to navigate the Maternal pelvis is known as the Mechanism of labor. While described sequentially, many of these movements occur simultaneously. 

*Mnemonic for Cardinal Movements:* "**E**very **D**arling **F**etus **I**s **C**oming **E**arly, **R**eady (for) **E**xtra **E**xpulsion"

1.  **Engagement:** The greatest transverse diameter of the fetal head passes through the Pelvic inlet.
2.  **Descent:** A continuous downward movement of the fetus throughout the labor process.
3.  **Flexion:** As the head meets resistance from the [[Pelvic floor]], it flexes sharply so the chin touches the thorax, presenting a smaller diameter (usually the Suboccipito-bregmatic diameter).
4.  **Internal rotation:** The head rotates to align its longest diameter (anteroposterior) with the longest diameter of the Pelvic outlet.
5.  **Crowning:** The Biparietal diameter stretches the Vaginal introitus without receding.
6.  **Extension:** The head is born by extension. The Occiput acts as a hinge against the Symphysis pubis, allowing the forehead, nose, mouth, and chin to emerge successively over the stretched Perineum.
7.  **Restitution:** The head visibly rotates externally to implicitly untwist the neck and realign with the fetal shoulders inside the pelvis.
8.  **External rotation:** The head rotates further as the shoulders undergo their own internal rotation to align with the anteroposterior diameter of the maternal pelvis.
9.  **Expulsion:** The Anterior shoulder slips under the Symphysis pubis, followed by the Posterior shoulder over the Perineum, and the rest of the fetal trunk is rapidly expelled. 

#### Clinical Management and Delivery Conduct

Strict supervision, appropriate maternal positioning, and controlled delivery techniques are mandatory to ensure maternal and fetal well-being.

*   **Maternal Positioning:** A dorsal position with a 15° left lateral tilt is favored to avoid Aortocaval compression and facilitate pushing efforts. The lithotomy position may also be utilized. 
*   **Aseptic Preparation:** Essential aseptic procedures are remembered as the **3 'C's**:
    1.  Clean hands
    2.  Clean surface
    3.  Clean cutting and ligaturing of the cord
*   **Fetal Monitoring:** The Fetal heart rate must be continuously or frequently monitored (every 15 minutes routinely, or every 5 minutes during active pushing/high-risk cases).
*   **Controlled Delivery of the Head:** 
    *   The Ritgen maneuver is employed to prevent severe Perineal lacerations. 
    *   The clinician places a towel-covered hand over the Anococcygeal region to exert forward pressure on the fetal chin, while the other hand exerts downward pressure on the Occiput. This maintains flexion and controls the speed of the head's emergence by extension.
*   **Immediate Post-Head Care:** 
    *   The fetal mouth and pharynx are immediately wiped with sterile gauze or suctioned to prevent the aspiration of mucus, blood, or Meconium during the newborn's first vigorous inspiratory gasp.
    *   The clinician feels around the fetal neck for a Nuchal cord (umbilical cord around the neck). If it is loose, it is slipped over the head. If it is tightly wound, it must be doubly clamped and cut immediately to prevent fetal exsanguination or asphyxia.
*   **Delivery of Shoulders and Trunk:** 
    *   Gentle downward traction is applied to the fetal head to deliver the Anterior shoulder under the pubic arch.
    *   Upward movement is then applied to deliver the Posterior shoulder over the perineum.
    *   The rest of the Fetal trunk follows easily, accompanied by a gush of [[Amniotic fluid]] (hind waters) that is often blood-tinged.
*   **Use of Episiotomy:** A mediolateral [[Episiotomy]] may be performed if there is significant perineal resistance to minimize head compression and prevent severe uncontrolled tears.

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
