---
status: pending
tags: []
subject: Obstetrics
topic: The Fetus-In-Utero
up: 58
---

# Methods of obstetrical examination

### Preparation for Obstetrical Examination
Before initiating the physical examination of the gravid abdomen to assess the fetus-in-utero, specific preparatory steps are mandated to ensure accuracy and patient comfort:
*   The woman must empty her [[urinary bladder]] prior to the examination.
*   She should lie in a comfortable dorsal position with a pillow under her head and her knees slightly flexed to relax the abdominal muscles. 
*   The maternal abdomen should be fully exposed. 

### Inspection
Visual assessment of the abdomen provides initial clues regarding the fetal lie and overall pregnancy status:
*   **Abdominal Enlargement and Shape:** A longitudinal uterine ovoid suggests a longitudinal lie, whereas a barrel shape or asymmetrical enlargement often indicates a transverse lie.
*   **Cutaneous Changes:** Look for the presence of striae gravidarum and linea nigra, which are typical pregnancy marks.
*   **Surgical Scars:** Note any previous midline or suprapubic surgical scars.
*   **Umbilicus:** Observe the position of the umbilicus and assess if the flanks are full or empty.

### Palpation
Palpation is primarily conducted to determine the symphysio-fundal height, fetal lie, fetal presentation, fetal position, and attitude. 

#### Measurement of Fundal Height and Abdominal Girth
*   **Fundal Height:** Used to estimate the period of gestation by measuring the height of the uterine fundus above the symphysis pubis.
*   **Abdominal Girth:** Measured at the level of the umbilicus; it increases steadily up to term and is valuable for suspecting [[polyhydramnios]] or placental insufficiency.

> [!warning] Diagram Alert
> illustration showing the clinician performing the four leopold maneuvers on a gravid abdomen

#### Obstetric Grips (Leopold's Maneuvers)
The four classical obstetric grips are systematically utilized to map the fetal topography. 

**Mnemonic to remember the order of grips:**
**F**or **L**abor **P**repare **P**elvis
1. **F**undal Grip
2. **L**ateral (Umbilical) Grip
3. **P**awlik's Grip
4. **P**elvic Grip (Deep)

| Grip Name | Examiner's Stance | Palpation Target | Interpretation of Findings |
| :--- | :--- | :--- | :--- |
| **First Maneuver (Fundal grip)** | Facing the patient's face | Uterine fundus | Evaluates the fetal pole occupying the fundus. A broad, soft, irregular mass suggests a [[breech presentation]]. A hard, smooth, globular mass suggests a cephalic presentation. |
| **Second Maneuver (Lateral grip or Umbilical grip)** | Facing the patient's face | Sides of the [[uterus]] at the level of the umbilicus | Identifies the position of the fetal back and limbs. The back is felt as a smooth, curved, and resistant/board-like structure. The "limb side" reveals small, multiple, irregular, knob-like parts. |
| **Third Maneuver (Pawlik's grip)** | Facing the patient's face | Lower pole of the uterus (above the symphysis pubis) | A single hand grasps the lower pelvic area. A firm, round structure indicates the fetal head. If the part can be moved side to side (ballotable), the head is not yet engaged. |
| **Fourth Maneuver (Deep pelvic grip)** | Facing the patient's feet | Lower uterine pole bilaterally | Fingers of both hands are pressed deeply downward and backward over the pelvic area. This confirms the findings of the third grip, evaluates the fetal attitude (flexion vs. extension), and assesses engagement of the head. |

### Auscultation
Auscultation of distinct fetal heart sounds (FHS) confirms a live baby and provides supplementary data regarding the fetal presentation and position. 
*   **Tools:** Can be performed using a Pinard's stethoscope or a fetal Doppler device. 
*   **Location of Maximum Intensity:** 
    *   In a vertex presentation or breech presentation, the fetal heart sounds are best heard through the fetal back (commonly the left scapular region), where the convex portion of the back makes contact with the uterine wall.
    *   In a [[face presentation]], the back is extended, so the heart sounds are predominantly heard through the fetal chest.

### Vaginal Examination (Internal Pelvimetry)
While abdominal palpation offers an external map, the [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]] precisely defines the structural descent and orientation of the [[Human Chorionic Gonadotropin|fetus]] in advanced pregnancy and labor. 

*   **Assessment of the Presenting Part:** Identifies the exact part of the fetus overlying the internal os and felt by the examining finger through the cervical opening (e.g., vertex, brow, or face in a cephalic presentation).
*   **Identification of Sutures and Fontanelles:** In a vertex presentation, the examiner sweeps fingers anteriorly and posteriorly to locate the sagittal suture, coronal suture, and the anterior and posterior fontanelles. This ascertains the exact fetal position (e.g., occipitoanterior) and the degree of flexion of the fetal head.
*   **Assessment of Fetal Station:** The station (descent) of the presenting part is measured in relation to the maternal ischial spines. 
*   **Pelvic Capacity:** Helps detect [[cephalopelvic disproportion]] by palpating the sacral promontory and noting the resilience of the perineal muscles.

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
