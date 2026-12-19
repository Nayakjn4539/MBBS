---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 279
---

# Radius

The Radius is the lateral bone of the Forearm and is homologous with the [[Tibia]] of the Lower limb. It is a long bone consisting of an upper end, a shaft, and a lower end. 

#### Side Determination and Anatomical Position
To determine the correct side of the Radius, hold the bone vertically with the following orientation:
*   **Superior/Inferior:** The narrow end (head) is placed superiorly, while the wider, expanded end is placed inferiorly.
*   **Medial/Lateral:** The sharpest border (Interosseous border) of the shaft is directed medially, while the downward projection at the lower end (Styloid process) is directed laterally.
*   **Anterior/Posterior:** The prominent Lister's tubercle on the lower end is directed posteriorly, and the smooth concavity of the lower end faces anteriorly.

> [!warning] Diagram Alert
> Anterior and posterior views of the right radius showing its borders, surfaces, and major bony landmarks

#### General Features
**1. Upper End**
*   **Head of radius:** Disc-shaped and covered with articular cartilage. It articulates superiorly with the capitulum of the humerus and medially with the radial notch of the ulna.
*   **Neck of radius:** The constricted region immediately below the head.
*   **Radial tuberosity:** Located just below the medial aspect of the neck. It consists of a rough posterior part and a smooth anterior part.

**2. Shaft**
The shaft of the Radius has a distinct lateral convexity and gradually widens towards the distal end. It consists of three borders and three surfaces:
*   **Borders:**
    *   *Anterior border:* Distinct and runs obliquely downwards.
    *   *Posterior border:* Well-defined only in the middle third of the bone.
    *   *Medial border (or Interosseous border):* The sharpest border, providing attachment to the Interosseous membrane.
*   **Surfaces:**
    *   *Anterior surface:* Located between the anterior and interosseous borders.
    *   *Posterior surface:* Located between the posterior and interosseous borders.
    *   *Lateral surface:* Located between the anterior and posterior borders.

**3. Lower End**
The lower end is the widest part of the bone and presents with five distinct surfaces:
*   *Anterior surface:* A prominent thick ridge where the Radial artery is commonly palpated.
*   *Posterior surface:* Features the Lister's tubercle (dorsal tubercle) and contains multiple grooves for the passage of extensor tendons.
*   *Medial surface:* Bears the concave Ulnar notch which articulates with the head of the ulna to form the distal radioulnar joint.
*   *Lateral surface:* Prolonged downward as a bony projection called the Styloid process.
*   *Inferior surface:* Articular in nature. It possesses a lateral triangular area for articulation with the Scaphoid bone and a medial quadrangular area for the Lunate bone, participating in the formation of the Wrist joint.

#### Important Muscular and Ligamentous Attachments

| Muscle/Structure | Attachment Site | Details |
| :--- | :--- | :--- |
| **[[Biceps brachii]]** | Radial tuberosity | Inserted into the rough posterior part of the tuberosity. The smooth anterior part is covered by a bursa. |
| **[[Pronator quadratus]]** | Lower part of Anterior surface | Inserted into the distal anterior surface and the medial triangular area. |
| **[[Abductor pollicis longus]]** | Posterior surface | Arises from the posterior surface of the shaft. |
| **[[Extensor pollicis brevis]]** | Posterior surface | Arises from the posterior surface of the shaft, below the origin of the abductor pollicis longus. |

#### Ossification
The Radius develops from three primary and secondary ossification centers:
*   **Shaft:** Originates from a primary center appearing during the 8th week of intrauterine life (IUL).
*   **Lower end (Growing end):** Secondary center appears in the 1st year and fuses by the 20th year. The [[Metaphysis]] is completely extracapsular.
*   **Upper end:** Secondary center appears in the 4th year and fuses by the 18th year. The Metaphysis is intracapsular.

#### Clinical Anatomy
*   **Colles' fracture:** A highly common fracture occurring about 1 inch proximal to the Wrist joint. It is typically caused by a fall on an outstretched hand, resulting in a characteristic "dinner fork" deformity where the distal fragment is displaced posteriorly.
*   **[[Smith's fracture]]:** Also known as a reverse Colles' fracture. It involves a fracture of the distal end of the radius caused by a fall on the *back* of the hand, pushing the distal fragment anteriorly.
*   **Pulled elbow:** Common in young children. Sudden traction on the forearm can cause the Head of radius to subluxate or slip out of the loosely fitting annular ligament. 
*   **[[Madelung's deformity]]:** A condition marked by the dorsal subluxation of the lower end of the [[Ulna]], which occurs secondary to the retarded growth of the lower end of the Radius.
*   **Bone Grafts:** While the [[Fibula]] and Tibia are common, radius fragments (or vascularized grafts) are sometimes utilized in reconstructive procedures. 

*Mnemonic for Carpal Articulations at the Inferior Surface of the Radius:*
**"She Looks"** 
*   **S**he = **S**caphoid (articulates with the lateral triangular facet)
*   **L**ooks = **L**unate (articulates with the medial quadrangular facet)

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
