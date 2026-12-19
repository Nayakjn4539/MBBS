---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1006
---

# Sertoli Cells

### Structure and Functional Anatomy

Sertoli cells, also known as **sustentacular cells** or **nurse cells**, are highly specialized, irregularly shaped, large columnar epithelial cells located within the testes. 

*   **Location:** They form the major cellular mass of the seminiferous epithelium and extend from the basal lamina to the luminal surface of the seminiferous tubule.
*   **Morphology:** They possess a prominent nucleus, abundant mitochondria, and are rich in [[glycogen]]. The apical portion of these cells features small pits or deep folds of cytoplasm where the heads of developing spermatozoa are buried during maturation.
*   **Cellular Relationships:** About 10 to 12 spermatids are typically attached to a single Sertoli cell. They maintain intimate contact with germ cells through cytoplasmic bridges, guiding them toward the lumen as they advance through the stages of [[spermatogenesis]].

> [!warning] Diagram Alert
> histological cross-section of a seminiferous tubule showing a Sertoli cell spanning from the basal lamina to the lumen, illustrating tight junctions and developing sperm cells at different stages

### The Blood-Testis Barrier (BTB)

One of the most critical structural features of Sertoli cells is the formation of tight junctions (occluding junctions) between adjacent cells near the basal lamina. 

*   **Compartmentalization:** These tight junctions divide the seminiferous epithelium into two distinct compartments:
    1.  **Basal compartment:** Contains spermatogonia and early-stage primary spermatocytes.
    2.  **Adluminal compartment:** Contains later-stage primary spermatocytes, secondary spermatocytes, spermatids, and mature spermatozoa.
*   **Functions of the BTB:**
    *   **Immunological Shield:** Spermatogenic cells exhibit surface antigens that the body's immune system does not recognize as "self." The BTB prevents these antigenic products from entering the systemic circulation, thereby preventing an autoimmune response against the sperm.
    *   **Chemical Barrier:** It protects developing germ cells from blood-borne noxious agents and toxins.
    *   **Microenvironment Regulation:** It maintains a highly specific luminal composition (rich in [[androgens]], [[estrogens]], potassium, inositol, [[glutamic acid]], and [[aspartic acid]]) that is distinctly different from blood plasma.

### Physiological Functions of Sertoli Cells

Sertoli cells are indispensable for male reproduction, playing a multi-faceted role in the survival, nourishment, and maturation of male germ cells.

#### 1. Support and Nutrition
*   They act as **nurse cells**, providing vital structural support and transferring nutrients to the developing sperm cells.
*   They synthesize [[Iron|transferrin]], an iron-transport protein that delivers essential iron to the developing spermatozoa.

#### 2. Phagocytosis
*   During [[spermiogenesis]] (the final maturation of spermatids into spermatozoa), the germ cells shed excess cytoplasm known as residual bodies.
*   Sertoli cells act as phagocytes, engulfing and consuming this residual cytoplasm to recycle nutrients and clear the tubule.

#### 3. Secretion of Tubular Fluid
*   They secrete a large volume of fluid into the lumen of the seminiferous tubule.
*   This fluid creates the appropriate bathing medium for the sperm and provides the mechanical force required for the translocation of immotile spermatozoa from the seminiferous tubule into the rete testis and subsequently the epididymis.

#### 4. Support of Spermiation
*   **Spermiation** is the process of detaching mature spermatozoa from the Sertoli cells into the tubular lumen.
*   Sertoli cells produce a plasminogen activator that converts plasminogen to Fibrinolytics (a proteolytic enzyme), which assists in breaking down the physical attachments to release the sperm.

### Endocrine and Paracrine Secretions

Sertoli cells express receptors for [[Follicle-stimulating hormone]] (FSH) on their cell membranes and receptors for [[testosterone]] within their nuclei. They serve as the primary target for FSH within the testes and produce several crucial regulatory factors:

| Secretion / Factor | Physiological Role |
| :--- | :--- |
| **Androgen-binding protein (ABP)** | Binds testosterone and estrogens, concentrating them within the seminiferous tubules to levels much higher than in the systemic circulation, which is essential for spermatogenesis. |
| **Inhibin B** | A glycoprotein hormone that provides negative feedback to the anterior pituitary, specifically suppressing the secretion of FSH. |
| **Activins** | Work in opposition to inhibins; secreted after puberty to stimulate the release of FSH from the pituitary gland. |
| **[[Mullerian inhibiting substance]] (MIS) / AMH** | Secreted during fetal life; causes the regression of the Mullerian ducts (preventing female reproductive tract formation) and aids in the descent of the testes into the scrotum. |
| **Aromatase (CYP19)** | An enzyme that converts Leydig cell-derived testosterone into the potent estrogen estradiol-17Î², which locally enhances spermatogenesis. |

> [!warning] Diagram Alert
> flowchart showing the hypothalamic-pituitary-testis axis highlighting the role of FSH on Sertoli cells, the production of ABP, and the negative feedback loop mediated by Inhibin B

### Easy to Remember Mnemonic

To remember the comprehensive functions of Sertoli cells, use the mnemonic **S-E-R-T-O-L-I**:

*   **S** - **Support**, protect, and nourish developing sperm.
*   **E** - **Estrogen** synthesis (via Aromatase conversion of testosterone).
*   **R** - **Reabsorb** residual bodies via phagocytosis.
*   **T** - **Tubular fluid** and **Transferrin** secretion.
*   **O** - **Occluding junctions** (form the [[Blood-Testis Barrier]]).
*   **L** - **Local** testosterone concentration via Androgen-binding protein (ABP).
*   **I** - **Inhibin B** (and MIS/Activins) secretion.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
