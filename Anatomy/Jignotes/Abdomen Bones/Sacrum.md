---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 544
---

# Sacrum

### General Features of the Sacrum (Vertebra Magnum)
The sacrum is a large, flattened, triangular bone formed by the fusion of five sacral vertebrae. It forms the posterosuperior part of the bony pelvis.
*   **Function:** The massive upper part supports the body weight and transmits it to the hip bones via the [[Sacroiliac joint]]. The lower part is free from weight-bearing and rapidly tapers down.
*   **Location:** It lies posteriorly between the two hip bones. The upper three sacral spines are usually palpable in the median plane, while the lower part of the sacrum lies in the floor of the natal (intergluteal) cleft.

### Osteology and Bony Landmarks

#### Base (Superior Surface)
Formed by the upper surface of the first sacral vertebra (S1), which is the least modified from the typical vertebral plan.
*   **Body of S1:** Large and wider transversely. Its prominent anterior projecting edge is the **Sacral promontory**, a vital obstetric landmark.
*   **Vertebral Foramen:** Triangular in shape, leading into the sacral canal.
*   **Pedicles and Laminae:** Pedicles are short and diverge posterolaterally. Laminae are oblique and incline posteromedially.
*   **Superior Articular Processes:** Project cranially with concave articular facets directed posteromedially to articulate with the inferior articular processes of the L5 vertebra (forming the lumbosacral joint).

#### Apex (Inferior End)
Directed downwards and articulates with the base of the coccyx to form the sacrococcygeal joint.

#### Pelvic (Anterior) Surface
*   Smooth, concave, and faces downwards and forwards.
*   Features four transverse ridges indicating the lines of fusion of the five sacral vertebral bodies.
*   Presents four pairs of **anterior (pelvic) sacral foramina** at the ends of the transverse ridges, which transmit the anterior rami of the upper four sacral nerves.

#### Dorsal (Posterior) Surface
Rough, convex, and directed backwards and upwards. It is marked by five prominent longitudinal crests formed by the fusion of vertebral components:
1.  **Median Sacral Crest:** Formed by the fusion of the upper three or four sacral spinous processes.
2.  **Intermediate (Medial) Sacral Crests (Paired):** Formed by the fusion of the articular processes.
3.  **Lateral Sacral Crests (Paired):** Formed by the fusion of the transverse processes.
*   **Posterior Sacral Foramina:** Four pairs of foramina lie between the intermediate and lateral crests, transmitting the posterior rami of the upper four sacral nerves.
*   **Sacral Hiatus:** A U-shaped or V-shaped deficiency at the inferior end of the sacral canal, formed by the failure of the laminae of S5 (and sometimes S4) to meet in the midline. 
*   **Sacral Cornua:** Two downward-projecting bony nodules flanking the sacral hiatus, representing the inferior articular processes of S5.

#### Lateral Surfaces
*   **Ala (Wing):** The expanded upper part of the lateral surface.
*   **Auricular Surface:** An ear-shaped articular surface on the upper part of the lateral aspect. It articulates with the ilium to form the sacroiliac joint. 

> [!warning] Diagram Alert
> Anterior, posterior and lateral views of the sacrum showing its bony landmarks and muscular attachments

### Contents of the Sacral Canal
The sacral canal is the continuation of the vertebral canal. It contains:
*   The **Cauda equina** (roots of lumbar, sacral, and coccygeal spinal nerves).
*   The filum terminale (a prolongation of the pia mater).
*   The spinal meninges (dura mater and arachnoid mater end at the level of the **S2 vertebra**).
*   Epidural fat and internal vertebral venous plexus.

### Muscular and Ligamentous Attachments

#### Muscles
| Surface | Muscle | Type of Attachment |
| :--- | :--- | :--- |
| **Pelvic (Anterior)** | *Piriformis* | Origin (arises from the middle three sacral vertebrae) |
| | *Coccygeus* | Insertion (lower part of the lateral margin) |
| | *Iliacus* | Origin (from the upper lateral part/ala) |
| **Dorsal (Posterior)** | *Erector spinae* | Origin (U-shaped origin from the posterior surface) |
| | *Multifidus* | Origin (deep to the erector spinae) |
| | *Gluteus maximus* | Origin (from the lower lateral part of the posterior surface) |

#### Ligaments
*   **Sacrotuberous ligament** and **Sacrospinous ligament:** Attached to the lower lateral margins of the sacrum.
*   **Anterior and Posterior sacroiliac ligaments:** Attached around the auricular surfaces.
*   **Iliolumbar ligament:** Fibers attach to the ala of the sacrum.

### Relations of the Ala of Sacrum
Structures passing over the ala of the sacrum are clinically highly significant and can be easily remembered using a mnemonic.

> **Mnemonic:** **OILS** (Structures on the ala of the sacrum from lateral to medial side)
> *   **O** - **O**bturator nerve
> *   **I** - **I**liolumbar artery
> *   **L** - **L**umbosacral trunk
> *   **S** - **S**ympathetic chain

### Sex Differences in the Sacrum
The sacrum exhibits significant sexual dimorphism, adapting the female pelvis for childbearing.

| Feature | Male Sacrum | Female Sacrum |
| :--- | :--- | :--- |
| **Length & Width** | Longer and narrower | Shorter and wider |
| **Curvature** | Uniformly curved | Flatter in the upper part, curved sharply in the lower part |
| **Sacral Index** | High (Length > Width) | Low (Width > Length) |
| **Auricular Surface** | Extends down to the 3rd sacral vertebra | Extends down to the 2nd sacral vertebra |

### Clinical Anatomy
*   **Caudal epidural anesthesia:** Anesthetic agents are injected into the sacral canal through the sacral hiatus. The sacral hiatus is easily located by palpating the sacral cornua, which lie at the apex of an inverted equilateral triangle formed with the two posterior superior iliac spines. This procedure is commonly used to provide painless childbirth or for perineal surgeries.
*   **Lumbosacral Disc Herniation:** A prolapse of the intervertebral disc between L5 and S1 is common and may compress the S1 spinal nerve root, leading to radiating pain along the back of the leg (sciatica).
*   **Sacralization:** A congenital anomaly where the 5th lumbar vertebra (L5) fuses partially or completely with the first sacral vertebra (S1), functionally incorporating it into the sacrum.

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
