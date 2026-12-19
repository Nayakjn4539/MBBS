---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 226
Date: 2026-09-16
Time: 19:50
video link:
---

# Somatotropin

### Somatotropin (Recombinant [[Growth Hormone]])

Somatotropin is the recombinant form of human growth hormone (GH), which is normally secreted by the anterior pituitary gland. It is a 191-amino acid, single-chain peptide that plays a critical role in normal growth, development, and metabolic homeostasis. 

> [!warning] Diagram Alert
> flowchart showing the regulation of growth hormone secretion from the hypothalamus to the anterior pituitary, its action on the liver to produce IGF-1, and subsequent metabolic and growth effects on target tissues

#### 1. Mechanism of Action
The physiological effects of somatotropin are mediated through both direct actions on target cells and indirect actions mediated by secondary messenger hormones.

*   **Receptor Binding:** Somatotropin acts on cell surface JAK-STAT binding protein kinase receptors. 
*   **Signal Transduction:** The binding of one GH molecule to the extracellular domain of a growth hormone receptor dimer results in a conformational change. This activates the intracellular domain to associate with cytoplasmic JAK-STAT tyrosine-protein kinase, resulting in specific gene expression and metabolic effects.
*   **Indirect Action:** The most significant growth-promoting and nitrogen-retaining actions are exerted indirectly through the production of Somatomedins, primarily Insulin-like growth factor-1 ([[Insulin-like Growth Factors|IGF-1]]) and Insulin-like growth factor-2 (IGF-2). The liver is the major source of circulating IGF-1, while IGF-1 produced by other target cells acts locally in a paracrine manner.

#### 2. Physiological and Metabolic Actions
Somatotropin significantly affects the metabolism of proteins, carbohydrates, and fats across all stages of life.

| Metabolism Type | Direct / Indirect Effects of Somatotropin |
| :--- | :--- |
| **Protein Metabolism** | Promotes positive [[nitrogen balance]] by increasing the cellular uptake of [[amino acids]] and accelerating protein synthesis. It promotes retention of nitrogen, [[calcium]], and other tissue constituents. |
| **Carbohydrate Metabolism** | Exerts a diabetogenic effect. It reduces the uptake of [[glucose]] by muscles and enhances hepatic glucose output, causing [[Blood glucose homeostasis\|blood glucose levels]] to rise ([[Diabetes Mellitus\|hyperglycemia]]). |
| **Fat Metabolism** | Promotes the utilization of fat and spares carbohydrates. Stimulates [[lipolysis]], leading to increased circulating levels of free [[fatty acids]]. |
| **Bone and Organ Growth** | Induces hyperplasia, promoting proportionate growth of bones and all other organs (except the brain and eye, whose growth is independent of GH). |

#### 3. Therapeutic Indications
Somatotropin is administered parenterally, typically via daily subcutaneous injection. Its major clinical uses include:

*   **[[Pituitary dwarfism]]:** Drug of choice for the treatment of [[growth hormone deficiency]] in children to stimulate body growth and attain adult stature.
*   **Adult Growth Hormone Deficiency:** Used as replacement therapy in adults with confirmed GH deficiency to maintain metabolic balance and muscle mass.
*   **[[HIV  AIDS|HIV]]-associated Wasting:** Used to reduce abdominal fat and counteract lipodystrophy and cachexia in HIV patients.
*   **Diagnostic Use:** Used occasionally in diagnostic testing to evaluate pituitary function.

#### 4. Adverse Effects and Toxicity
The adverse effects of somatotropin therapy are largely extensions of its physiological actions, particularly its effects on carbohydrate metabolism and cellular proliferation.

**Mnemonic to remember Somatotropin side effects: CHILDREN**
*   **C** - [[Carpal tunnel syndrome]]
*   **H** - Hyperglycemia
*   **I** - Intracranial tension (ICT) is raised (benign intracranial hypertension)
*   **L** - [[Leukemia]] (increased risk of hematological malignancies)
*   **D** - [[Diabetes mellitus]] (due to its insulin-antagonistic effects)
*   **R** - Retinopathy (exacerbation of existing diabetic retinopathy)
*   **E/N** - Neoplasia (increased cellular proliferation and growth)

#### 5. Related Drugs: Growth Hormone Antagonists
In conditions of [[growth hormone excess]], such as [[Acromegaly]] or [[Gigantism]], pharmacological intervention is required to block GH hypersecretion or its effects at the receptor level.

*   **Pegvisomant:** A highly selective growth hormone receptor antagonist. It is a mutant GH analogue that binds to the growth hormone receptor but cannot trigger the conformational change needed to stimulate JAK-STAT signaling or IGF-1 secretion. It is used specifically for drug-resistant acromegaly.
*   **Somatostatin analogs (Octreotide, Lanreotide, Pasireotide):** These agents inhibit the release of GH from the anterior pituitary gland.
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
