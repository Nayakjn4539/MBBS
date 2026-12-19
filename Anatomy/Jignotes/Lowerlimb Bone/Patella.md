---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 794
---

# Patella

### Patella (Knee Cap)

The patella is the largest sesamoid bone in the human body, developed within the tendon of the [[quadriceps femoris]] muscle. It is a triangularly shaped bone situated in front of the lower end of the femur, approximately 1 cm above the [[knee joint]]. 

#### Anatomical Position and Side Determination
To hold the patella in its correct anatomical position and determine its side, the following features are assessed:
*   **Apex:** The pointed apex is directed downwards.
*   **Surfaces:** The anterior surface is rough and non-articular, whereas the upper three-fourths of the posterior surface is smooth and articular.
*   **Articular Facets:** A vertical ridge divides the posterior articular surface into a smaller medial area and a larger, broader lateral area.
*   **Table Test:** When the bone is laid on a flat table, it naturally rests on the broad lateral articular area, which immediately determines the side to which the bone belongs.

#### Gross Features
The patella features an apex, a base (superior border), lateral and medial borders, and anterior and posterior surfaces.

*   **Apex:** Directed downwards, it is rough and vertically ridged. It is covered by an expansion from the rectus femoris tendon and separated from the skin by the prepatellar bursa.
*   **Base (Superior Border):** It forms the broad, upper border of the bone.
*   **Anterior Surface:** Rough, non-articular, and longitudinally striated.
*   **Posterior Surface:** The upper three-fourths is articular and interacts with the femur, while the lower one-fourth is non-articular. 
    *   *Medial vertical ('odd') facet:* Located on the extreme medial edge of the articular surface, this facet comes into contact with the medial condyle of the femur only during extreme flexion of the knee.

> [!warning] Diagram Alert
> anterior and posterior views of the patella showing borders surfaces and articular facets

#### Muscular and Ligamentous Attachments

| Structure Attached | Site of Attachment | Function / Note |
| :--- | :--- | :--- |
| **Quadriceps femoris** | Superior surface (base), extending distally onto the anterior surface. | Principal extensor mechanism of the knee. |
| **Vastus medialis** | Medial border. | Its insertion extends lower down on the patella compared to the vastus lateralis. |
| **Vastus lateralis** | Lateral border. | Fascial expansions help form the lateral patellar retinaculum. |
| **[[Ligamentum patellae]]** | Apex and the rough, non-articular lower part of the posterior surface. | Connects the apex of the patella to the tibial tuberosity. |

#### Blood Supply and Ossification
*   **Vascular Supply:** The arterial supply is derived from the genicular anastomosis around the knee, particularly from the genicular branches of the popliteal artery and the anterior tibial recurrent artery.
*   **Ossification:** The bone ossifies from several centers that appear between the third and sixth years of life.

#### Clinical and Applied Anatomy
*   **Patellar Dislocation:** The patella has a natural tendency to dislocate outwards (laterally) due to the outward angulation between the long axes of the thigh and the leg, known as the 'Q angle'. This lateral dislocation is actively prevented by three factors:
    1.  *Bony factor:* The lateral edge of the patellar articular surface of the femur is deeper and more prominent than the medial edge.
    2.  *Muscular factor:* The insertion of the vastus medialis extends much lower onto the medial border of the patella than the vastus lateralis does on the lateral border.
    3.  *Fascial factor:* The medial and lateral patellar retinacula (extensions of the vasti muscles) strengthen the joint capsule to keep the bone centrally aligned.
*   **Bipartite / Multipartite Patella:** Failure of the multiple ossification centers to fuse properly can result in a bipartite or multipartite patella (often seen as bilateral separation of the superolateral angles). This normal variant must be carefully differentiated from a bone fracture on radiographs.
*   **Patellectomy:** The patella lacks true periosteum; thus, a fractured patella has a poor capacity for regeneration. In severe comminuted fractures, complete surgical removal (patellectomy) is often the treatment of choice, and its removal does not seriously compromise the movements at the knee joint.
*   **Bursitis around the Patella:**
    *   *Housemaid's knee:* Inflammation of the prepatellar bursa, traditionally seen in individuals who sweep the floor with acutely bent knees.
    *   *Clergyman's knee:* Inflammation of the subcutaneous infrapatellar bursa, common in individuals who frequently kneel upright for prayers.

*Mnemonic for Knee Bursitis:* "Housemaids work leaning forward on their knees (Prepatellar), Clergymen pray sitting upright on their knees (Infrapatellar)!"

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
