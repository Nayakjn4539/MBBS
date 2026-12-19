---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 174
---

# Formation of Early Umbilical Cord

The [[umbilical cord]] is a crucial fetomaternal communicating structure that develops to connect the ventral aspect of the developing fetus to the [[placenta]]. It serves as the primary conduit for the transport of oxygen and nutrients to the fetus and the elimination of metabolic waste.

#### Embryological Origins and Folding
The formation of the early umbilical cord is intimately tied to the folding of the embryonic disc and the expansion of the amniotic cavity during the 3rd and 4th weeks of intrauterine life.

*   **Establishment of the Connecting Stalk**: In the 2nd week, the extraembryonic mesoderm splits into somatopleuric and splanchnopleuric layers around the entire conceptus except at one specific area. This unsplit region of primary mesoderm forms the connecting stalk, which suspends the bilaminar embryonic disc, amniotic sac, and [[yolk sac]] within the [[chorionic cavity]]. 
*   **Ventral Shifting**: Initially located at the caudal end of the embryo, the connecting stalk is forced to shift to the ventral surface due to the profound craniocaudal and lateral folding of the embryo during the 4th week.
*   **Tubular Investment by Amnion**: As the lateral folds converge ventrally, the expanding amniotic cavity surrounds the embryo. The [[amnion]] forms a tubular investment enclosing the connecting stalk and the structures closely associated with it. This convergence obliterates the extraembryonic coelom and yields the definitive umbilical cord.

> [!warning] Diagram Alert
> sagittal section of embryo showing the formation of head and tail folds with the ventral shifting of the connecting stalk

#### Components of the Early Umbilical Cord
In its early developmental stage, the umbilical cord contains a wider array of structures compared to the mature cord at full term. As the amnion ensheaths the ventral structures, it traps the following components:

1.  **Connecting Stalk**: The mesodermal core of the stalk undergoes mucoid degeneration to form a gelatinous substance known as Wharton's jelly. This tissue protects the delicate umbilical vessels from compression.
2.  **Umbilical Arteries**: Two thick-walled arteries derived from the ventral divisions of the internal iliac arteries. They carry deoxygenated blood from the fetus to the chorionic villi of the placenta.
3.  **Umbilical Veins**: Initially, *two* thin-walled veins (right and left) are present, carrying oxygenated blood from the placenta to the fetus. 
4.  **Vitellointestinal Duct**: Also known as the omphalomesenteric duct, this is the narrow communication between the midgut and the extraembryonic definitive yolk sac.
5.  **Allantoic Diverticulum**: A ventral, finger-like projection of the hindgut endoderm that extends into the connecting stalk.
6.  **Extraembryonic Coelom**: A small portion of this coelomic cavity persists in the early cord around the vitellointestinal duct. It temporarily houses the [[physiological umbilical hernia]] (the U-shaped midgut loop) between the 6th and 10th weeks of development.

#### Fate of Early Umbilical Cord Structures
As fetal development progresses toward the late fetal period, several structures within the early cord regress or become obliterated. 

| Early Component | Origin / Description | Fate in Late Fetal / Postnatal Life |
| :--- | :--- | :--- |
| **Right umbilical vein** | Extraembryonic vascular network | Disappears completely |
| **Left umbilical vein** | Extraembryonic vascular network | Persists to carry oxygenated blood; postnatally becomes the [[ligamentum teres hepatis]] |
| **Umbilical arteries (2)** | Internal iliac arteries | Distal parts fibrose to form the medial umbilical ligaments |
| **Connecting stalk** | Extraembryonic mesoderm | Transforms into Wharton's jelly |
| **Vitellointestinal duct** | Connection between midgut & yolk sac | Disappears completely (Failure to regress leads to [[Meckel's diverticulum]] or vitelline cyst) |
| **Allantoic diverticulum** | Ventral out-pocketing of hindgut | Fibroses to form the urachus (postnatally the median umbilical ligament) |
| **Extraembryonic coelom** | Space continuous with chorionic cavity | Obliterated after the midgut loop returns to the abdomen |

> [!warning] Diagram Alert
> cross section of early umbilical cord showing two arteries two veins allantois vitellointestinal duct and coelom embedded in whartons jelly

#### Mnemonic for Early Umbilical Cord Contents
To easily remember the components of the early umbilical cord, use the mnemonic **VACUUM**:
*   **V** - **Vitellointestinal duct**
*   **A** - **Allantoic diverticulum**
*   **C** - **Connecting stalk** & **Coelom** (Extraembryonic)
*   **U** - **Umbilical arteries** (Two)
*   **U** - **Umbilical veins** (Two initially)
*   **M** - **[[Mucoid connective tissue]]** (Wharton's jelly)

#### Applied Embryology
*   **Single Umbilical Artery**: Occasionally, one of the umbilical arteries (most commonly the left) fails to form or degenerates early. A two-vessel cord is associated with a higher incidence of fetal cardiovascular and renal anomalies.
*   **Omphalocele / Exomphalos**: If the midgut loop fails to return to the abdominal cavity from the extraembryonic coelom within the proximal umbilical cord by the 10th week, the infant is born with intestines herniating into the base of the cord, covered by the amniotic membrane.
*   **Umbilical cord cysts**: May arise from persistent remnants of the allantoic diverticulum or the vitellointestinal duct.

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
