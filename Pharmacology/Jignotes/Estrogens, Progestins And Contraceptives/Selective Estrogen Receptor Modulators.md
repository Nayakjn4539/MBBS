---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 301
---

# Selective Estrogen Receptor Modulators

### Selective Estrogen Receptor Modulators (SERMs)

Selective Estrogen Receptor Modulators (SERMs) are a unique class of pharmacological agents that exert both estrogenic (agonistic) and antiestrogenic (antagonistic) actions in a highly tissue-selective manner. 

#### Mechanism of Action
*   **Receptor Binding & Conformational Change:** SERMs bind to the estrogen receptor (ER), but they induce a distinct three-dimensional conformational change in the receptor that differs from the change induced by the natural ligand, [[Cholesterol to steroid hormones|estradiol]].
*   **Tissue-Specific Transcription:** The unique receptor conformation dictates the subsequent interaction with specific coactivators (which promote gene transcription) or corepressors (which suppress gene transcription) present in the target tissue.
*   **Result:** In tissues where the SERM-ER complex predominantly recruits corepressors, the drug acts as an estrogen antagonist (e.g., breast tissue). In tissues where it successfully recruits coactivators, it acts as a partial or full estrogen agonist (e.g., bone or uterus).

> [!warning] Diagram Alert
> Mechanism of action of SERMs showing tissue-specific agonist and antagonist effects via coactivator and corepressor recruitment at the estrogen receptor

#### Key SERM Agents

**1. Tamoxifen (Tamoxifen citrate)**
*   **Chemistry:** Chemically related to clomiphene.
*   **Antagonist Actions:** Acts as a potent estrogen antagonist in breast carcinoma cells, [[blood vessels]], and select peripheral sites. 
*   **Agonist Actions:** Functions as a partial estrogen agonist in the [[uterus]], bone, liver, and [[pituitary gland]].
*   **Therapeutic Uses:** Primarily used as adjuvant therapy in the treatment of ER-positive [[breast cancer]].
*   **Adverse Effects / Clinical Implications:** 
    *   The antiestrogenic effect causes hot flashes.
    *   The weak agonistic effect on the pituitary gland lowers gonadotropin and [[prolactin]] levels.
    *   The agonistic effect on bone improves bone density in postmenopausal women.
    *   *Crucial Risk:* The agonistic action on the uterus stimulates endometrial proliferation, leading to endometrial thickening and a risk of endometrial carcinoma with prolonged use.

> **Mnemonic for Tamoxifen Actions:**
> **"Tamoxifen goes to the PUB"**
> Acts as a partial agonist in the **P**ituitary, **U**terus, and **B**one. (It is an antagonist in the breast).

**2. Raloxifene**
*   **Antagonist Actions:** Acts as an estrogen antagonist on the breast and, importantly, the uterus. 
*   **Agonist Actions:** Exerts agonistic effects on bone (inhibiting [[bone resorption]]) and lipid metabolism.
*   **Therapeutic Uses:** Indicated for the prevention and treatment of postmenopausal osteoporosis. 
*   **Adverse Effects:** Associated with hot flashes and an increased risk of [[thrombosis]] / [[deep vein thrombosis]].

**3. Other Approved SERMs**
*   **Toremifene:** A derivative with a pharmacological profile similar to tamoxifen, used in specific clinical indications.
*   **Bazedoxifene:** Another SERM utilized in therapeutics.

#### Comparison of Major SERMs by Tissue Activity

| Tissue Target | Tamoxifen | Raloxifene |
| :--- | :--- | :--- |
| **Breast** | Antagonist | Antagonist |
| **Uterus** | Partial Agonist | Antagonist |
| **Bone** | Partial Agonist | Agonist |
| **Pituitary Gland**| Partial Agonist | *Variable/Neutral* |
| **Primary Clinical Use** | Breast cancer | Postmenopausal osteoporosis |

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
