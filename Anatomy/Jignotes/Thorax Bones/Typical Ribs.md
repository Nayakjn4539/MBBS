---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 423
---

# Typical Ribs
Out of the 12 pairs of ribs, the 3rd to 9th pairs are classified as **typical ribs** because they share standard morphological characteristics. The 1st, 2nd, 10th, 11th, and 12th ribs possess unique anatomical features and are therefore categorized as **[[atypical ribs]]**. 

### Side Determination
To hold a typical rib in its correct anatomical position and determine its side, use the following criteria:
*   **Anterior end**: Features a concave depression that articulates with the corresponding **costal cartilage**.
*   **Posterior end**: Is easily identifiable as it consists of a **head**, a **neck**, and a **tubercle**.
*   **Shaft**: The shaft is convex outwards. Its lower border is sharp and thin, containing a **costal groove** along the lower part of its inner surface, while the upper border is smoothly rounded.

> [!warning] Diagram Alert
> typical rib showing its anterior and posterior ends, the shaft, the angle, and the inner costal groove

### Anatomical Features

#### 1. Posterior End (Vertebral End)
The posterior or vertebral end forms articulations with the thoracic spine and comprises three main parts:
*   **Head**: 
    *   Presents two articular facets separated by a transverse crest.
    *   The **inferior costal demifacet** is larger and articulates with the body of the correspondingly numbered **thoracic vertebra**.
    *   The **superior costal demifacet** is smaller and articulates with the vertebral body of the next higher vertebra.
*   **Neck**: 
    *   The flattened, oblique portion extending distally from the head, lying anterior to the **transverse process** of the corresponding vertebra.
    *   The superior border is sharp and is known as the **crest of the neck**, whereas the inferior border is rounded.
*   **Tubercle**: 
    *   A bony prominence located posteriorly at the junction of the neck and the shaft.
    *   It is divided into a medial **articular area** (which bears a small oval facet for articulation with the transverse process of its own vertebra) and a lateral **non-articular area** (which provides a rough surface for ligamentous attachment).

#### 2. Shaft (Body)
*   The shaft is thin, flat, and curved. It bends sharply at a point known as the **angle**, which is located about 5–6 cm lateral to the tubercle, and is twisted along its long axis.
*   **Surfaces**: It features an **external surface** (which is convex) and an **internal surface** (which is smooth and concave).
*   **Borders**: The superior border is rounded, and the inferior border is sharp.

#### 3. Costal Groove
*   Located on the smooth internal surface of the shaft, bounded inferiorly by the sharp inferior border.
*   The superior border of the groove continues posteriorly as the inferior border of the neck.
*   The groove acts as a protective housing for the intercostal neurovascular bundle.

### Mnemonic for Costal Groove Contents
The structures lying within the **costal groove** are arranged in a specific order from superior (above) to inferior (below).
**Mnemonic:** **VAN**
*   **V** – **Posterior intercostal vein** (Highest in the groove)
*   **A** – **Posterior intercostal artery** (Middle)
*   **N** – **Intercostal nerve** (Lowest and most exposed, making it highly susceptible to injury)

### Articulations and Joints
| Joint Name | Articulating Parts | Joint Type |
| :--- | :--- | :--- |
| **[[Costovertebral joint]]** | **Head** of the rib with the bodies of the corresponding and next higher vertebrae | Synovial plane joint |
| **[[Costotransverse joint]]** | Medial articular area of the **tubercle** with the **transverse process** of the corresponding vertebra | Synovial plane joint |
| **[[Costochondral joint]]** | Anterior end of the rib with the corresponding **costal cartilage** | Primary cartilaginous joint (Synchondrosis) |

> [!warning] Diagram Alert
> posterior end of a typical rib articulating with the thoracic vertebrae, detailing both the costovertebral and costotransverse joints

### Ossification
Typical ribs develop through endochondral ossification, progressing from a primary center and multiple secondary centers:
*   **Primary Center**: One center appears for the shaft near the **angle** at about the 8th week of intrauterine life (IUL).
*   **Secondary Centers**: Three secondary centers appear at puberty—one for the **head** and two for the **tubercle**. These typically fuse with the rest of the bone after 20 years of age.

### Clinical Anatomy
*   **Rib Fractures**: The weakest point of a typical rib is its **angle**, making it the most common site of fracture during chest trauma.
*   **[[Pneumothorax]]**: A fractured rib edge may pierce the underlying **parietal pleura** and lung tissue, allowing air to enter the **pleural cavity** resulting in a collapsed lung.
*   **Pleural Tapping / Thoracocentesis**: Due to the location of the **intercostal nerve** and vessels at the lower border of a rib (within the costal groove), needles for aspirating pleural fluid are always inserted along the *upper border* of the lower rib to avoid neurovascular injury.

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
