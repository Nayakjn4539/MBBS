---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 193
---

# Development of Hair

### Embryological Origins and Timeline
The development of a hair follicle and its associated structures (the pilosebaceous unit) involves complex interactions between the surface ectoderm and the underlying [[mesenchyme]]. 

*   **Origin:** The hair shaft and epithelial root sheath are derived from the surface ectoderm (epidermis), while the dermal papilla, dermal root sheath, and arrector pili muscle originate from the mesoderm.
*   **Timeline:** Development progresses in a cranio-caudal direction, beginning around postfertilization week 9 in the regions of the eyebrows, lips, and chin. 
*   **Postnatal Constraint:** New hair follicles do not develop after birth.

> [!warning] Diagram Alert
> Stages of hair follicle development showing the transition from placode to hair germ to bulbous peg with dermal papilla and the fully formed pilosebaceous unit

### Stages of Hair Development

#### 1. Hair Placode Stage (Week 9)
*   The initial sign of development is the formation of a hair placode, which is a focal collection of cells in the basal layer of the [[epidermis]]. 
*   This localized thickening develops adjacent to a concentration of mesenchymal cells in the underlying dermis.

#### 2. Hair Germ Stage (Weeks 13–15)
*   The germinal layer of the epidermis proliferates, causing the placode to elongate into a cylindrical mass called the hair germ.
*   This structure protrudes downwards into the [[dermis]], maintaining a close association with the primitive dermal papilla. 

#### 3. Hair Peg and Bulbous Peg Stage (Week 15)
*   The lower end of the downward epidermal growth expands significantly to become a bulbous peg.
*   The base of this expanded bulb is invaginated by a condensation of mesoderm, which matures into the dermal papilla. 
*   At this stage, migrating melanocytes are present individually within the hair peg and become abundant in the bulbous peg to provide pigmentation.

#### 4. Formation of the Pilosebaceous Unit
As the bulbous peg matures around postmenstrual week 15, two or three distinct swellings appear on its posterior wall:
1.  **Uppermost Swelling:** Forms the rudiment of the apocrine sweat gland (present only in specific regional follicles like the axilla and groin).
2.  **Middle Swelling:** Differentiates into the sebaceous gland, which produces sebum.
3.  **Lower Swelling (Bulb):** Serves as the attachment site for the arrector pili muscle. This small bundle of smooth muscle fibers differentiates from the adjacent mesenchyme and attaches the dermal root sheath of the follicle to the papillary layer of the dermis.

#### 5. Eruption and Maturation Stage (Week 18)
*   Cells in the lowermost region of the bulb (the hair matrix) divide actively, producing a pointed hair cone.
*   The proliferating germinal cells overlying the dermal papilla form the actual hair.
*   The hair cone grows upwards, canalizing a hair tract to reach the skin surface by approximately postmenstrual week 18.
*   The cells forming the wall of the initial epidermal downgrowth organize to become the epithelial root sheath.
*   Simultaneously, surrounding mesenchymal cells condense to form the outer dermal root sheath.

### Progression of Hair Types

| Hair Type | Characteristics | Timeline |
| :--- | :--- | :--- |
| **Lanugo hairs** | Short, downy hairs that lack a medulla; typically arranged in vortex-like tracts. | Produced prenatally; lengthen and darken around 6 months (weeks 21–24). |
| **Vellus hairs** | Fine, lightly pigmented hairs that replace the shed lanugo. | Replace lanugo hairs just prior to birth (except on eyebrows, eyelashes, and scalp). |
| **Intermediate hairs** | Thicker than vellus but not as coarse as terminal hairs. | Predominant hair type throughout childhood until puberty. |

### Congenital Anomalies of Hair

*   **Congenital alopecia:** Anomaly characterized by the total or partial absence of hair over the scalp; eyebrows and eyelashes may also be missing.
*   **Atrichia:** Complete absence of hair on any part of the body, often associated with other ectodermal defects like nail and teeth anomalies.
*   **[[Hypertrichosis]]:** Abnormal overgrowth of hair that can be localized (e.g., a tuft of hair over spina bifida occulta in the lumbar region) or generalized across the body.

> **Mnemonic for Hair Development Stages:**
> **P**lease **G**row **H**air **B**efore **E**ruption
> *   **P**lacode
> *   **G**erm
> *   **H**air peg
> *   **B**ulbous peg
> *   **E**ruption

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
