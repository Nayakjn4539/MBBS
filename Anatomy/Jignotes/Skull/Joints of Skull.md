---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1052
---
# Joints of Skull

The bones of the human skull are primarily united by immovable fibrous joints called sutures, which are unique to the skull. However, the skull also features highly mobile synovial joints and specialized fibrous connections for the teeth. 

#### 1. Fibrous Joints
The majority of the skull's articulations fall under this category. They are designed to provide immense strength and protection to the brain and special sense organs.

**A. Sutures**
Sutures are immovable fibrous joints found exclusively between the bones of the skull. Depending on the shape of the articulating bony margins, sutures are classified into several specific types:

| Suture Type | Description | Example |
| :--- | :--- | :--- |
| **Plane Suture** | Simple apposition of relatively smooth, straight bony edges. | Internasal suture |
| **Serrate Suture** | Interlocking saw-like bony edges that increase the surface area for a stronger bond. | Coronal suture, Interparietal (sagittal) suture |
| **Denticulate Suture** | Tooth-like projections that interlock extensively, providing excellent mechanical grip. | Lambdoid suture |
| **Squamous Suture** | Overlapping or bevelled edges where one bone lies slightly over the other. | Parietotemporal (temporo-parietal) suture |
| **Schindylesis** | A wedge or ridge of one bone fits into a groove or cleft of another bone. | Articulation between the rostrum of the sphenoid and the upper border of the vomer |

*Mnemonic to remember the types of sutures:*
**P**lease **S**end **D**entists **S**ome **S**ugar!
(**P**lane, **S**errate, **D**enticulate, **S**quamous, **S**chindylesis)

**B. Gomphosis (Peg-and-Socket Joint)**
This is a specialized fibrous joint where a conical peg fits into a bony socket. 
*   **Example:** The articulation between the roots of the teeth and their respective bony sockets (dental alveoli) in the maxilla and the mandible. They are anchored by the periodontal ligament.

#### 2. Synovial Joints
Synovial joints in the skull region permit a wide range of movement, essential for mastication (chewing) and head positioning.

**A. temporomandibular joint (TMJ)**
The TMJ is the only mobile joint between the bones of the skull itself. 
*   **Type:** Condylar (or bicondylar) variety of synovial joint.
*   **Articulating surfaces:** Formed by the head (condyle) of the mandible articulating with the mandibular fossa and the articular tubercle of the temporal bone.
*   **Special feature:** The joint cavity is completely divided into an upper and lower compartment by an intra-articular fibrocartilaginous disc.
*   **Movements:** Allows elevation, depression, protrusion, retraction, and side-to-side (chewing) movements of the mandible.

**B. [[atlanto-occipital joint]]**
While technically a craniovertebral joint, it is the vital articulation connecting the skull to the vertebral column.
*   **Type:** Ellipsoid variety of synovial joint.
*   **Articulating surfaces:** Formed between the convex occipital condyles of the skull and the concave superior articular facets of the atlas (C1 vertebra).
*   **Movements:** Permits flexion, extension, and slight lateral flexion. It is responsible for the nodding or "Yes" movement of the head.

#### 3. Cartilaginous Joints (Synchondroses)
At the base of the skull, temporary primary cartilaginous joints (synchondroses) exist during growth and development. 
*   **Example:** The spheno-occipital joint. It exists between the basilar part of the occipital bone and the body of the sphenoid bone. This joint is crucial for the anteroposterior growth of the skull base and typically fuses (ossifies) around 18-25 years of age, becoming a synostosis.

#### 4. Joints of the Neonatal Skull
In the fetal and neonatal skull, the membranous gaps at the angles where several skull bones meet are called [[fontanelles]].
*   **Function:** They allow the skull bones to overlap (molding) during vaginal delivery and accommodate the rapid growth of the brain during infancy.
*   **Fate:** These temporary non-bony articulations eventually ossify and are replaced by sutures (e.g., the anterior fontanelle typically closes by 18 months of age).

> [!warning] Diagram Alert
> anterior, lateral, and superior views of the human skull highlighting major sutures, fontanelles, and the temporomandibular joint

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
