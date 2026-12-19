---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 804
---

# Steroid Hormones

### Overview of Steroid Hormones

Steroid hormones are a specialized class of lipophilic hormones synthesized from [[cholesterol]]. Because of their hydrophobic nature, they are distinct from peptide and amine hormones in their synthesis, storage, transport, and mechanisms of action. They play essential roles in regulating metabolism, fluid and electrolyte balance, reproductive functions, and the body's response to stress.

**Mnemonic for Steroid-Producing Organs:**
Remember **A POT** to recall where steroid hormones are synthesized:
*   **A**drenal cortex
*   **P**lacenta
*   **O**varies
*   **T**estes

*(Note: The kidneys also synthesize the steroid-derived active form of [[Vitamin D]]).*

### Major Classes of Steroid Hormones

| Hormone Category | Major Examples | Primary Physiologic Role |
| :--- | :--- | :--- |
| **Glucocorticoids** | [[Cortisol]], Corticosterone | Regulate glucose metabolism, mediate stress response, exert anti-inflammatory and immunosuppressive effects. |
| **Mineralocorticoids** | [[Aldosterone]], Deoxycorticosterone | Regulate sodium reabsorption and potassium excretion to maintain fluid volume and blood pressure. |
| **Androgens** | [[Testosterone]], [[Dehydroepiandrosterone]] (DHEA) | Promote male sexual differentiation, spermatogenesis, and secondary sexual characteristics; promote anabolism. |
| **Estrogens** | Estradiol, Estrone | Promote female sexual development, regulate the menstrual cycle, and maintain bone density. |
| **Progestins** | [[Progesterone]] | Prepare and maintain the uterine endometrium for implantation and pregnancy. |

### Biosynthesis of Steroid Hormones

Steroid-secreting cells possess extensive amounts of [[Cytoplasm and its organelles|smooth endoplasmic reticulum]] and numerous [[mitochondria]] with tubular cristae, which house the enzymes required for steroidogenesis.

1.  **Precursor Source:** All steroid hormones share a common cyclopentanoperhydrophenanthrene ring core. The principal precursor is cholesterol, which is primarily obtained from circulating [[low-density lipoproteins]] (LDL) or synthesized *de novo* from acetate. 
2.  **Cellular Storage:** Unlike peptide hormones, mature steroid hormones are *not* stored in secretory vesicles. Instead, the precursor is stored as cholesterol esters within cytoplasmic lipid droplets.
3.  **Rate-Limiting Step:** The critical, rate-limiting step of steroidogenesis is the transport of free cholesterol from the cytoplasm into the inner mitochondrial membrane. This transfer is mediated by the steroidogenic acute regulatory protein ([[StAR protein]]).
4.  **Enzymatic Conversion:** Once inside the mitochondria, cholesterol is converted to pregnenolone by the enzyme [[cholesterol desmolase]] (CYP11A1).
5.  **Further Modifications:** Pregnenolone shuttles between the mitochondria and the smooth endoplasmic reticulum. It undergoes serial modifications (hydroxylation, dehydrogenation, and lyase reactions) catalyzed mainly by the cytochrome P-450 monooxidase (CYP) family of enzymes and hydroxysteroid dehydrogenases to form specific steroid end-products.

> [!warning] Diagram Alert
> structural conversion of cholesterol into major steroid hormones showing enzymatic steps and cellular compartments

### Secretion and Blood Transport

Because of their highly lipophilic nature, steroid hormones cannot be confined within lipid-bilayer vesicles. 

*   **Secretion:** Once synthesized, they freely diffuse down their concentration gradient across the plasma membrane into the interstitial fluid and bloodstream. The rate of secretion is directly proportional to the rate of synthesis.
*   **Transport Proteins:** In the aqueous environment of the blood, steroid hormones are sparingly soluble. Over 90% of circulating steroid hormones must be transported bound to specific [[plasma proteins]].
    *   *Specific Globulins:* Corticosteroid-binding globulin (CBG or transcortin) for cortisol; Sex hormone-binding globulin (SHBG) for testosterone and estradiol.
    *   *Non-specific binding:* [[Albumin]] provides a low-affinity, high-capacity transport reservoir.
*   **Physiological Significance of Binding:** Only the **free (unbound) fraction** of the hormone is biologically active and capable of diffusing into target cells. The protein-bound fraction acts as a circulating reservoir, buffering acute changes in hormone secretion and protecting the hormone from rapid hepatic clearance and renal excretion.

### Mechanism of Action

Steroid hormones exert their effects on target cells through two distinct pathways:

#### 1. Genomic Actions (Classic Pathway)
*   **Diffusion & Binding:** The free hormone diffuses across the target cell membrane and binds to specific intracellular nuclear receptors (which may initially reside in the cytoplasm or the nucleus).
*   **Receptor Activation:** Ligand binding induces a conformational change, causing the receptors to dissociate from heat shock proteins and form homodimers or heterodimers.
*   **Transcription Regulation:** The hormone-receptor complex translocates to the nucleus and acts as a transcription factor. It binds to specific DNA sequences known as hormone response elements (HREs) located in the promoter regions of target genes.
*   **Protein Synthesis:** This binding recruits coactivators or corepressors, ultimately increasing or decreasing the transcription of messenger RNA (mRNA). The mRNA is translated into new proteins that mediate the cellular response.
*   *Time course:* This process is slow, taking hours to days to manifest fully.

#### 2. Non-Genomic Actions (Rapid Pathway)
*   Steroid hormones can also bind to plasma membrane receptors or juxtamembrane receptors.
*   This interaction rapidly activates intracellular second messenger cascades (e.g., phospholipase C, protein kinase C, intracellular calcium fluxes).
*   *Time course:* Elicits cellular responses within seconds to minutes, independent of gene transcription.

### Peripheral Conversion

Some steroid hormones are secreted as less active precursors (prohormones) and are transformed into highly active hormones within peripheral target tissues. This allows for localized tissue-specific regulation.
*   **Androgen Amplification:** Testosterone is converted into the much more potent [[dihydrotestosterone]] (DHT) by the enzyme 5Î±-reductase in target tissues like the prostate and skin.
*   **Aromatization:** Circulating androgens (like [[androstenedione]] and testosterone) are converted into [[estrogens]] (like estrone and estradiol) by the enzyme aromatase, particularly in adipose tissue and the liver.

### Metabolism and Excretion

The clearance of steroid hormones ensures that their biological signals are properly terminated.

*   **Hepatic Metabolism:** The liver is the primary site of steroid hormone degradation. 
*   **Inactivation:** The hormones undergo reduction of their double bonds and keto groups to form inactive metabolites.
*   **Conjugation:** The inactive metabolites are conjugated with [[glucuronic acid]] (glucuronidation) or sulfate groups (sulfation). 
*   **Excretion:** Conjugation renders the highly lipophilic steroid metabolites highly water-soluble. These conjugates are subsequently released into the blood and filtered by the kidneys for excretion in the urine, or secreted into the bile for excretion in feces.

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
