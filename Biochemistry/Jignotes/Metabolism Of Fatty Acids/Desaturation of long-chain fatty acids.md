---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 368
---

### Desaturation of Long-Chain Fatty Acids

The desaturation of [[fatty acids]] is the biochemical process of introducing double bonds (usually in the *cis* configuration) into the hydrocarbon chain of a saturated fatty acid to form a monounsaturated fatty acid or a polyunsaturated fatty acid. 

#### Site and Subcellular Location
*   **Organ:** Chiefly occurs in the liver.
*   **Subcellular location:** Exclusively within the smooth [[endoplasmic reticulum]] (microsomes). 

#### The Desaturase Enzyme Complex
The introduction of a [[Lipid Chemistry|double bond]] is catalyzed by a multi-component enzyme system known as the fatty acyl-CoA desaturase system, which acts as a mixed-function oxidase. 

This system requires several mandatory components to function:
1.  **molecular oxygen ($O_2$):** Acts as the final electron acceptor.
2.  **[[NADPH]] or [[NADH]]:** Serves as the initial electron donor.
3.  **cytochrome b5 reductase:** A flavoprotein containing FAD that transfers electrons from NADPH/NADH.
4.  **cytochrome b5:** An electron carrier that passes electrons to the main desaturase enzyme.
5.  **[[desaturase]]:** The active enzyme where the fatty acyl-CoA and $O_2$ bind.

> [!warning] Diagram Alert
> electron flow pathway in the desaturation of fatty acids showing NADH, cytochrome b5 reductase, cytochrome b5, and the desaturase enzyme

#### Mechanism of Action
*   The reaction is an oxidative process where both the fatty acid substrate and NADPH simultaneously undergo two-electron oxidations. 
*   Two electrons are removed from the saturated fatty acyl-CoA (creating the double bond), and two electrons are removed from NADPH.
*   These four electrons are transferred sequentially through the cytochrome b5 system to reduce molecular oxygen into two molecules of water ($H_2O$).

#### Major Desaturation Reactions in Humans
The most common and active desaturase in mammalian tissue is the **$\Delta^9$ desaturase**, which introduces a double bond between Carbon-9 and Carbon-10. 

| Saturated Precursor | Number of Carbons | Desaturase Enzyme | Monounsaturated Product |
| :--- | :--- | :--- | :--- |
| Palmitic acid (16:0) | 16 | $\Delta^9$ desaturase | Palmitoleic acid (16:1, $\Delta^9$) |
| [[Stearic acid]] (18:0) | 18 | $\Delta^9$ desaturase | Oleic acid (18:1, $\Delta^9$) |

#### Human Limitations and Essential Fatty Acids
*   **Mammalian desaturase capabilities:** Humans possess $\Delta^4, \Delta^5, \Delta^6$, and $\Delta^9$ desaturases. 
*   **The "Carbon-9" Limit:** Human enzymes cannot introduce double bonds beyond carbon 9 (i.e., between C10 and the methyl-terminal end/omega end of the chain). 
*   **Plant capabilities:** Plants possess $\Delta^{12}$ and $\Delta^{15}$ desaturases and can therefore insert double bonds further down the chain. 
*   **Nutritional consequence:** Because humans cannot synthesize them, certain polyunsaturated fatty acids must be obtained from dietary plant sources. These are termed **[[essential fatty acids]]**.

| Essential Fatty Acid | Structure | Dietary Source | Human capability |
| :--- | :--- | :--- | :--- |
| **Linoleic acid** | 18:2 ($\Delta^{9,12}$), an $\omega$-6 | Vegetable oils (e.g., safflower oil) | Cannot synthesize |
| **Alpha-linolenic acid** | 18:3 ($\Delta^{9,12,15}$), an $\omega$-3 | Flaxseed, walnuts | Cannot synthesize |

> **Mnemonic for Essential Fatty Acids:**
> **"Lino-L-eic"** has **L**ess double bonds (2 double bonds, $\omega$-6).
> **"Lino-L-e-N-ic"** has **N**ext number of double bonds (3 double bonds, $\omega$-3).

#### Synthesis of Complex Polyunsaturated Fatty Acids (PUFAs)
While humans cannot synthesize linoleic acid de novo, once it is consumed in the diet, it serves as the essential precursor for longer, more highly unsaturated fatty acids.

*   **Synthesis of [[Arachidonic acid]]:** 
    1.  Linoleic acid (18:2, $\Delta^{9,12}$) undergoes desaturation by **$\Delta^6$ desaturase** to form gamma-linolenic acid (18:3, $\Delta^{6,9,12}$).
    2.  An [[elongase]] enzyme complex adds two carbons (using malonyl-CoA) to form di-homo-gamma-linolenic acid (20:3, $\Delta^{8,11,14}$).
    3.  A final desaturation by **$\Delta^5$ desaturase** produces arachidonic acid (20:4, $\Delta^{5,8,11,14}$), which is the primary precursor for [[eicosanoids]] (e.g., [[prostaglandins]], [[leukotrienes]]).

#### Regulation of Desaturase Activity
*   **Dietary Factors:** Expression of desaturase enzymes (like SCD1 in mice) is induced by high carbohydrate diets and [[insulin]].
*   **Inhibition:** Polyunsaturated fatty acids derived from the diet (such as $\omega$-3 and $\omega$-6 FA) act through nuclear receptors (e.g., PPARs) to suppress the gene expression of lipogenic enzymes including the desaturases.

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
