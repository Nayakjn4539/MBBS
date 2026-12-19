---
status: pending
tags: []
subject: Biochemistry
topic: Polyunsaturated Fatty Acids
up: 443
---

# Omega-3 Fatty Acid

### Definition and Nomenclature

[[Omega-3 Fatty Acid|Omega-3 fatty acids]] ($\omega$-3 or n-3 PUFAs) are a crucial class of polyunsaturated fatty acids (PUFAs). The term "omega-3" refers to the presence of the first double bond located between the third and fourth carbon atoms, counting from the terminal methyl group (omega carbon) of the hydrocarbon chain. 

### Major Types and Dietary Sources

Humans cannot synthesize double bonds beyond the 9th carbon from the carboxyl end, making certain omega-3 PUFAs nutritionally essential. The body can synthesize other omega-3 variants if the parent essential fatty acid is provided in the diet.

| Common Name | Synonym | Chemical Designation | Number of Double Bonds | Primary Dietary Sources |
| :--- | :--- | :--- | :--- | :--- |
| **Alpha-linolenic acid (ALA)** | - | 18:3 ($\omega$-3) | 3 | Plant seed oils (flaxseed, canola), walnuts, hazelnuts, green leafy vegetables |
| **Eicosapentaenoic acid (EPA)** | Timnodonic acid | 20:5 ($\omega$-3) | 5 | Cold-water fish (salmon, tuna, herring), fish oils |
| **[[Docosahexaenoic acid]] (DHA)** | Cervonic acid | 22:6 ($\omega$-3) | 6 | Fish oils, algal oils, human [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]] |

*Mnemonic to remember the 3 major Omega-3 fatty acids: **A**lways **E**at **D**eep-sea-fish (**A**LA, **E**PA, **D**HA).*

> [!warning] Diagram Alert
> flow chart showing the conversion of dietary alpha-linolenic acid into eicosapentaenoic acid and subsequently into docosahexaenoic acid via elongation and desaturation enzymes in the endoplasmic reticulum

### Metabolism and Biochemical Functions

1. **Endogenous Synthesis Limitations:** The body converts ingested Alpha-linolenic acid into EPA and subsequently into DHA. However, this endogenous conversion pathway has limited capacity and varies significantly between individuals, making direct dietary intake of EPA and DHA highly beneficial.
2. **Cell Membrane Integrity:** Omega-3 fatty acids are incorporated into [[Cell Membrane|cell membranes]] across all tissues. Due to their multiple *cis*-double bonds, they cannot be closely packed, which significantly increases membrane fluidity and supports proper function of membrane receptors and transport proteins. 
3. **Eicosanoid Precursors:** Omega-3 fatty acids compete with $\omega$-6 PUFAs (like [[arachidonic acid]]) for insertion into membrane [[phospholipids]] and for the active sites of cyclooxygenase and lipoxygenase enzymes.
    *   Instead of highly inflammatory Series 2 [[prostaglandins]] and Series 4 [[leukotrienes]] (derived from $\omega$-6), EPA and DHA are converted into Series 3 prostaglandins (e.g., Prostaglandin I3) and Series 5 leukotrienes.
    *   This shifts the physiological balance toward an anti-inflammatory and anti-aggregatory state.

### Clinical Significance and Health Benefits

#### Cardiovascular System
*   **Triglyceride Reduction:** Omega-3 PUFAs significantly lower serum triglycerides (VLDL levels) with modest effects on total serum cholesterol.
*   **Anti-Thrombotic Effect:** They displace arachidonic acid, leading to the generation of Thromboxane A3 (which is weakly pro-aggregating) and Prostaglandin I3 (which is strongly anti-aggregating). This combination significantly decreases [[Platelets|platelet aggregation]] and reduces the risk of [[Myocardial Infarction)|myocardial infarction]].
*   **Cardioprotection:** Diets rich in EPA and DHA reduce [[cardiac arrhythmias]], lower [[blood pressure]], promote endothelial relaxation, and slow the buildup of atherosclerotic plaques.

#### Neurological and Ophthalmic Functions
*   **Infant Development:** DHA is heavily accumulated in the fetal brain and [[retina]] during the last trimester and the first 12 weeks of life. It is supplied transplacentally and via breast milk. It is critical for the lateral and rotational movements of [[Photopigments and Rhodopsin|rhodopsin]] within photoreceptor membranes.
*   **Disease Prevention:** Low blood levels of DHA are associated with [[Retinitis Pigmentosa and Night Blindness\|retinitis pigmentosa]]. Omega-3 intake also exhibits protective roles against various mental illnesses, including depression, attention-deficit hyperactivity disorder (ADHD), [[Vascular Dementia|dementia]], and [[Alzheimer's Disease|Alzheimer disease]].

#### Anti-Inflammatory and Immunological Effects
*   Through the generation of less potent inflammatory mediators and the displacement of $\omega$-6 fatty acids, omega-3 PUFAs diminish the capacity of leukocytes to synthesize inflammatory signals. 
*   This provides therapeutic benefits in chronic inflammatory conditions like [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] and [[asthma]].

### Dietary Omega-6 to Omega-3 Ratio
*   The optimal ratio of $\omega$-6 to $\omega$-3 PUFAs in the human diet is heavily debated but is generally recommended to be around **4:1** or lower. 
*   Modern and standard regional diets (e.g., typical Western or Indian diets) often possess severely skewed ratios (e.g., 30:1 up to 160:1) due to heavy reliance on vegetable oils rich in $\omega$-6 (e.g., sunflower oil). This imbalance promotes systemic inflammation and necessitates the conscious inclusion of $\omega$-3 rich foods.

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
