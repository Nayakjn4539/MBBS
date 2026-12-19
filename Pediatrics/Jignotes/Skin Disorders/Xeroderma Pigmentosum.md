---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 506
---

# Xeroderma Pigmentosum

#### Etiology and Pathogenesis
* **Inheritance Pattern:** It is an **autosomal recessive disorder**.
* **Molecular Defect:** The condition is caused by a defect in the **[[nucleotide excision repair]]** pathway, which is responsible for fixing photodamaged **[[DNA]]**. 
* Because the cells cannot repair DNA damage caused by ultraviolet (UV) light, the child suffers from accelerated photoaging and a drastically increased risk of cutaneous and ocular malignancies.

> [!warning] Diagram Alert
> flowchart showing defective nucleotide excision repair leading to accumulation of photodamaged dna and subsequent malignant transformation

#### Clinical Features
The clinical manifestations typically begin in infancy and progressively worsen over time.

* **Cutaneous Manifestations:**
  * **Extreme photosensitivity**: Initially presents in infancy as severe, acute **sunburn** reactions.
  * **Pigmentary Changes:** Over the next 2 to 3 years, the child develops diffuse **hyperpigmentation** (manifesting as freckle-like macules) interspersed with **hypopigmented lesions**.
  * These pigmentary changes predominantly occur on photoexposed areas of the skin, superimposed on a background of prominent **xerosis** (excessively dry skin).
* **Ocular Manifestations:**
  * **Photophobia** (extreme sensitivity to light).
  * Inflammatory eye conditions including **[[conjunctivitis]]** and **[[keratitis]]**.
  * Development of **corneal opacities**.
* **Neurological Manifestations:**
  * Neurological involvement is observed in approximately one-third of the patients.

#### Complications and Malignancies
Due to the complete inability to repair UV-induced DNA damage, affected children are at an extremely high risk for early-onset neoplasms.
* **Premalignant Lesions:** High susceptibility to developing **actinic keratoses**.
* **Skin Cancers:** Rapid progression to **[[basal cell carcinoma]]**, **[[squamous cell carcinoma]]**, and **[[melanoma]]**.
* **Ocular Neoplasms:** Malignancies frequently involve the **eyelids** and the **conjunctiva**.

#### Management and Treatment
Since there is no cure for the underlying genetic defect, the management approach relies heavily on strict prevention, chemoprevention, and early surgical intervention.

| Management Strategy | Clinical Details |
| :--- | :--- |
| **Strict Photoprotection** | Rigorous avoidance of sun exposure is mandatory. This requires extreme lifestyle modifications and the continuous, liberal use of high-SPF **sunscreens**. |
| **Medical Therapy** | The use of topical and systemic **[[Isotretinoin\|retinoids]]** is indicated to delay and reduce the development of **neoplasias**. |
| **Tumor Surveillance** | Frequent, lifelong **oncosurveillance** is critical to catch malignancies at their earliest, most treatable stages. |
| **Surgical/Targeted Therapy**| Immediate excision and appropriate treatment of any identified **premalignant lesions** and **[[malignant skin lesions]]**. |

#### Mnemonic for Xeroderma Pigmentosum: **XP DNA**
* **X** - **Xerosis** (dry skin) and e**X**treme **photosensitivity**
* **P** - **Pigmentary changes** (freckles and hypopigmentation) & **Photophobia**
* **D** - **DNA repair defect** (**nucleotide excision repair**)
* **N** - **Neurological involvement** (seen in 1/3 of patients)
* **A** - **Actinic keratoses** & **Autosomal recessive inheritance**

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
