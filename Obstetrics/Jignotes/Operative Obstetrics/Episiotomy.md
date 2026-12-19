---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 269
---

# Episiotomy

### Definition and Current Guidelines
Episiotomy is a deliberate surgical incision made in the [[perineum]] and the posterior vaginal wall during the second stage of labor. It is performed to enlarge the vaginal introitus and facilitate the safe delivery of the fetus.

*   **Routine use of episiotomy is no longer recommended**. 
*   Current obstetric guidelines advocate for **restricted use**, reserving the procedure only for specific maternal or fetal indications where failure to perform the incision would lead to severe maternal trauma or fetal compromise.

### Indications
The decision to perform an episiotomy relies on careful surgical judgment. Indications can be easily remembered using the mnemonic **"FOB SMASH"**:

*   **F**orceps or vacuum extractor application ([[operative vaginal delivery]])
*   **O**ccipitoposterior positions (persistent)
*   **B**reech delivery
*   **S**houlder dystocia
*   **M**acrosomic fetuses
*   **A**nticipated severe perineal tear (rigid perineum)
*   **S**uffering fetus (fetal distress requiring expedited delivery)
*   **H**ead entrapment (e.g., aftercoming head in breech)

### Timing of the Procedure
The episiotomy should be timed perfectly to minimize blood loss but allow enough time to prevent spontaneous tearing.
*   The optimal timing is **just after crowning** (when the fetal head stretches and distends the perineum, thinning it out).
*   Performing it too early leads to excessive blood loss; performing it too late fails to prevent perineal lacerations.

> [!warning] Diagram Alert
> visual representation of the perineum showing the exact anatomical lines for midline and mediolateral episiotomy incisions

### Types of Episiotomy
The two primary types of episiotomy incisions are the **midline (median)** and the **mediolateral** approaches. 

| Feature | Midline (Median) Episiotomy | Mediolateral Episiotomy |
| :--- | :--- | :--- |
| **Incision Line** | Straight down the midline toward the anus | Starts at the center of the fourchette, directed diagonally (~2.5 cm away from the anus) |
| **Blood Loss** | Less blood loss | More bleeding |
| **Muscle Cut** | Does not cut major muscle bellies | Cuts the bulbocavernosus muscle and superficial transverse perineal muscles |
| **Healing and Repair** | Easier to repair, heals better | Harder to repair, healing can be slower |
| **Postoperative Pain** | Less postoperative [[dyspareunia]] and pain | More painful scar |
| **Major Risk** | High risk of extension into the anal sphincter and rectum (3rd/4th degree tear) | Low risk of anal sphincter extension |
| **Current Recommendation** | Generally avoided due to sphincter risk | **Preferred type** in most modern obstetric settings |

### Procedural Steps
1. **Preparation**: Ensure complete surgical asepsis. 
2. **Anesthesia**: Administer adequate analgesia, usually via a [[Analgesia and anesthesia in Obstetrics#Pudendal Nerve Block|pudendal nerve block]] or local perineal infiltration using 10 mL of 1% lignocaine hydrochloride.
3. **Protection of Fetus**: The operator places two fingers of the left hand inside the vagina, positioned between the fetal presenting part and the posterior vaginal wall to protect the fetus from accidental injury.
4. **Incision**: Using sterile episiotomy scissors (which are bent on edge with a blunt tip to go inside the vagina), a single deliberate cut is made during a uterine contraction.

### Repair (Episiorrhaphy)
Repair should be performed promptly after the delivery of the placenta and fetal membranes to achieve hemostasis. A continuous or interrupted suturing technique is used with absorbable suture material (e.g., 2-0 or 3-0 polyglactin/chromic catgut). 

The anatomical restoration is performed systematically in **three layers**:
1. **Vaginal Mucosa**: Start the repair with an anchor stitch just above the apex of the vaginal mucosa to secure retracted vessels, using a continuous locking stitch.
2. **Perineal Muscle Layer**: The disrupted ends of the perineal muscles are approximated carefully to restore pelvic floor integrity.
3. **Skin**: The perineal skin is closed using a continuous subcuticular stitch or interrupted sutures.

### Complications
#### Immediate Complications
*   Traumatic [[postpartum hemorrhage]]
*   Formation of a vulvar hematoma or [[pelvic hematoma]]
*   Inadvertent extension causing a 3rd or 4th-degree perineal tear (especially with midline incisions)
*   [[Puerperal sepsis]] and localized wound infection
*   Anesthetic complications (toxicity from local anesthetic drugs)

#### Remote (Late) Complications
*   Painful perineal scars
*   Severe dyspareunia
*   Pelvic floor dysfunction leading to genital prolapse
*   Stress urinary incontinence
*   Anal sphincter dysfunction and flatus/fecal incontinence (if extended into the sphincter)

### Postoperative Care
*   **Analgesia**: Oral nonsteroidal anti-inflammatory drugs (NSAIDs) or suppositories are prescribed for pain relief.
*   **Hygiene**: The mother is advised to maintain strict local hygiene, cleaning the perineum regularly with soap and water.
*   **Soothing Measures**: Dry heat (infrared lamp) or sitz baths are highly effective and soothing for perineal discomfort.
*   **Antibiotics**: Routine prophylactic antibiotics are not recommended for an uncomplicated episiotomy repair.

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
