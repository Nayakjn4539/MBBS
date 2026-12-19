---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 960
---


# Parathyroid Hormone-Related Peptide (PTHrP)

### Overview and Structural Characteristics
Parathyroid hormone-related peptide (PTHrP) is a peptide paracrine hormone that regulates cellular proliferation, differentiation, and local tissue functions rather than systemic calcium balance in normal adults. 

* **Structural Homology:** The first 30 to 34 [[amino acids]] at the N-terminus of PTHrP share significant structural homology with [[parathyroid hormone]] (PTH). The first 34 amino acids are sufficient for full biological activity. 
* **Divergence:** After the first 13 amino acids, the sequence of PTHrP begins to diverge significantly from PTH.
* **Receptor Activation:** Because of their structural similarity, PTHrP binds to and activates the same hPTH/PTHrP receptor (Type 1 PTH receptor) as systemic PTH.

### Mechanism of Action
* PTHrP binds to the [[G Proteins|G-protein coupled receptor]] (hPTH/PTHrP receptor).
* It activates phospholipase C (PLC) via the Gq protein pathway.
* This activation results in the elevation of intracellular calcium concentrations and subsequent cellular responses depending on the target tissue.

> [!warning] Diagram Alert
> schematic representation showing the binding of both PTH and PTHrP to the common hPTH/PTHrP receptor and the subsequent activation of intracellular second messenger pathways

### Physiological Functions
Unlike PTH, normal PTHrP secretion is *not* regulated by circulating [[calcium]] levels and does *not* play a role in normal adult systemic [[calcium homeostasis]] or [[phosphate homeostasis]]. Instead, it acts primarily as a local paracrine hormone or autocrine factor:

**1. Fetal Development and Growth**
* **[[Placenta Functions|Placenta]]:** Regulates calcium transport across the placenta from mother to fetus.
* **Long bones:** Acts as a critical regulator of chondrocyte proliferation and cellular differentiation in the epiphyseal growth plate.

**2. Pregnancy and Lactation**
* **Breast tissue:** Produced by the mammary glands during [[Physiology of Lactation|lactation]].
* **[[Bone resorption]]:** Promotes maternal bone resorption to supply adequate calcium for milk production.
* **Milk Production:** Facilitates calcium transport directly into [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]].

**3. Adult Tissue Homeostasis**
* **Cellular Proliferation:** Produced by and regulates proliferation and differentiation in the skin, hair follicles, and non-lactating breast.
* **Smooth muscle relaxation:** Mediates relaxation in response to stretch in specific tissues, including:
  * [[Blood vessels]] (vasodilation)
  * [[Uterus]] (myometrial relaxation)
  * [[Urinary bladder]]

### Clinical Significance: Hypercalcemia of Malignancy
While PTHrP functions locally in healthy adults, it can cause severe systemic disease when pathologically elevated.

* **Pathophysiology:** Certain [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]] (e.g., squamous cell carcinomas, [[breast cancer]], [[renal cell carcinoma]]) can secrete massive, uncontrolled levels of PTHrP into the systemic circulation.
* **Clinical Presentation:** Because PTHrP binds to systemic PTH receptors, it mimics the actions of PTH on bone and kidneys, leading to extensive bone resorption and renal calcium reabsorption.
* **Diagnosis:** This condition is known as hypercalcemia of malignancy. Patients present with severe [[hypercalcemia]] and symptoms identical to [[Hyperparathyroidism#Primary Hyperparathyroidism|primary hyperparathyroidism]], but laboratory tests will reveal **low/suppressed intact PTH levels** and **highly elevated PTHrP levels**.

### Comparison of PTH and PTHrP

| Feature | Parathyroid Hormone (PTH) | Parathyroid Hormone-Related Peptide (PTHrP) |
| :--- | :--- | :--- |
| **Primary Source** | [[Chief cells]] of the [[parathyroid gland]] | Skin, [[hair]], breast, placenta, various tumors |
| **Primary Function** | Systemic calcium homeostasis | Local paracrine regulation, cell proliferation, smooth muscle relaxation |
| **Regulated By** | Low circulating serum calcium (via calcium-sensing receptor) | Stretch, developmental factors, local tissue signals (Not regulated by serum calcium) |
| **Receptor** | hPTH/PTHrP receptor | hPTH/PTHrP receptor |
| **Associated Pathology** | Primary hyperparathyroidism, [[Hypoparathyroidism]] | Hypercalcemia of malignancy |

### Mnemonic
To easily remember the diverse sites of action and functions of **PTHrP**, remember **P-T-H-R-P**:
* **P** - **Placenta** (regulates fetal calcium transport)
* **T** - **Tumors** (causes hypercalcemia of malignancy)
* **H** - **Hair** and Skin (regulates local proliferation)
* **R** - **Relaxation** (relaxes stretched smooth muscle in bladder/uterus/vessels)
* **P** - **Pregnancy** / Postpartum (facilitates calcium transport into milk during lactation)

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
