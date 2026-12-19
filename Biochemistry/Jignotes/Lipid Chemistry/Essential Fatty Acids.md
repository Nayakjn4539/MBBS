---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 202
---

# Essential Fatty Acids

### Essential Fatty Acids (EFAs)

**Essential fatty acids** are [[Lipid Chemistry|polyunsaturated fatty acids]] (PUFAs) that cannot be synthesized by the human body and must be exclusively supplied through the human diet to maintain optimal health, growth, and cellular functions.

#### Biochemical Basis of Essentiality
*   Humans possess **desaturase enzymes** (specifically $\Delta 4$, $\Delta 5$, $\Delta 6$, and $\Delta 9$ desaturases) capable of adding double bonds only up to the 9th carbon atom from the carboxyl end of a fatty acid.
*   The human body completely lacks the enzymes ($\Delta 12$ and $\Delta 15$ desaturases) required to introduce double bonds beyond carbon 9 (i.e., between carbon 10 and the terminal methyl group/omega end).
*   Consequently, humans cannot synthesize fatty acids belonging to the **$\omega$-3** and **$\omega$-6** families *de novo*.

### Classification of Essential Fatty Acids

1.  **Linoleic acid (18:2; $\Delta$9,12; $\omega$-6):** The most absolute essential fatty acid.
2.  **$\alpha$-Linolenic acid (18:3; $\Delta$9,12,15; $\omega$-3):** Crucial for the synthesis of complex $\omega$-3 tissue lipids.
3.  **[[Arachidonic acid]] (20:4; $\Delta$5,8,11,14; $\omega$-6):** Considered a **semi-essential fatty acid**. It can be synthesized endogenously from Linoleic acid via a three-stage reaction involving chain elongation and desaturation (a process requiring Pyridoxal phosphate). If dietary Linoleic acid is deficient, Arachidonic acid becomes strictly essential.

> **Mnemonic:** To remember the three essential fatty acids, remember that we need **ALL** of them in our diet:
> *   **A** – **Arachidonic acid**
> *   **L** – **Linoleic acid**
> *   **L** – **[[Linolenic acid]]**

> [!warning] Diagram Alert
> Metabolic pathway showing the conversion of Linoleic acid to Arachidonic acid via elongation and desaturation steps, and subsequent conversion to eicosanoids

### Dietary Intake of EFAs

| Essential Fatty Acid | Omega Family | Chain Length & Double Bonds | Rich Dietary Intake |
| :--- | :--- | :--- | :--- |
| **Linoleic acid** | $\omega$-6 | 18:2 | Safflower oil (highest), sunflower oil, corn oil, soybean oil, peanut oil |
| **$\alpha$-Linolenic acid** | $\omega$-3 | 18:3 | Flax-seed oil (highest), linseed oil, canola oil, walnuts |
| **Arachidonic acid** | $\omega$-6 | 20:4 | Animal fats, meat, eggs, minor component in peanut oil |

### Biomedical Importance and Functions

*   **Structural Integrity of Membranes:** EFAs are integral components of the [[cell membrane]] (often esterified at the carbon-2 position of [[phospholipids]]). They maintain membrane fluidity and are specifically concerned with the structural integrity of the mitochondrial membrane.
*   **Precursors for [[Eicosanoids]]:** Arachidonic acid is the direct precursor for the synthesis of biologically potent eicosanoids via the [[cyclooxygenase pathway]] and [[lipoxygenase pathway]]. These include [[prostaglandins]], [[thromboxanes]], [[leukotrienes]], and [[lipoxins]] which mediate inflammatory responses, vasodilation, and [[Platelets|platelet aggregation]].
*   **Prevention of [[Fatty Liver]]:** EFAs exhibit a lipotropic effect. They are required for the formation of phospholipids and [[lipoproteins]] (especially VLDL), which transport lipids out of the liver, preventing hepatic fat accumulation.
*   **Cardiovascular Health:** Diets high in EFAs (high Polyunsaturated:Saturated fatty acid ratio) lower serum [[cholesterol]] and triacylglycerol levels, reducing the risk of [[atherosclerosis]] and coronary heart disease.
*   **Vision and Brain Development:** $\alpha$-Linolenic acid is the precursor for **[[Docosahexaenoic acid]] (DHA)**. DHA is heavily concentrated in the retinal photoreceptor membranes, cerebral cortex, and spermatozoa. It is critical for neonatal brain development and optimal vision.

### Manifestations of EFA Deficiency

True dietary deficiency is rare in adults but can occur in infants on fat-free formulas or patients on prolonged total parenteral nutrition (TPN) lacking lipid emulsions. 

*   **Phrynoderma (Toad Skin):** A characteristic scaly dermatitis presenting with horny eruptions (follicular hyperkeratosis) on the posterior and lateral aspects of the limbs and buttocks. 
*   **Hepatic and Renal Effects:** Impaired lipid transport leads to fatty liver and subsequent kidney damage.
*   **Mitochondrial Dysfunction:** Swelling of the mitochondrial membrane resulting in the uncoupling of oxidation and a reduction in the efficiency of [[Oxidative Phosphorylation|oxidative phosphorylation]] (increasing the [[basal metabolic rate]] and heat production).
*   **Reproductive and Growth Failures:** Cessation of growth in infants, and abnormalities in pregnancy and lactation.
*   **Visual Impairment:** Low blood levels of DHA due to $\omega$-3 deficiency are associated with [[Retinitis Pigmentosa and Night Blindness|retinitis pigmentosa]] and poor visual acuity.

#### Diagnostic Evaluation
*   **Triene:tetraene ratio:** In EFA deficiency, the body attempts to compensate by synthesizing non-essential polyenoic acids (like Mead acid, a $\Delta$5,8,11-eicosatrienoic acid) from oleic acid (an $\omega$-9 fatty acid). An elevated triene:tetraene ratio in plasma lipids is the biochemical hallmark used to diagnose the extent of [[Poly Unsaturated Fatty Acids#Essential Fatty Acid Deficiency|essential fatty acid deficiency]].

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
