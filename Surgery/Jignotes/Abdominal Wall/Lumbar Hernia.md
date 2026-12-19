---
status: pending
tags: []
subject: Surgery
topic: Abdominal Wall
up: 274
---

# Lumbar Hernia

### Definition
A lumbar hernia is a protrusion of intraperitoneal or extraperitoneal contents through a defect in the posterolateral abdominal wall. These are relatively rare defects occurring between the 12th rib superiorly and the iliac crest inferiorly.

According to the **European Hernia Society Classification**, lumbar hernias are classified as **L4**.

---

### Surgical Anatomy
The herniation occurs through specific areas of weakness in the lumbar region. There are two primary triangles where these hernias occur:

1.  **Inferior Lumbar Triangle (Triangle of Petit)**
    *   **Boundaries:**
        *   Inferiorly: Iliac crest.
        *   Laterally: Posterior border of the external oblique muscle.
        *   Medially: Anterior border of the latissimus dorsi muscle.
        *   Floor: Internal oblique muscle and transverse abdominis fascia.
    *   This is a common site for a lumbar abscess to become superficial.

2.  **Superior Lumbar Triangle (Triangle of Grynfeltt-Lesshaft)**
    *   **Boundaries:**
        *   Superiorly: 12th rib and the serratus posterior inferior muscle.
        *   Laterally: Posterior border of the internal oblique muscle.
        *   Medially: Anterior border of the erector spinae (sacrospinalis).
        *   Floor: Transversalis fascia.
    *   It is generally larger and more constant than Petit's triangle, making it a more common site for spontaneous herniation.

> [!warning] Diagram Alert
> schematic drawing of the posterior abdominal wall musculature showing the boundaries of Petit's triangle and Grynfeltt-Lesshaft triangle

---

### Aetiology and Classification

#### 1. Congenital Lumbar Hernia
*   Rare.
*   Associated with defects in the musculoskeletal system or neurofibromatosis.

#### 2. Acquired Lumbar Hernia
*   **Primary (Spontaneous):** Occurs through the weak triangles described above. Precipitated by increased intra-abdominal pressure (obesity, chronic cough).
*   **Secondary (Traumatic/Incisional):**
    *   **Post-operative:** Most common following flank incisions for renal surgery (nephrectomy).
    *   **Traumatic:** Blunt trauma causing disruption of the abdominal wall layers.
    *   **Pseudohernia:** This is not a true defect but a bulge resulting from local muscular paralysis and atrophy. The most common cause is injury to the subcostal nerve during a kidney operation.

---

### Clinical Features
*   **Swelling:** A lump in the loin/lumbar region.
*   **Impulse on Coughing:** Usually positive and expansile.
*   **Reducibility:** The swelling typically reduces when the patient lies down or with manual pressure.
*   **Percussion:** May be **tympanitic** (resonant) if the content is bowel (e.g., colon).
*   **Symptoms:** Often asymptomatic, but can cause dragging pain, backache, or discomfort.

---

### Differential Diagnosis
It is crucial to differentiate a lumbar hernia from other swellings in the lumbar region.

| Condition | Clinical Features | Differentiating Factors |
| :--- | :--- | :--- |
| **Lumbar Hernia** | Reducible swelling, expansile impulse on cough. | **Tympanitic** on percussion. |
| **Lumbar Abscess** (Cold Abscess) | Resulting from Pott's disease (TB spine). Swelling in Petit's triangle. | **Dull** on percussion. Only **partially reducible** (fluid is pushed back into the psoas sheath but returns immediately). Associated with spinal deformity (gibbus), rigidity, and tenderness. |
| **[[Lipoma]]** | Soft, lobulated, mobile swelling. | **Slip sign** positive. No impulse on coughing. Non-reducible. |
| **Pseudohernia** | Diffuse bulge following surgery. | Due to muscle denervation/atrophy. No distinct fascial defect ring. |
| **[[Haematoma]]** | History of recent trauma. | Ecchymosis, tenderness, non-reducible. |
| **Muscle Hernia** | Defect in the muscle sheath. | Bulges upon muscle contraction. |

---

### Investigations
*   **[[Computed Tomographyscan|Computed Tomography]] (CT Scan):** The investigation of choice. It delineates the anatomy, identifies the contents (bowel vs. fat), differentiates hernia from muscle atrophy (pseudohernia), and helps plan the repair.
*   **Ultrasound:** Can differentiate solid from cystic masses but is less accurate for defining anatomy compared to CT.
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]]:** Useful if nerve involvement is suspected or to rule out spinal pathology.

---

### Management
The natural history of these hernias is to increase in size.

#### Indications for Surgery
*   Relief of symptoms (pain/discomfort).
*   Risk of complications (obstruction/strangulation)—though strangulation is rare due to the wide neck of the hernia.
*   Cosmesis.

#### Surgical Repair
Defects in this region are difficult to close with sutures alone due to the lack of strong fascial layers and tension.

1.  **Open Repair:**
    *   Reduction of the sac.
    *   **Mesh Repair:** Placement of a prosthetic mesh (synthetic or biological) is recommended to reinforce the defect. It can be placed in the sublay (retro-muscular) or onlay position.
    *   Fixation to bony landmarks (ribs/iliac crest) may be required.

2.  **Laparoscopic Repair:**
    *   Increasingly preferred due to better visualization and avoidance of large flank incisions.
    *   Intraperitoneal or extraperitoneal placement of mesh.

3.  **Management of Pseudohernia:**
    *   Repair is challenging as there is no discrete fascial defect to close.
    *   Mesh reinforcement is usually required to support the atrophic abdominal wall.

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
