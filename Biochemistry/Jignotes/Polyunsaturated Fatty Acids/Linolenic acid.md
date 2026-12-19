---
status: pending
tags: []
subject: Biochemistry
topic: Polyunsaturated Fatty Acids
up: 442
---

# Linolenic acid

### Alpha-linolenic acid (ALA)

Alpha-linolenic acid is a major biologically important polyunsaturated fatty acid (PUFA) and an [[Essential Fatty Acids\|essential fatty acid]] for humans. It belongs to the [[Omega-3 Fatty Acid|Omega-3 fatty acids]] family.

#### Chemistry and Nomenclature
*   **Chain Length and Unsaturation:** It is an 18-carbon fatty acid containing 3 double bonds. 
*   **Systematic Name:** All cis-9,12,15-Octadecatrienoic acid.
*   **Shorthand Representation:** 18:3 (9, 12, 15) or 18:3 $\omega$-3.
*   **Omega Classification:** The first double bond is situated at the third carbon atom from the methyl ($\omega$) end, classifying it strictly as an $\omega$-3 fatty acid.

| Property | Description |
| :--- | :--- |
| **Carbon Atoms** | 18 |
| **Double Bonds** | 3 (all in *cis* configuration) |
| **Positions of Double Bonds** | $\Delta$ 9, 12, 15 |
| **Omega Class** | $\omega$-3 |

> [!warning] Diagram Alert
> chemical structure of alpha-linolenic acid depicting the eighteen carbon chain with cis double bonds at positions 9 12 and 15

#### Biochemical Basis of Essentiality
*   Humans and other mammals completely lack the specific desaturase enzymes capable of introducing double bonds beyond carbon 9 (between C-10 and the methyl/omega end) of the fatty acid chain.
*   Since the body cannot synthesize Alpha-linolenic acid *de novo* from precursor molecules like oleic acid, it is an absolute nutritional requirement and must be supplied through the diet.

#### Dietary Sources
*   **Plant-based Oils:** Highly abundant in flaxseed oil (richest source), linseed oil, canola oil, soybean oil, and rapeseed oil.
*   **Nuts and Seeds:** Present in high amounts in walnuts.

*Mnemonic:* 
To remember the difference between the two 18-carbon essential fatty acids:
**Linolenic** has 3 "n"s $\rightarrow$ **3** double bonds ($\omega$-3).
**Linoleic** has 2 "n"s $\rightarrow$ **2** double bonds ($\omega$-6).

#### Metabolism and Biological Functions
Alpha-linolenic acid is the foundational precursor for longer, highly unsaturated $\omega$-3 fatty acids in the human body. 

*   **Synthesis of Very Long Chain PUFAs (VLCFAs):** Through successive elongation and desaturation reactions in the [[endoplasmic reticulum]], Alpha-linolenic acid is converted into:
    1.  **Eicosapentaenoic acid (EPA; 20:5 $\omega$-3)**
    2.  **[[Docosahexaenoic acid]] (DHA; 22:6 $\omega$-3)** 
*   **Cell Membrane Fluidity:** Incorporation of these polyunsaturated chains into membrane [[phospholipids]] lowers the melting point of the lipids, thereby significantly enhancing cell membrane fluidity.
*   **Synthesis of Eicosanoids:** It acts as a precursor for the $\omega$-3 series of [[eicosanoids]] (e.g., Series-3 [[prostaglandins]] and Series-5 [[leukotrienes]]), which are significantly less inflammatory than their $\omega$-6 counterparts. 

> [!warning] Diagram Alert
> flowchart showing the desaturation and elongation pathway from alpha-linolenic acid to eicosapentaenoic acid and docosahexaenoic acid in the liver

#### Clinical and Therapeutic Significance
*   **Cardioprotection:** High dietary intake of $\omega$-3 fatty acids decreases the risk of [[Cardiovascular Diseases|cardiovascular disease]] and coronary heart disease. They suppress [[cardiac arrhythmias]], reduce blood [[triglycerides]], and lower [[blood pressure]].
*   **Anti-thrombotic Effect:** They decrease [[Platelets|platelet aggregation]] and reduce the tendency for [[thrombosis]] by shifting the balance of [[thromboxanes]] towards less pro-aggregating forms.
*   **Anti-inflammatory Action:** Because they competitively displace $\omega$-6 fatty acids (like [[arachidonic acid]]) from cell membranes, they reduce the production of potent inflammatory mediators, showing benefits in conditions like [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] and [[asthma]].
*   **Neurodevelopment:** Its derivative, Docosahexaenoic acid (DHA), accumulates in the cerebral cortex and [[retina]]. It is absolutely critical for fetal brain development and optimal visual acuity.

#### Deficiency Manifestations
A nutritional deficit of [[essential fatty acids]], including Alpha-linolenic acid, leads to distinct clinical presentations:
*   **Phrynoderma (Toad Skin):** Characterized by scaly [[Atopic Dermatitis|dermatitis]] and follicular hyperkeratosis typically on the posterior and lateral parts of the limbs and buttocks.
*   **Hepatic Complications:** Development of [[fatty liver]] due to impaired export of [[lipoproteins]].
*   **Visual & Neurological Deficits:** Decreased visual acuity (linked to low retina DHA) and conditions resembling [[Retinitis Pigmentosa and Night Blindness|retinitis pigmentosa]].
*   **Systemic Effects:** Poor growth in infants, poor wound healing, and impaired efficiency of [[Oxidative Phosphorylation|oxidative phosphorylation]] due to mitochondrial membrane damage.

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
