---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 489
---
# Beta Alanine

### Chemistry and Sources of Beta-Alanine

Beta-alanine is a naturally occurring non-alpha amino acid characterized by its amino group being attached to the β-carbon rather than the α-carbon. It is not used in the biosynthesis of major human proteins and lacks a standard [[genetic code]].

**Sources of Beta-Alanine in the body:**
*   **Pyrimidine Catabolism:** Formed as a major end product during the degradation of the pyrimidine bases (cytosine and uracil).
*   **Decarboxylation:** Formed by the decarboxylation of [[aspartic acid]].
*   **Dietary Hydrolysis:** Generated through the hydrolysis of beta-alanyl dipeptides ingested in the diet (such as carnosine and anserine).

---

### Compounds Containing Beta-Alanine 
Beta-alanine is an essential component of several biologically critical molecules. 

| Compound | Biological Significance |
| :--- | :--- |
| **[[Pantothenic Acid]]** | Constituent of Vitamin B5. |
| **Coenzyme A (CoA)** | Essential for fatty acid synthesis, oxidation, and the tricarboxylic acid cycle (TCA cycle). |
| **Acyl Carrier Protein (ACP)** | Required for the activity of the [[fatty acid synthase complex]]. |
| **Carnosine** | A dipeptide (beta-alanyl histidine) found abundantly in skeletal muscle. |
| **Anserine** | A methylated derivative of carnosine (1-methyl carnosine) also found in skeletal muscle. |

> **High-Yield Exam Point:** Unlike carnosine and anserine, **homocarnosine** is composed of [[gamma-aminobutyric acid]] (GABA) and [[histidine]]. It does *not* contain beta-alanine.

**Mnemonic to remember Beta-Alanine components:** 
**"B-PACA"**
**B**eta-Alanine is found in:
**P**antothenic acid
**A**nserine
**C**arnosine / **C**oenzyme A
**A**cyl Carrier Protein

---

### Biological Roles of Beta-Alanyl Dipeptides (Carnosine & Anserine)
Located primarily in skeletal muscle, these dipeptides perform several vital functions during intense muscular activity:
*   **Muscle Buffer:** Acts as a highly effective buffer to maintain pH during anaerobic muscle contraction (lactic acid build-up).
*   **Enzyme Activation:** Activates Myosin ATPase to facilitate muscle contraction.
*   **Metal Ion Chelation:** Chelates [[copper]] and enhances its cellular uptake. 

---

### Catabolism of Beta-Alanine

> [!warning] Diagram Alert
> Flowchart detailing the stepwise catabolic degradation of beta-alanine into acetyl-CoA via malonate semialdehyde

The degradation of beta-alanine mainly occurs in mammalian tissues and leads to the production of an amphibolic intermediate.
1.  **Transamination:** Beta-alanine undergoes transamination to form malonate semialdehyde. 
2.  **Acylation:** Coenzyme A is transferred from succinyl-CoA to form malonyl-CoA semialdehyde.
3.  **Oxidation & Decarboxylation:** Malonyl-CoA semialdehyde is oxidized to malonyl-CoA, which is subsequently decarboxylated to form [[Acetyl-CoA carboxylase|acetyl-CoA]]. 
    *   *Note:* The ultimate fate of the carbon skeleton is complete oxidation to carbon dioxide (CO2) and acetate/water through the [[Citric Acid Cycle|TCA cycle]].

---

### Associated Metabolic Disorders

#### 1. Hyper-beta-alaninemia
A rare metabolic disorder linked to abnormal beta-alanine metabolism.
*   **Biochemical Defect:** Often associated with defects in the pyrimidine catabolic pathway (such as a deficiency of dihydropyrimidine dehydrogenase).
*   **Laboratory Findings:** 
    *   Elevated free beta-alanine levels in [[Blood|blood plasma]], [[cerebrospinal fluid]] (CSF), and urine.
    *   Increased accumulation of beta-alanine in tissues like the liver, [[kidney]], brain, and skeletal muscle.
    *   Secondary elevation and excretion of taurine and beta-aminoisobutyric acid.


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
