---
status: pending
tags: []
subject: Pharmacology
topic: Tetracyclines And Chloramphenicol
up: 973
---
# Demeclocycline

Demeclocycline is a first-generation tetracycline antibiotic that is uniquely characterized by its prominent secondary pharmacological effect: the inhibition of [[antidiuretic hormone]] (ADH). While originally developed as a broad-spectrum antibacterial agent, its primary clinical utility in modern medicine is largely endocrine-related.

#### Classification and Structure
*   **Class:** First-generation tetracycline (Biosynthetic).
*   **Related Drugs in Class:** [[Antibacterials that Cause misreading of m-RNA|Tetracycline]], Chlortetracycline, [[Oxytetracycline]].

#### Mechanisms of Action
Demeclocycline exhibits a dual mechanism of action depending on the target tissue:

1.  **Endocrine / Renal Action (Anti-ADH Effect):**
    *   Acts as a vasopressin antagonist in the kidneys.
    *   Specifically blocks the V2 receptor in the renal collecting ducts.
    *   Inhibits the water-retaining action of ADH, thereby promoting diuresis (water excretion).
2.  **Antimicrobial Action (Bacteriostatic):**
    *   Binds to the 30S ribosomal subunit of bacteria.
    *   Inhibits the attachment of aminoacyl-tRNA to the A-site, effectively halting bacterial protein synthesis. 

> [!warning] Diagram Alert
> flowchart showing the mechanism of demeclocycline blocking ADH at the V2 receptor in the collecting duct leading to diuresis

#### Clinical Uses

| Condition | Rationale for Demeclocycline Use | Route & Duration |
| :--- | :--- | :--- |
| **Syndrome of Inappropriate Antidiuretic Hormone (SIADH)** | Exhibits potent anti-ADH action; forces the kidneys to excrete excess free water and corrects the underlying fluid overload. | Oral administration, highly effective for **chronic treatment**. |
| **[[Hyponatremia]]** | Used specifically for euvolemic or hypervolemic hyponatremia driven by excess [[Antidiuretic Hormone\|vasopressin]]. | Administered orally to gradually raise serum sodium levels. |
| **Bacterial infections** | Broad-spectrum coverage typical of [[tetracyclines]] (Gram-positive, Gram-negative, atypical bacteria). | Rarely used clinically for infections today due to safer alternatives and its profound renal side effects. |

#### Adverse Effects and Toxicity
Because demeclocycline is a tetracycline antibiotic, it carries the class-specific side effects, plus unique renal toxicities:
*   **[[Nephrogenic Diabetes Insipidus]]**: This is the maximal and most unique toxicity associated with demeclocycline. By blocking the V2 receptor, it induces a state of [[diabetes insipidus]], causing massive polyuria and polydipsia. (Note: This "toxicity" is exactly why it is used therapeutically in SIADH).
*   **Photosensitivity**: High risk of severe sunburns and skin reactions upon exposure to UV light.
*   **Bone and Dental Defects**: Like all tetracyclines, it chelates calcium and deposits in developing teeth and bones. It causes yellow discoloration of teeth and inhibits bone growth. 
*   **Contraindications**: Strictly contraindicated in **pregnancy**, **breastfeeding mothers**, and **children** (due to the bone/teeth effects), and must be avoided with antacids (which decrease oral absorption). 

#### Memory Aid / Mnemonic
To remember the unique use of Demeclocycline, remember the **4 D's**:
*   **D**emeclocycline
*   **D**eclines A**D**H
*   **D**iuresis (Promotes it)
*   **D**iabetes Insipidus (Causes it as a side effect)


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
