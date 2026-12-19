---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 841
---

# Adenohypophysis

### Embryology and Anatomy
The adenohypophysis, commonly known as the anterior pituitary gland, constitutes approximately 80% of the total mass of the [[pituitary gland]]. 

*   **Embryological Origin:** It develops from Rathke's pouch, which is an upward epithelial evagination from the roof of the embryonic [[pharynx]]. 
*   **Location:** It lies within a bony cavity at the base of the brain called the sella turcica (part of the sphenoid bone).
*   **Anatomical Divisions:** It is classically divided into three parts:
    1.  **Pars distalis:** The largest, major secretory portion.
    2.  **Pars tuberalis:** An upward extension that wraps around the pituitary stalk (infundibulum).
    3.  **Pars intermedia:** The intermediate lobe. While well-developed in some animals, it is rudimentary in humans and largely incorporated into the anterior lobe. It is responsible for secreting melanocyte-stimulating hormone (MSH).

> [!warning] Diagram Alert
> Anatomical structure of the pituitary gland showing the pars distalis, pars tuberalis, and pars intermedia within the sella turcica

### The Hypothalamo-Hypophyseal Portal System
Unlike the posterior pituitary, which receives direct neural projections, the adenohypophysis is highly vascular and receives almost its entire blood supply via the [[hypothalamo-hypophyseal portal system]].
*   **Mechanism:** Hypothalamic releasing hormones and hypothalamic inhibiting hormones (such as TRH, CRH, GnRH, GHRH, and Somatostatin) are synthesized by parvocellular neurons in the Adrenal Gland.
*   These neurohormones are secreted into a **primary capillary plexus** located in the median eminence.
*   They travel down the pituitary stalk via **portal hypophyseal vessels** to a **secondary capillary plexus** in the anterior pituitary.
*   Here, the hormones diffuse out of the fenestrated capillaries to bind to specific receptors on the anterior pituitary endocrine cells, stimulating or inhibiting their secretions.

> [!warning] Diagram Alert
> Hypothalamo-hypophyseal portal system showing the primary plexus in the median eminence, portal vessels, and secondary plexus in the pars distalis

### Histology and Cell Types
The glandular cells of the adenohypophysis are arranged in interlacing cords surrounded by an extensive network of sinusoidal fenestrated capillaries. Based on their affinity for histological dyes, the cells are broadly classified into acidophils (stain strongly with acidic dyes), [[basophils]] (stain with basic dyes), and chromophobes (stain poorly, representing resting or depleted cells). 

Specifically, five distinct functional cell types secrete six major hormones:

| Cell Type | Histological Classification | Proportion of Cells | Hormone Secreted | Target Organ/Action |
| :--- | :--- | :--- | :--- | :--- |
| **[[Somatotropes]]** | Acidophils | ~50% | [[Growth hormone]] (GH / Somatotropin) | Liver, bone, muscle (promotes overall growth) |
| **[[Gonadotropes]]** | Basophils | ~20% | [[Follicle-stimulating hormone]] (FSH) & [[Luteinizing hormone]] (LH) | Gonads (ovaries and testes) |
| **[[Lactotropes]]** (Mammotropes) | Acidophils | 10-30% | [[Prolactin]] (PRL) | Mammary glands (promotes milk production) |
| **[[Corticotropes]]** | Basophils | ~10% | [[Adrenocorticotropic hormone]] (ACTH) | Adrenal cortex (stimulates cortisol release) |
| **[[Thyrotropes]]** | Basophils | ~5% | [[Thyroid-stimulating hormone]] (TSH) | Thyroid gland (stimulates T3/T4 synthesis) |

*(Note: Proportions of cell types can vary depending on physiological demands, such as pregnancy, which greatly increases lactotropes.)*

**ðŸ’¡ Mnemonic for Anterior Pituitary Hormones:**
**FLAT PeG**
*   **F** = FSH
*   **L** = [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]
*   **A** = ACTH
*   **T** = TSH
*   **P** = Prolactin
*   **G** = Growth Hormone

**ðŸ’¡ Mnemonic for Cell Staining:**
*   **GPA**: **G**rowth hormone and **P**rolactin are **A**cidophils.
*   **B-FLAT**: **B**asophils are **F**SH, **L**H, **A**CTH, **T**SH.

### Chemical Nature of Anterior Pituitary Hormones
All anterior pituitary hormones are peptides or proteins. They can be subdivided structurally:
*   **Polypeptide hormones:** Growth hormone, Prolactin, and ACTH.
*   **Glycoprotein hormones:** TSH, FSH, and LH. These three hormones are heterodimers consisting of two subunits: an identical alpha subunit (shared among all three, as well as with placental hCG) and a unique beta subunit that confers the specific biological and physiological activity of the hormone.

### Applied Physiology / Clinical Correlations
*   **Panhypopituitarism:** A condition involving global insufficiency of anterior pituitary hormones. It presents with multiple deficits, including atrophy of the [[adrenal cortex]] and gonads, depressed thyroid function, hypoglycemia, pallor, growth inhibition (in children), and extreme sensitivity to stress.
*   **[[Sheehan Syndrome|Sheehan's syndrome]]:** A specific form of panhypopituitarism caused by ischemic infarction of the anterior pituitary following severe postpartum hemorrhage or shock. 
*   **[[Pituitary dwarfism]]:** Caused by a deficiency in Growth hormone during childhood, leading to stunted physical growth, decreased muscle mass, and delayed bone/sexual maturation, but generally normal mental development.
*   **[[Gigantism]]:** Caused by hypersecretion of Growth hormone (usually from an acidophilic tumor) *before* the closure of the epiphyseal plates in long bones.
*   **[[Acromegaly]]:** Caused by hypersecretion of Growth hormone *after* epiphyseal closure, leading to characteristic thickening of bones in the face (acromegalic facies, prognathism), hands, and feet, along with visceromegaly and [[osteoarthritis]].
*   **Pituitary tumors (Adenomas):** Overgrowth of specific cell types, such as acidophilic tumors causing acromegaly, or corticotrope (basophilic) tumors causing Cushing's disease due to excess ACTH.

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
