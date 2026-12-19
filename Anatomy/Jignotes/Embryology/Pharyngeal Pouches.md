---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 208
---

# Pharyngeal Pouches

#### Development and General Features
The primitive pharynx is derived from the cranial-most part of the foregut. During embryonic development, the endoderm lining the [[pharynx]] is pushed outward in the intervals between adjacent [[pharyngeal arches]] to form a series of balloon-like diverticula known as endodermal pouches or pharyngeal pouches. 
*   There are five pairs of pharyngeal pouches.
*   The fifth pouch is rudimentary, exists for a brief period, and subsequently fuses with the fourth pouch to form the caudal pharyngeal complex.
*   Each pouch differentiates into specific vital structures of the head and neck region, contributing to the formation of the ear, lymphoid organs, and endocrine glands.

> [!warning] Diagram Alert
> coronal section of the embryonic pharynx showing the arrangement of pharyngeal arches, pharyngeal pouches, and pharyngeal clefts

#### Derivatives of the Pharyngeal Pouches
The derivatives of the pharyngeal pouches are classified into ventral and lateral derivatives, with the lateral ones further dividing into dorsal and ventral wings (except for the first pouch).

**First Pharyngeal Pouch**
*   The ventral part of this pouch is obliterated by the developing [[tongue]].
*   The dorsal part of the first pouch receives a contribution from the dorsal part of the second pouch to form a diverticulum called the tubotympanic recess.
*   The proximal portion of the tubotympanic recess gives rise to the auditory tube (also known as the pharyngotympanic tube or [[Eustachian tube]]).
*   The distal expanded portion forms the [[middle ear cavity]] (or tympanic cavity) and the tympanic antrum (or [[mastoid antrum]]).
*   The endodermal lining of this pouch also forms the inner mucous layer of the [[tympanic membrane]].

**Second Pharyngeal Pouch**
*   The epithelial lining of the ventral part of the second pouch proliferates to form solid cords known as tonsillar buds, which grow into the surrounding mesoderm to eventually form the [[palatine tonsil]] and the tonsillar fossa.
*   Lymphatic tissue infiltrates this mesoderm between the 3rd and 5th months of development.
*   The remnant of the pouch cavity remains in the adult as the intratonsillar cleft (or tonsillar crypts).
*   The dorsal part contributes to the formation of the tubotympanic recess.

**Third Pharyngeal Pouch**
As development progresses, the communication of this pouch with the pharynx narrows and is eventually cut off, giving rise to structures that migrate outside the pharynx.
*   **Dorsal wing:** Differentiates into the solid cellular mass of the inferior parathyroid gland (or parathyroid III).
*   **Ventral wing:** The epithelium proliferates to form the [[thymus]].
*   *Migration:* The thymus descends into the [[superior mediastinum]], pulling the inferior parathyroid gland along with it. This explains why parathyroid III rests on the dorsal surface of the lower pole of the [[thyroid gland]], anatomically inferior to the derivatives of the fourth pouch.

**Fourth Pharyngeal Pouch**
*   **Dorsal wing:** Forms the superior parathyroid gland (or parathyroid IV). It makes contact with the migrating thyroid gland and assumes a superior position compared to the third pouch derivative.
*   **Ventral wing:** Its specific independent derivative is often debated, but it contributes to the thyroid gland.

**Fifth Pharyngeal Pouch**
*   The fifth pouch appears briefly and merges with the fourth pouch to form the caudal pharyngeal complex.
*   It gives rise to the ultimobranchial body, which incorporates into the developing thyroid gland.
*   [[Neural crest cells]] migrate into the ultimobranchial body and differentiate into the [[parafollicular cells]] (or C cells) of the thyroid gland, which are responsible for secreting [[calcitonin]].

#### Summary of Pharyngeal Pouch Derivatives

| Pouch | Dorsal Wing Derivatives | Ventral Wing Derivatives | Associated Structures |
| :--- | :--- | :--- | :--- |
| **1st Pouch** | Tubotympanic recess (auditory tube, tympanic cavity, mastoid antrum) | Obliterated by the tongue | Inner layer of tympanic membrane |
| **2nd Pouch** | Contributes to tubotympanic recess | Palatine tonsil, tonsillar fossa | Intratonsillar cleft |
| **3rd Pouch** | Inferior parathyroid gland (Parathyroid III) | Thymus | Descends into superior mediastinum |
| **4th Pouch** | Superior parathyroid gland (Parathyroid IV) | Contributes to thyroid gland | Attaches to upper pole of thyroid gland |
| **5th Pouch** | N/A | Ultimobranchial body | Parafollicular cells (C cells) |

> [!warning] Diagram Alert
> flowchart showing the fate and derivatives of the five endodermal pharyngeal pouches

#### Clinical Applications and Anatomical Correlates

*   **[[DiGeorge syndrome]]:** This is an anomaly resulting from a microdeletion on chromosome 22 (22q11.2 deletion syndrome), affecting the proper development of the third and fourth pharyngeal pouches. It is clinically characterized by the absence or hypoplasia of the thymus and [[parathyroid glands]], leading to impaired cell-mediated immunity (due to a lack of T-lymphocytes) and [[hypocalcemia]] (due to a lack of parathyroid hormone), respectively.
*   **Branchial cyst / Cervical fistula:** Sometimes, internal remnants of the pharyngeal pouches (especially the second pouch) can persist and form a branchial fistula opening internally into the tonsillar fossa of the pharynx.

**Mnemonic for Pharyngeal Pouch Derivatives:**
**E**ar, **T**onsil, **B**ottom **T**o **T**op
*   **1st:** **E**ar (auditory tube, middle ear cavity)
*   **2nd:** **T**onsils (palatine tonsil)
*   **3rd:** **B**ottom parathyroid (inferior parathyroid gland) & **T**hymus
*   **4th/5th:** **T**op parathyroid (superior parathyroid gland) & C-cells (ultimobranchial body)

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
