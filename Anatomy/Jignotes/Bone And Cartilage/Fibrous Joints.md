---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 21
---

# Fibrous Joints

In fibrous joints, the articulating bones are joined together by dense fibrous tissue. By design, these joints lack a joint cavity and are either completely immovable or permit only a very slight degree of movement. 

*Mnemonic to remember the 3 types of Fibrous Joints:* **"Some Skeletons Groan"** 
*   **S**utures
*   **S**yndesmosis
*   **G**omphosis

---

### **1. Sutures**
Sutures are peculiar exclusively to the skull. The articulating bones are separated by a very thin layer of fibrous connective tissue known as the sutural ligament or sutural membrane. 

In the fetal and neonatal skull, these sutures are much wider and meet at large membranous gaps called [[fontanelles]] (such as the anterior, posterior, anteroinferior, and posteroinferior fontanelles). These allow for the molding of the fetal head during childbirth and accommodate the rapid growth of the brain during infancy.

Based on the shape of the articulating bone margins, sutures are sub-classified into the following types:

| Type of Suture | Description / Characteristics | Classic Example(s) |
| :--- | :--- | :--- |
| **Plane suture** | The articulating edges are simple, flat, and straight. | Articulation between the two nasal bones (internasal suture). |
| **Serrate suture** | The edges possess saw-like, interlocking projections. | Sagittal suture between the two parietal bones. |
| **Squamous suture** | The edges are overlapping and beveled. | Articulation between the temporal bone and parietal bone. |
| **Denticulate suture** | The edges have tooth-like projections that interlock. | Lambdoid suture between the parietal and occipital bones. |
| **Schindylesis** | A "wedge and groove" suture where a rigid ridge of one bone fits into a groove of another. | Articulation between the rostrum of sphenoid and the ala of vomer. |

> [!warning] Diagram Alert
> different types of sutures including plane serrate squamous denticulate and schindylesis

---

### **2. Syndesmosis**
A syndesmosis is a type of fibrous joint where the articulating bones are situated farther apart than in a suture and are strongly connected by an interosseous ligament or membrane. 

*   **Mobility:** Because the fibrous connective tissue forms a band or sheet, it permits a slight degree of movement, helping to absorb mechanical stress.
*   **Classic Example:** The inferior tibiofibular joint. Here, the distal ends of the [[tibia]] and [[fibula]] are bound firmly together by the interosseous tibiofibular ligament and the inferior transverse tibiofibular ligament.

> [!warning] Diagram Alert
> anterior view of the inferior tibiofibular joint showing the interosseous ligament bridging the tibia and fibula

---

### **3. Gomphosis**
A gomphosis is a specialized "peg and socket" joint. 

*   **Anatomy:** It occurs where a conical process fits tightly into a bony depression.
*   **Classic Example:** The articulation between the root of a tooth and its corresponding bony socket (alveolar bone) in the [[maxilla]] or [[mandible]].
*   **Supporting Structures:** The tooth is securely anchored within the socket by the periodontal membrane (or periodontal ligament) and cementum, which hold the tooth firmly in place while allowing minimal microscopic movement to absorb the tremendous forces of chewing. 

> [!warning] Diagram Alert
> cross section of a tooth in its socket showing the periodontal membrane cementum and alveolar bone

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
