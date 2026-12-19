---
status: pending
tags: []
subject: Obstetrics
topic: Fetal Skull And Maternal Pelvis
up: 59
---

# Fetal Skull

### Anatomy and Landmarks of the Fetal Skull

The fetal skull is highly adapted for the process of labor and delivery. It is compressible and made up of various membranous flat bones connected by sutures and fontanelles, which allow for molding during fetal descent through the [[maternal pelvis]].

**Major Regions and Landmarks**
*   **Sinciput**: The area in front of the anterior fontanelle corresponding to the forehead.
*   **Occiput**: The region limited to the occipital bone at the back of the skull.
*   **Mentum**: The chin of the fetus.
*   **Subocciput**: The junction of the fetal neck and the occiput (nape of the neck).
*   **Submentum**: The junction between the fetal neck and the mentum (chin).
*   **Parietal eminences**: The prominent eminences located on each of the two parietal bones.
*   **Bregma**: Another name for the anterior fontanelle.

**Sutures of the Fetal Skull**
The membranous spaces between the bones are essential for identifying the position of the fetal head during a [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]].
*   **Sagittal suture**: Lies between the two parietal bones. Its orientation in the maternal pelvis helps diagnose the fetal position (e.g., Occipitoanterior or Occipitoposterior).
*   **Coronal suture**: Located between the frontal bone and the parietal bones.
*   **Frontal suture**: Located between the two halves of the frontal bone. 

**Fontanelles**
The intersections where sutures meet are called fontanelles. 
*   **Anterior fontanelle (Bregma)**: A diamond-shaped space formed by the intersection of the sagittal suture, coronal suture, and frontal suture. 
*   **Posterior fontanelle**: A small triangular space formed by the intersection of the sagittal suture and the lambdoid suture. Palpating this small triangular space during a vaginal exam is a hallmark feature of a vertex presentation.

> [!warning] Diagram Alert
> lateral and superior views of the fetal skull indicating the major sutures, fontanelles, and landmarks like the sinciput, occiput, and mentum

---

### Diameters of the Fetal Skull and Fetal Engagement

The engaging diameter of the fetal head is entirely dependent on the **degree of flexion or extension** (the fetal attitude). The diameters dictate whether the fetal head can safely negotiate the maternal pelvis.

**Anteroposterior (AP) Diameters**

| AP Diameter | Measurement | Associated Fetal Attitude | Presentation |
| :--- | :--- | :--- | :--- |
| **Suboccipitobregmatic diameter** | 9.4 – 9.5 cm | Complete flexion | Vertex presentation |
| **Suboccipitofrontal diameter** | 10.0 cm | Slight deflexion | Vertex presentation |
| **Occipitofrontal diameter** | 11.2 cm | Marked deflexion | Vertex presentation |
| **Mentovertical diameter** | 13.9 – 14.0 cm | Partial extension (midway) | [[Brow presentation]] |
| **Submentovertical diameter** | 11.3 – 11.5 cm | Incomplete extension | [[Face presentation]] |
| **Submentobregmatic diameter** | 9.4 – 9.5 cm | Complete extension | Face presentation |

*Clinical Note:* The **mentovertical diameter** is the longest anteroposterior diameter of the fetal skull. A brow presentation invariably results in obstructed labor at term unless the head spontaneously flexes to a vertex or fully extends to a face presentation, typically necessitating a [[cesarean section]].

**Transverse Diameters**
*   **Biparietal diameter (BPD)**: Represents the greatest transverse diameter, spanning between the two parietal eminences. It is widely used in [[Ultrasonography#Fetal Biometry|fetal biometry]] to assess gestational age.
*   **Bitemporal diameter**: Distance between the lowest points of the coronal suture.
*   **Bimastoid diameter**: Distance between the tips of the mastoid processes.
*   **Supersubparietal diameter**: Distance from a point above one parietal eminence to a point below the other.

> [!warning] Diagram Alert
> lateral view of the fetal skull showing lines indicating the suboccipitobregmatic, occipitofrontal, mentovertical, and submentobregmatic diameters

---

### Denominators in Cephalic Presentations

A **denominator** is an arbitrary bony fixed point on the presenting part of the fetus used to describe its relation to the quadrants of the maternal pelvis.

| Presentation | Attitude | Presenting Part | Denominator |
| :--- | :--- | :--- | :--- |
| **Vertex** | Flexion | Vertex | **Occiput** |
| **Face** | Complete extension | Face | **Mentum** |
| **Brow** | Partial extension | Frontum (Forehead)| **Frontal eminence** |

*Mnemonic for Denominators:* **O**ur **M**others **F**ocus
*   **O**cciput $\rightarrow$ Vertex
*   **M**entum $\rightarrow$ Face
*   **F**rontal eminence $\rightarrow$ Brow

---

### Molding of the Fetal Skull

**Molding** is the alteration of the shape of the fetal head produced by the compressive forces of the maternal pelvis during labor. It enables the head to pass more easily through the birth canal. 

**Grades of Molding:**
*   **Grade 1**: The skull bones are touching but not overlapping. (Normal, beneficial molding).
*   **Grade 2**: The skull bones are overlapping but can be easily separated by pushing them apart with an examining finger.
*   **Grade 3**: The skull bones are fixed and overlapping, and they cannot be separated. (Pathological, often seen in severe [[cephalopelvic disproportion]]).

---

### Fetal Scalp Swellings Resulting from Labor

During descent and engagement, localized swellings may form on the fetal scalp due to pressure against the cervix or bony pelvis. Distinguishing between them is crucial for neonatal care.

**Caput Succedaneum vs. Cephalhematoma**

| Feature | Caput Succedaneum | Cephalhematoma |
| :--- | :--- | :--- |
| **Nature of collection** | Fluid (edema of the subcutaneous layers) | Blood (subperiosteal hemorrhage) |
| **Location** | Present on the presenting part | Commonly lies over the occipital bone or parietal bone |
| **Crossing Suture Lines** | **Yes**, crosses suture lines | **No**, never crosses suture lines (restricted by periosteal attachments) |
| **Onset** | Present at the time of birth | Appears hours after birth |
| **Pits on Pressure** | Yes (soft and boggy) | No |
| **Resolution** | Disappears rapidly within a few days | Takes weeks or months to disappear completely |
| **Associated Pathology** | Prolonged stagnation of head during labor | Traumatic or instrumental delivery; occasionally associated with skull fractures |

*Clinical Note:* A cephalhematoma can lead to [[neonatal jaundice]] (hyperbilirubinemia) as the trapped blood breaks down, whereas a caput succedaneum usually resolves without consequence.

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
