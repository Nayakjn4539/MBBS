---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 225
Date: 2026-10-02
Time: 10:34
video link:
---
# Hypothalamic and Pituitary Hormones

#### Hypothalamic Releasing and Inhibiting Hormones
The hypothalamus governs the anterior pituitary by releasing specific regulatory peptides. 

| Hypothalamic Hormone | Effect on Anterior Pituitary | Target Endocrine Hormone |
| :--- | :--- | :--- |
| **[[Corticotropin-releasing hormone]] (CRH)** | Stimulates release of [[Adrenocorticotropic hormone]] (ACTH) | [[Cortisol]] |
| **[[Thyrotropin-releasing hormone]] (TRH)** | Stimulates release of [[Thyroid-stimulating hormone]] (TSH) and [[Prolactin]] | Thyroid hormone |
| **[[Gonadotropin-releasing hormone]] (GnRH)** | Stimulates release of [[Follicle-stimulating hormone]] (FSH) and [[Luteinizing hormone]] (LH) | Sex steroids |
| **[[Growth hormone-releasing hormone]] (GHRH)** | Stimulates release of [[Growth hormone]] (GH) | Insulin-like growth factor 1 (IGF-1) |
| **[[Somatostatin]] (SST)** | Inhibits release of Growth hormone (GH) and Thyroid-stimulating hormone (TSH) | Decreased [[Insulin-like Growth Factors\|IGF-1]] |
| **[[Dopamine Precursor - Levodopa\|Dopamine]] (DA)** | Inhibits release of Prolactin | None |

#### Anterior Pituitary Hormones and Cell Types
Each hormone from the anterior pituitary is produced by specialized groups of cells, which are characterized as either acidophilic or basophilic.
*   **[[Somatotropes]] (Acidophilic):** Secrete Growth hormone (GH).
*   **[[Lactotropes]] (Acidophilic):** Secrete Prolactin (PRL).
*   **[[Gonadotropes]] (Basophilic):** Secrete Follicle-stimulating hormone (FSH) and Luteinizing hormone (LH).
*   **[[Thyrotropes]] (Basophilic):** Secrete Thyroid-stimulating hormone (TSH).
*   **[[Corticotropes]] (Basophilic):** Secrete Adrenocorticotropic hormone (ACTH).

> **Mnemonic:** To remember the major hormones of the Anterior Pituitary, use **FLAT PiG**:
> **F** = Follicle-stimulating hormone (FSH)
> **L** = Luteinizing hormone (LH)
> **A** = Adrenocorticotropic hormone (ACTH)
> **T** = Thyroid-stimulating hormone (TSH)
> **P** = Prolactin
> **i** = (ignore)
> **G** = Growth hormone (GH)

#### Clinical Pharmacology of the Hypothalamic-Pituitary Axis

##### 1. Growth Hormone (GH) Pathway
*   **Physiology:** Growth hormone is a 191-amino acid single-chain peptide that promotes bone growth, organ hyperplasia, and nitrogen retention. It interacts with cell surface JAK-STAT binding protein kinase receptors. Its primary metabolic and growth-promoting actions are mediated indirectly by Insulin-like growth factor-1 (IGF-1) produced mainly in the liver.
*   **Recombinant Agonists:** [[Somatotropin]] is the recombinant form of Growth hormone used for hormone deficiencies. 
*   **Inhibitors & Antagonists:**
    *   **Somatostatin analogues:** Octreotide, Lanreotide, and Pasireotide are synthetic analogs of somatostatin with longer half-lives. They bind to somatostatin receptors to suppress the release of GH and TSH. They are utilized in the treatment of[[Acromegaly]]] and secretory diarrhea associated with [[Neuroendocrine Neoplasms#Carcinoid Tumors|carcinoid tumors]].
    *   **GH Receptor Antagonists:** Pegvisomant directly blocks the effects of Growth hormone at the receptor level. 

##### 2. Prolactin Pathway
*   **Physiology:** Secreted by lactotropes and primarily regulated by tonic inhibition from hypothalamic Dopamine. 
*   **Pharmacotherapy:** Inhibited by dopamine agonists such as [[Bromocriptine]] and Cabergoline. These drugs are highly effective in treating [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]] and pituitary lactotrope adenomas. 

##### 3. Gonadotropin Pathway (FSH & LH)
*   **Physiology:** Both are glycoproteins that act synchronously to promote gametogenesis and gonadal hormone secretion.
*   **Pharmacotherapy:**
    *   **[[GnRH agonists]]:** Include Leuprolide, Goserelin, Triptorelin, Nafarelin, and Histrelin. Although they act as agonists, their continuous (non-pulsatile) administration leads to initial [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] and FSH release (the "flare" effect) followed by profound receptor desensitization and total blockade of gonadotropin secretion. This medical castration is widely used in advanced prostate carcinoma. 
    *   **[[GnRH antagonists]]:** Include Ganirelix, Degarelix, and Cetrorelix. These agents directly block the receptor, suppressing gonadotropin release without the initial flare effect.

##### 4. Adrenocorticotropic Hormone (ACTH) Pathway
*   **Physiology:** ACTH is derived from a large precursor protein called [[Pro-opiomelanocortin]] (POMC) through proteolytic processing. It stimulates the [[adrenal cortex]] to synthesize and secrete cortisol. 
*   **Pharmacotherapy:** Cosyntropin is a synthetic form of ACTH used therapeutically and diagnostically. Corticorelin, a bovine corticotropin-releasing hormone, acts similarly to the natural hypothalamic hormone.

##### 5. Thyroid-Stimulating Hormone (TSH) Pathway
*   **Physiology:** Controls the synthesis and release of [[thyroid hormones]]. Stimulated by hypothalamic Thyrotropin-releasing hormone (TRH). 
*   **Pharmacotherapy:** Protirelin is a synthetic formulation of Thyrotropin-releasing hormone (TRH), and exogenous thyrotropin preparations are available for specific clinical applications.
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
