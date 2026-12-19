---
status: pending
tags: []
subject: Biochemistry
topic: Polyunsaturated Fatty Acids
up: 445
---

# Docosahexaenoic acid

### Biochemistry and Classification

Docosahexaenoic acid (DHA) is a biologically crucial polyunsaturated fatty acid (PUFA) belonging to the [[omega-3 fatty acid]] (ω-3 or n-3) family. Because of its long carbon chain, it is specifically categorized under [[very long chain fatty acids]] (VLCFA).

| Feature | Description |
| :--- | :--- |
| **Systematic Name** | All-cis-4,7,10,13,16,19-docosahexaenoic acid, |
| **Numerical Representation** | 22:6 (ω-3) or 22:6 (n-3), |
| **Carbon Atoms** | 22, |
| **Double Bonds** | 6 (all in the *cis* configuration), |
| **First Double Bond** | Located at the third carbon from the methyl (omega) end, |
| **Precursor** | Alpha-linolenic acid (ALA), |

### Synthesis and Dietary Sources

The human body can synthesize Docosahexaenoic acid from its dietary precursor, alpha-linolenic acid (ALA), an [[Essential Fatty Acids|essential fatty acid]]. The conversion process involves a series of elongation and desaturation steps in the liver. However, this endogenous pathway is highly limited in its capacity and varies significantly among individuals. Therefore, direct dietary intake of preformed DHA is highly beneficial and often necessary.

**Key Dietary Sources:**
*   **Fish oils**: Extremely rich in cold-water fatty fish such as salmon, tuna, herring, and mackerel.
*   **Algal oils**: A primary marine plant source.
*   **Human milk**: Naturally present in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]], providing essential nutrients for the neonate.

> [!warning] Diagram Alert
> biochemical conversion of alpha-linolenic acid to docosahexaenoic acid and its anti-inflammatory lipid derivatives

### Tissue Distribution

While distributed in [[Cell Membrane|cell membranes]] throughout the body, DHA accumulates in extremely high concentrations in specific highly active tissues,:
1.  **Cerebral cortex** (Brain),
2.  **[[Retina]]** (specifically the outer segments of retinal rods),
3.  **Testes** and **Sperm**,

### Physiological Functions

#### 1. Neurodevelopment and Vision
Docosahexaenoic acid is imperative for the development of the fetal brain and retina. It accumulates in the human brain prior to birth and continues to accumulate rapidly for up to 12 weeks postpartum. Because of its critical role in visual and cognitive development, it is actively transported via the placenta and supplied in breast milk, and it is routinely added to infant formulas. 

#### 2. Membrane Fluidity and Phototransduction
Incorporation of DHA into membrane [[phospholipids]] dramatically increases membrane fluidity. In the eye, the extremely high concentration of DHA in the outer segments of retinal rods provides the requisite fluidity for the rapid lateral and rotational movement of [[Photopigments and Rhodopsin|rhodopsin]] during photo-activation (the visual cycle).

#### 3. Anti-Inflammatory Signaling
DHA serves as a vital precursor for highly potent lipid mediators that exert profound anti-inflammatory actions. 
*   **Resolvins (D series):** DHA is converted into D-series resolvins, which actively promote the resolution of the inflammatory cycle by decreasing neutrophil infiltration and diminishing T cell-mediated inflammatory responses.
*   **Protectin D1 (PD1):** Another potent anti-inflammatory lipid derived directly from DHA.

#### 4. Cardiovascular Protection
Consumption of ω-3 PUFAs, specifically DHA and eicosapentaenoic acid (EPA), provides significant cardioprotective effects:
*   Suppresses [[cardiac arrhythmias]].
*   Significantly lowers serum triglycerides.
*   Decreases [[Platelets|platelet aggregation]] and the tendency for [[thrombosis]] (shifting the balance away from pro-aggregating thromboxanes).
*   Slows the buildup of atherosclerotic plaques and promotes plaque stabilization.
*   Reduces [[blood pressure]] and improves endothelial relaxation.

### Clinical Significance and Pathology

*   **[[Retinitis Pigmentosa and Night Blindness|Retinitis Pigmentosa]]:** Patients suffering from this degenerative eye disease frequently present with abnormally low blood levels of DHA.
*   **[[Atherosclerosis|Cardiovascular Disease]]:** Clinical guidelines (such as those from the American Heart Association) strongly recommend dietary or supplemental intake of DHA and EPA to decrease the risk of [[Myocardial Infarction)\|myocardial infarction]] and [[sudden cardiac death]]. 
*   **Neuropsychiatric Disorders:** Diets deficient in DHA and other ω-3 fatty acids are associated with a higher risk of mental illness, including depression, attention-deficit hyperactivity disorder (ADHD), [[Vascular Dementia|dementia]], and [[Alzheimer's Disease|Alzheimer disease]].
*   **[[Non-alcoholic fatty liver disease]] (NAFLD):** DHA intake has demonstrated benefits in managing NAFLD by modulating hepatic lipid metabolism.

> **Mnemonic for DHA Tissue Distribution:**
> Think **"CBS"** to remember where DHA is most concentrated:
> *   **C**erebral Cortex (for thinking)
> *   **B**right Retina (for seeing)
> *   **S**perm (for reproducing)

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
