---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 808
---

# Hormone Secretion

Hormone secretion is the process by which specialized [[Blood|endocrine glands]] or tissues release [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]] into the [[extracellular fluid]] and systemic circulation to regulate distant target organs. The pattern and mechanism of secretion depend heavily on the chemical class of the hormone.

### Mechanisms of Secretion by Hormone Class

The mechanism of secretion is intrinsically linked to how a hormone is synthesized and stored. Hormones fall into three main categories: [[peptide hormones]], [[steroid hormones]], and [[amine hormones]].

#### 1. Peptide and Protein Hormones
These constitute the majority of hormones (e.g., [[insulin]], [[glucagon]], [[parathyroid hormone]], [[growth hormone]]).
*   **Synthesis & Packaging:** They are synthesized on the rough endoplasmic reticulum as large, inactive preprohormones. The signal peptide is cleaved to form [[prohormones]], which are transferred to the [[Golgi apparatus]].
*   **Storage:** They are packaged into secretory vesicles (or secretory granules) along with proteolytic enzymes that cleave the prohormone into the active Functional Organization Of The Human Body And Control Of Internal Environment and co-peptides. 
*   **Secretion:** They are stored in the cytoplasm until a specific stimulus (often an increase in intracellular [[calcium]] or [[Adenylyl Cyclase-cAMP System|cAMP]]) triggers [[exocytosis]].

> [!warning] Diagram Alert
> flowchart showing peptide hormone synthesis from dna transcription to translation on rough er, packaging in golgi, and calcium dependent exocytosis

#### 2. Steroid Hormones
These hormones are derived from [[cholesterol]] and are secreted by the [[adrenal cortex]] (e.g., [[cortisol]], [[aldosterone]]), [[ovaries]] ([[estrogen]], [[progesterone]]), testes ([[testosterone]]), and placenta.
*   **Synthesis:** Synthesized in the [[Cytoplasm and its organelles|smooth endoplasmic reticulum]] and [[mitochondria]] through a series of enzymatic modifications of cholesterol.
*   **Storage & Secretion:** Because they are highly lipid-soluble, they cannot be contained within lipid-bilayer vesicles. Therefore, they are **not stored** in significant quantities. Once synthesized, they immediately diffuse across the [[plasma membrane]] into the [[Chemical acid-base buffer systems|interstitial fluid]] and bloodstream.

#### 3. Amine Hormones
Derived from the amino acids [[tyrosine]] or [[tryptophan]] (e.g., [[catecholamines]] like [[epinephrine]] and [[norepinephrine]], and [[thyroid hormones]]).
*   **Catecholamines:** Synthesized in the cytoplasm and transported into secretory granules for storage. They are secreted via exocytosis in response to neural stimulation.
*   **Thyroid Hormones:** Synthesized extracellularly within the [[thyroid follicle]] attached to [[thyroglobulin]]. Upon stimulation by [[thyroid-stimulating hormone]] (TSH), the follicular cells endocytose the colloid, proteolytically cleave the [[thyroxine]] (T4) and [[triiodothyronine]] (T3), and release them into the blood.

| Feature | Peptide Hormones | Steroid Hormones | Catecholamines | Thyroid Hormones |
| :--- | :--- | :--- | :--- | :--- |
| **Origin** | Amino acid chains | Cholesterol | Tyrosine | Tyrosine + Iodine |
| **Storage** | Secretory vesicles | Not stored | Secretory granules | Colloid (extracellular) |
| **Secretion Method** | Exocytosis | Passive diffusion | Exocytosis | Cleavage & Diffusion |
| **Onset of Action** | Fast | Slow (synthesized on demand) | Fast | Slow |

> **Mnemonic for Peptide Hormone Processing:**
> **"P**lease **P**ack **P**eptides **E**fficiently"
> **P**reprohormone $\rightarrow$ **P**rohormone $\rightarrow$ **P**ackaged in Golgi $\rightarrow$ **E**xocytosis.

### Regulation of Hormone Secretion

The secretion of hormones is meticulously regulated to maintain physiological Functional Organization Of The Human Body And Control Of Internal Environment. 

#### 1. Feedback Control Mechanisms
*   **Negative Feedback (Most Common):** The biological effect of the hormone negates the original stimulus, thereby inhibiting further hormone secretion. 
    *   *Example:* The Hypothalamo-pituitary axis. Hypothalamic releasing hormones stimulate anterior pituitary tropic hormones, which stimulate a peripheral endocrine gland. The peripheral hormone then exerts negative feedback on both the Adrenal Gland and the anterior pituitary to halt further secretion.
*   **Positive Feedback (Rare):** The biological action of the hormone stimulates additional secretion. 
    *   *Example:* Oxytocin secretion during parturition or the [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] prior to [[ovulation]].

> [!warning] Diagram Alert
> generic negative feedback loop showing hypothalamus releasing hormone to anterior pituitary, tropic hormone to peripheral gland, and peripheral hormone inhibiting both hypothalamus and anterior pituitary

#### 2. Neural Control
Secretion from certain glands is directly controlled by the [[autonomic nervous system]].
*   *Example:* The sympathetic nervous system directly innervates the [[adrenal medulla]] via preganglionic neurons. [[Acetylcholine]] release triggers the adrenal chromaffin cells to secrete epinephrine and norepinephrine.

#### 3. Chronotropic Control (Biological Rhythms)
Many hormones exhibit cyclic variations in secretion that are independent of acute feedback, heavily influenced by the [[suprachiasmatic nucleus]].
*   **Pulsatile Secretion:** Hormones like [[Gonadotropin-Releasing Hormone|GnRH]] and growth hormone are released in rhythmic bursts to prevent receptor downregulation.
*   **[[Circadian Rhythm]]:** Secretion fluctuates over a 24-hour period. For instance, [[Adrenocorticotropic Hormone|ACTH]] and cortisol secretion peaks in the early morning and drops late at night.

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
