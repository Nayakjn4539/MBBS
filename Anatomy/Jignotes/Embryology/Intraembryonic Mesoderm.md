---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 169
---

# Intraembryonic Mesoderm

### Formation and Origin
The intraembryonic mesoderm (also known as the secondary mesoderm) is the third germ layer that develops during the process of [[gastrulation]] in the third week of embryonic life. 
* It is derived from the epiblast cells that proliferate in the region of the [[primitive streak]].
* These cells undergo an epithelial-to-mesenchymal transition, displacing laterally and cranially, pushing themselves between the epiblast (future ectoderm) and the hypoblast (future endoderm).

### Areas Devoid of Intraembryonic Mesoderm
The intraembryonic mesoderm spreads extensively throughout the embryonic disc, separating the ectoderm and endoderm, EXCEPT in three specific regions which remain strictly bilaminar throughout embryonic life:
1.  **Prochordal plate (Cranially):** Represents the future buccopharyngeal membrane (future mouth).
2.  **Cloacal membrane (Caudally):** Represents the future anal and urogenital openings.
3.  **Midline Axis:** The central longitudinal axis where the [[notochord]] is firmly situated.

> [!warning] Diagram Alert
> dorsal view of the embryonic disc illustrating the spreading of intraembryonic mesoderm from the primitive streak, highlighting the avascular bilaminar regions like the prochordal plate and cloacal membrane

---

### Subdivisions of the Intraembryonic Mesoderm
As the embryo develops, the intraembryonic mesoderm on either side of the midline notochord thickens and reorganizes into distinct longitudinal columns. It is primarily divided into three major regions (plus a specialized angiogenic/cardiogenic component):

1.  **[[Paraxial mesoderm]]** (medial, thickest part)
2.  **[[Intermediate mesoderm]]** (narrow bridging part)
3.  **[[Lateral plate mesoderm]]** (thin, lateral-most part)
4.  **Angioblastic mesenchyme** / **Cardiogenic mesoderm**

> [!warning] Diagram Alert
> transverse section of the embryo showing the neural tube, notochord, paraxial mesoderm, intermediate mesoderm, and split lateral plate mesoderm forming the intraembryonic coelom

#### 1. Paraxial Mesoderm
Lying immediately lateral to the [[neural tube]] and notochord, the paraxial mesoderm forms thick, longitudinal bands. It undergoes segmentation into blocks of tissue:
*   **Somitomeres:** Unsegmented whorls found in the cranial (head) region. They give rise to the mesoderm and muscles of the head and jaw.
*   **Somites:** Distinct segmented blocks that appear in a craniocaudal sequence from the occipital region down to the coccygeal region. 

Each somite further differentiates into three distinct functional populations:
*   **Sclerotome (ventromedial part):** Forms the axial skeleton (e.g., vertebrae, [[ribs]], and parts of the neurocranium).
*   **Myotome (intermediate part):** Gives rise to all voluntary [[skeletal muscle]] of the trunk, limbs, and head.
*   **[[Dermatome]] (lateral part):** Forms the [[dermis]] of the skin over the dorsal regions of the body.

#### 2. Intermediate Mesoderm
The intermediate mesoderm is a narrow, longitudinal strip of tissue sandwiched between the paraxial mesoderm and the lateral plate mesoderm.
*   **Primary Function:** It is exclusively responsible for forming the components of the urogenital system.
*   **Derivatives:** It gives rise to the [[kidneys]] (nephrons of the mesonephros and metanephros), [[ureters]], the stroma of the gonads (testes and [[ovaries]]), and the smooth muscle and connective tissue of the reproductive ducts.

#### 3. Lateral Plate Mesoderm
The lateral plate mesoderm is the thin, outermost sheet of mesenchyme. During development, intercellular clefts appear within this layer and coalesce to form a large horseshoe-shaped cavity known as the **[[intraembryonic coelom]]** (which will form the body cavities: [[pericardial cavity]], pleural cavities, and peritoneal cavity). 

The formation of the intraembryonic coelom completely splits the lateral plate mesoderm into two distinct layers:

| Mesodermal Layer | Anatomical Association | Embryological Derivatives |
| :--- | :--- | :--- |
| **Somatopleuric mesoderm** *(Parietal layer)* | In direct contact with the overlying ectoderm (forms the body wall). | Gives rise to the appendicular skeleton (bones/cartilage of limbs), connective tissue of limbs and trunk, dermis of the ventral body wall, and the parietal serous membranes. |
| **Splanchnopleuric mesoderm** *(Visceral layer)* | In direct contact with the underlying endoderm (surrounds the primitive gut tube). | Forms the [[smooth muscle]] and connective tissues of the gastrointestinal tract and respiratory tract, visceral serous membranes, and the myocardium of the heart. |

*Note: The unsplit cranial-most portion of the lateral plate mesoderm forms the **septum transversum**, which contributes to the central tendon of the [[diaphragm]] and the stroma of the [[liver]].*

#### 4. Angioblastic and Cardiogenic Mesoderm
Specialized mesenchymal cells arising from the splanchnopleuric mesoderm and primitive streak differentiate into the cardiovascular structures.
*   **Derivatives:** Endocardium of the heart, endothelium of all blood and lymphatic vessels, circulating blood cells, and [[tissue macrophages]].

---

### Mnemonic for Mesoderm Derivatives
To easily remember the core subdivisions and their ultimate fates, use the mnemonic **"P.I.L.ots build the Body"**:

*   **P**araxial = **P**illars of the body (**P**osture/Axial Skeleton, **P**rotein/Skeletal Muscle, **P**osterior skin/Dermis).
*   **I**ntermediate = **I**nternal Plumbing (Urinogenital system: Kidneys and Gonads).
*   **L**ateral Plate = **L**ining and **L**imbs (Body cavities, visceral smooth muscle, and Appendicular Skeleton/Limbs).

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
