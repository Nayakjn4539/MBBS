---
status: pending
tags: []
subject: Biochemistry
topic: Polyunsaturated Fatty Acids
up: 446
---

# Desaturase

### Desaturase Enzymes and Polyunsaturated Fatty Acids 

Desaturase enzymes are a critical class of oxidoreductase enzymes responsible for introducing double bonds into fatty acid chains, a process known as desaturation. This enzymatic action is fundamental to the endogenous synthesis and modification of polyunsaturated fatty acids (PUFAs), which are vital for maintaining membrane fluidity and serving as precursors for highly active signaling molecules.

#### Mechanism of Fatty Acid Desaturation
The formation of double bonds in a saturated fatty acid chain is not a simple dehydrogenation; it requires a specialized mixed-function oxidase system located in the [[endoplasmic reticulum]] (specifically, the smooth ER). 

The desaturation system requires three major components to function:
1. **Desaturase enzyme**: Introduces the double bond, typically in the *cis* configuration.
2. **Cytochrome b5**: An electron carrier protein.
3. **Cytochrome b5 reductase**: A flavoprotein that shuttles electrons.

**The overall reaction utilizes:**
*   **Substrate:** Fatty acyl-CoA (e.g., stearoyl-CoA)
*   **Electron Donor:** [[NADH]] (or NADPH)
*   **Oxygen:** Molecular $O_2$ is essential, acting as the final electron acceptor.

> [!warning] Diagram Alert
> flowchart showing the electron transfer from NADH to cytochrome b5 reductase, then to cytochrome b5, and finally to the desaturase enzyme acting on the fatty acyl-CoA alongside molecular oxygen

#### Human Limitations and [[Essential Fatty Acids]]
Mammalian tissues, including those in humans, possess specific desaturases but lack others, which dictates our dietary lipid requirements. 

*   **Available Human Desaturases:** Humans possess **$\Delta^9$, $\Delta^6$, $\Delta^5$, and $\Delta^4$ desaturases**. 
*   **The "Carbon 9 Limitation":** Human desaturase enzymes cannot introduce a double bond beyond the 9th carbon atom (counting from the carboxyl end). Furthermore, human desaturases generally require a pre-existing double bond at the $\Delta^9$ position to add further double bonds at the $\Delta^4$, $\Delta^5$, or $\Delta^6$ positions. 

Because of this physiological limitation, humans are entirely incapable of synthesizing certain polyunsaturated fatty acids from scratch. These must be obtained from the diet and are classified as **essential fatty acids**. 

| Essential Fatty Acid | Chemical Designation | Omega Series | Primary Dietary Sources |
| :--- | :--- | :--- | :--- |
| **Linoleic acid** | 18:2 ($\Delta^{9,12}$) | $\omega$-6 | Sunflower oil, Safflower oil, Corn oil |
| **Alpha-linolenic acid** | 18:3 ($\Delta^{9,12,15}$) | $\omega$-3 | Flaxseed oil, Walnuts, Canola oil |

> **Mnemonic to remember human desaturase limits:**
> **"Humans Draw the Line at Nine!"**
> Humans can only synthesize double bonds up to Carbon 9 ($\Delta^9$). Anything beyond 9 (like $\Delta^{12}$ and $\Delta^{15}$ in essential fatty acids) must come from the diet.

#### Endogenous Synthesis of Complex Polyunsaturated Fatty Acids
Although humans cannot create essential fatty acids, we use our available desaturases (along with elongase enzymes) to convert dietary linoleic acid and alpha-linolenic acid into longer, more highly unsaturated PUFAs.

**1. Synthesis of [[Arachidonic Acid]] ($\omega$-6 pathway)**
Arachidonic acid is a crucial 20-carbon PUFA containing 4 double bonds. It is considered *semi-essential* because it can be synthesized endogenously as long as adequate dietary linoleic acid is provided. 
*   **Step 1:** Linoleic acid (18:2) undergoes desaturation by **$\Delta^6$ desaturase** $\rightarrow$ Gamma-linolenic acid (18:3).
*   **Step 2:** Elongation by adding 2 carbons (via Malonyl-CoA) $\rightarrow$ Dihomo-gamma-linolenic acid (20:3).
*   **Step 3:** Desaturation by **$\Delta^5$ desaturase** $\rightarrow$ **Arachidonic acid** 20:4 ($\Delta^{5,8,11,14}$).

**2. Synthesis of [[Docosahexaenoic Acid]] (DHA) & Eicosapentaenoic Acid (EPA) ($\omega$-3 pathway)**
Dietary alpha-linolenic acid can be converted using the same $\Delta^6$ and $\Delta^5$ desaturases, along with $\Delta^4$ desaturases and elongases, into EPA (20:5) and DHA (22:6). However, this pathway has limited capacity in humans, often making direct dietary intake of fish oils highly beneficial.

> [!warning] Diagram Alert
> flowchart comparing the parallel elongation and desaturation enzymatic steps of the omega-3 and omega-6 pathways

#### Clinical and Physiological Significance of PUFAs

*   **Precursors to [[Eicosanoids]]:** 20-carbon PUFAs (primarily arachidonic acid) are cleaved from the phospholipid bilayer by the enzyme phospholipase A2. They are subsequently converted by cyclooxygenase and lipoxygenase enzymes into powerful local hormones called eicosanoids (including [[prostaglandins]], [[thromboxanes]], and [[leukotrienes]]).
*   **Cardiovascular Health:** Increasing the dietary ratio of $\omega$-3 PUFAs to $\omega$-6 PUFAs displaces arachidonic acid in cell membranes. This shifts the production profile away from inflammatory, clot-promoting mediators towards less inflammatory signaling molecules, providing a cardio-protective effect.
*   **Neurological Development:** Docosahexaenoic Acid (DHA) synthesized via desaturase enzymes is highly concentrated in the cerebral cortex and the [[retina]]. It is absolutely critical for fetal brain development and lateral mobility of [[Photopigments and Rhodopsin|rhodopsin]] for proper visual function. 
*   **Desaturase Regulation:** $\Delta^6$ desaturase activity is known to be relatively slow and can be further compromised by generalized nutritional deficiencies, aging, and inflammatory states.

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
