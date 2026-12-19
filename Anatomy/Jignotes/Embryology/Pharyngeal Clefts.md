---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 207
---
# Pharyngeal Clefts

### Pharyngeal Clefts (Ectodermal Clefts)

During the embryonic period, the [[pharyngeal arches]] are separated externally by a series of grooves or depressions known as pharyngeal clefts (or ectodermal clefts). They appear sequentially in a craniocaudal direction. 

*   **Origin:** They are formed by the invagination of the surface ectoderm that lines the outside of the pharyngeal apparatus.
*   **Quantity:** Initially, there are four pairs of pharyngeal clefts visible externally on the developing embryo.
*   **Function:** They provide external separation between the mesenchymal cores of the pharyngeal arches and interact with the corresponding [[pharyngeal pouches]] (endoderm) to form the [[pharyngeal membranes]].

> [!warning] Diagram Alert
> lateral view of embryo showing pharyngeal arches and the corresponding pharyngeal clefts separating them

---

### Derivatives of the Pharyngeal Clefts

While there are originally four clefts, only the first cleft gives rise to permanent adult structures. The remaining clefts are normally obliterated during development.

#### 1. The First Pharyngeal Cleft
The first ectodermal cleft is located between the first (mandibular arch) and second (hyoid arch) pharyngeal arches.
*   **Dorsal Part:** This portion persists and deepens to develop into the epithelial lining of the external acoustic meatus (external auditory canal).
*   **Ventral Part:** This section is normally obliterated during embryonic development.
*   **Corresponding Membrane:** The ectoderm of the first cleft contacts the endoderm of the first pouch (with intervening mesoderm) to form the [[tympanic membrane]]. The first cleft specifically forms the outer **cuticular layer** (stratified squamous epithelium) of the tympanic membrane.
*   **Surrounding Structures:** Six mesodermal swellings known as auricular hillocks appear on the first and second arches directly surrounding the opening of the first cleft. These hillocks fuse to form the [[auricle]] (pinna) of the [[external ear]].

#### 2. The Second, Third, and Fourth Pharyngeal Clefts
These clefts do not form any permanent normal adult structures due to the rapid proliferation and overgrowth of the second pharyngeal arch.
*   **Formation of the Cervical Sinus:** The rapid downward growth of the mesenchyme of the second pharyngeal arch causes it to overhang and extend caudally, covering the third and fourth arches.
*   **Obliteration:** The overhanging lower border of the second arch fuses with the epicardial ridge (tissue caudal to the arches). The space temporarily trapped beneath this overgrowth is lined by ectoderm and is known as the cervical sinus.
*   **Final Fate:** Normally, the cervical sinus and the enclosed second, third, and fourth pharyngeal clefts undergo complete obliteration, giving the neck a smooth external contour.

> [!warning] Diagram Alert
> sequential cross sections showing the overgrowth of the second pharyngeal arch and the formation and obliteration of the cervical sinus

---

### Summary Table of Pharyngeal Cleft Derivatives

| Pharyngeal Cleft | Embryonic Fate | Adult Derivative |
| :--- | :--- | :--- |
| **First Cleft** (Dorsal part) | Persists and deepens | Epithelial lining of the external acoustic meatus |
| **First Cleft** (Membrane contact) | Persists | Outer cuticular layer of the tympanic membrane |
| **First Cleft** (Ventral part) | Obliterated | None |
| **Second Cleft** | Covered by 2nd arch, forms cervical sinus | Obliterated (None normally) |
| **Third Cleft** | Covered by 2nd arch, forms cervical sinus | Obliterated (None normally) |
| **Fourth Cleft** | Covered by 2nd arch, forms cervical sinus | Obliterated (None normally) |

---

### Congenital Anomalies of the Pharyngeal Clefts

Anomalies generally arise from the failure of the cervical sinus to obliterate or defective closure of the pharyngeal clefts.

*   **Branchial Cyst (Cervical Cyst):** 
    *   Occurs due to the persistence of the cervical sinus (remnants of the 2nd, 3rd, or 4th clefts).
    *   Presents as a painless, fluctuant swelling in the lateral neck, typically located just below the angle of the mandible, along the anterior border of the sternocleidomastoid muscle.
*   **Branchial Sinus (External or Internal):**
    *   *External Branchial Sinus:* Occurs if a branchial cyst ruptures externally, establishing a blind-ending tract that opens onto the skin of the neck (usually along the anterior border of the sternocleidomastoid muscle).
    *   *Internal Branchial Sinus:* Occurs if the cyst opens internally into the pharynx, usually in the tonsillar fossa.
*   **Branchial Fistula (Cervical Fistula):** 
    *   An abnormal, open communication connecting the external skin of the neck with the internal pharynx.
    *   Results from the failure of closure of the 2nd branchial cleft combined with the rupture of the corresponding pouch. The tract typically passes between the internal and external carotid arteries and opens internally into the tonsillar fossa.
*   **Pre-auricular Sinus:**
    *   Small pits or sinuses located anterior to the auricle.
    *   Result from incomplete fusion of the auricular hillocks of the first and second pharyngeal arches around the first cleft. They can become chronically infected and require surgical excision.

> [!warning] Diagram Alert
> lateral view of the neck illustrating the locations of a branchial cyst, branchial sinus, and the tract of a branchial fistula relative to the sternocleidomastoid muscle

---

### Mnemonic

To remember the only cleft that gives rise to a permanent adult structure, use the mnemonic **"Clefts are for the Ear's Cleft"**:
*   The **1st Cleft** forms the **1st** part of the ear you see -> The outside hole! 
*   **EAM** = **E**ctoderm forms the **A**coustic **M**eatus (External).

---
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
