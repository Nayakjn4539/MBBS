---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 177
---

# Transverse Arrest

### Definition and Pathophysiology

Deep transverse arrest is a specific complication of labor that occurs during the second stage. It happens when the fetal head undergoes partial or incomplete anterior rotation from an occipitoposterior position or an occipitotransverse position and becomes halted. In this condition, the sagittal suture of the [[fetal skull]] gets arrested in the transverse diameter of the [[maternal pelvis]] at the level of the ischial spines. 

This arrest occurs even after full dilatation of the cervix and despite the presence of good, adequate uterine contractions. 

### Etiology and Risk Factors

The primary causes and predisposing factors for deep transverse arrest include:
*   **Android Pelvis**: This is the most common pelvic shape associated with this complication. The converging side walls and prominent ischial spines characteristic of the android pelvis mechanically obstruct the normal internal rotation of the fetal head.
*   **Incomplete Forward Rotation**: Occurs when the fetal occiput fails to complete its rotation to the anterior position, getting stuck midway in the transverse plane.
*   **[[Cephalopelvic Disproportion]] (CPD)**: Even minor degrees of disproportion between the fetal head and the pelvic cavity can lead to arrest.
*   **Inadequate Forces**: Poor maternal expulsive efforts or weak uterine contractions (uterine inertia) may fail to provide the necessary force for the head to rotate and descend.

> [!warning] Diagram Alert
> Illustration showing the fetal skull engaged in the maternal pelvis with the sagittal suture oriented exactly in the transverse diameter at the level of the prominent ischial spines

### Clinical Diagnosis

The diagnosis is primarily clinical and is suspected when there is a prolonged second stage of labor with failure of descent. 
*   **[[diagnosis of Breech Presentation#Vaginal Examination|Vaginal Examination]]**: The cervix is found to be fully dilated. 
*   **Station of the Head**: The presenting part is deeply engaged, typically at the level of the ischial spines (zero station).
*   **Suture Palpation**: The sagittal suture is felt running directly across the transverse diameter of the pelvis.
*   **Fontanelle Palpation**: The anterior fontanelle and posterior fontanelle are palpable at the opposite ends of the transverse diameter.

### Management and Delivery Options

The management of deep transverse arrest requires careful assessment of fetal well-being, maternal condition, and the exact pelvic architecture. The primary modes of intervention include:

| Management Modality | Description and Indications |
| :--- | :--- |
| **[[Cesarean Section]]** | This is the safest and most commonly preferred method in modern obstetrics, especially if there is any evidence of fetal distress, prolonged arrest, or suspected cephalopelvic disproportion. |
| **[[Vacuum Extraction]]** | The application of a ventouse (vacuum cup) can assist in drawing the head down. As traction is applied, the fetal head often undergoes spontaneous auto-rotation into a favorable occipitoanterior position during descent. |
| **Kielland's Forceps** | These are specialized rotational obstetric forceps designed without a pelvic curve and with a sliding lock. They are classically indicated for the correction and rotation of a deep transverse arrest. *Note: This requires a highly skilled and experienced operator.* |
| **Manual Rotation and [[Forceps Delivery]]** | The obstetrician manually rotates the fetal head into the occipitoanterior position using their hand. Once rotation is achieved, standard obstetric forceps are applied to extract the [[Human Chorionic Gonadotropin\|fetus]]. |

### Complications

If not managed promptly and skillfully, deep transverse arrest can lead to severe maternal and fetal morbidity:
*   **Maternal Complications**: Increased risk of extensive [[perineal tears]], cervical tears,[[postpartum hemorrhage]], [[puerperal sepsis]], and potential for [[uterine rupture]] if contractions are forceful against an obstructed passage.
*   **Fetal Complications**: Fetal hypoxia and birth asphyxia due to prolonged labor, as well as intracranial hemorrhage or cephalhematoma related to prolonged pelvic compression or difficult instrumental delivery.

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
