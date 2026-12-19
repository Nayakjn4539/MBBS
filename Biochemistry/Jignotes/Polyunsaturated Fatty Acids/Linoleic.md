---
status: pending
tags: []
subject: Biochemistry
topic: Polyunsaturated Fatty Acids
up: 441
---

# Linoleic Acid: An Essential Polyunsaturated Fatty Acid

## Biochemical Profile and Classification
Linoleic acid is a major dietary polyunsaturated fatty acid (PUFA) and holds immense physiological importance as a precursor for other critical lipids in the human body. 

*   **Carbon Chain Length:** 18 carbons
*   **Number of Double Bonds:** 2
*   **Standard Nomenclature:** 18:2(9,12) or 18:2;9,12 (Double bonds are located between carbons 9-10 and 12-13 from the carboxyl end).
*   **Omega Classification:** [[Omega-6 fatty acid]] (ω-6 or n-6), meaning the first double bond is located at the 6th carbon from the terminal methyl (omega) end. 
*   **Isomerism:** The double bonds in naturally occurring linoleic acid are almost exclusively in the *cis* configuration, which introduces "kinks" in the hydrocarbon chain and contributes to membrane fluidity.

> [!warning] Diagram Alert
> biochemical structure of linoleic acid showing 18 carbons and two cis double bonds at positions 9 and 12

## Concept of Essentiality
Linoleic acid is classified as an **[[Essential Fatty Acids|essential fatty acid]] (EFA)**. 
*   **Biochemical Basis:** The human body possesses desaturase enzymes (like Δ4, Δ5, Δ6, and Δ9 desaturases) but strictly lacks the ability to introduce double bonds beyond carbon 9 (between C-10 and the terminal methyl group). 
*   Therefore, humans cannot synthesize linoleic acid from precursor saturated or monounsaturated fatty acids like oleic acid, necessitating its mandatory intake through the diet.

## Dietary Sources
It is predominantly found in plant-based oils and seeds. 

| Source Category | Specific Food/Oil Examples |
| :--- | :--- |
| **Highest Content** | Safflower oil (approx. 75% - richest source) |
| **High Content** | Sunflower oil (62%), Corn oil (50%), Cottonseed oil (48%), Soybean oil (53%) |
| **Moderate Content** | Groundnut oil (32%), Canola oil (22%) |
| **Poor Sources** | Coconut oil (2%), Butter/Ghee (2%) |

## Metabolic Fate and Derivatives
Upon dietary ingestion, linoleic acid undergoes a series of elongation and desaturation reactions in the [[endoplasmic reticulum]] to form longer, more highly unsaturated fatty acids.

1.  **Desaturation:** Linoleic acid (18:2, ω-6) is acted upon by Δ6-desaturase to form **Gamma-linolenic acid** (GLA) (18:3, ω-6).
2.  **Elongation:** GLA is elongated by adding a two-carbon unit to form **Dihomo-gamma-linolenic acid** (DGLA) (20:3, ω-6).
3.  **Desaturation:** DGLA is acted upon by Δ5-desaturase to form **[[Arachidonic acid]]** (20:4; 5,8,11,14, ω-6).

*Note: Because arachidonic acid is synthesized directly from linoleic acid, it is considered a "semi-essential" fatty acid; it only becomes an strictly essential fatty acid if dietary linoleic acid is deficient.*

> [!warning] Diagram Alert
> metabolic pathway showing conversion of linoleic acid to arachidonic acid via elongation and desaturation steps

## Physiological Functions
Linoleic acid and its derivatives serve several vital roles in human metabolism:

*   **Synthesis of Eicosanoids:** Through its conversion to arachidonic acid, it acts as the ultimate precursor for the 2-series [[prostaglandins]] (e.g., PGE2), [[thromboxanes]] (e.g., TXA2), and 4-series [[leukotrienes]] (e.g., LTB4). These [[eicosanoids]] are potent local hormones mediating the [[Termination of Acute Inflammatory Response|inflammatory response]], smooth muscle contraction, and platelet homeostasis.
*   **Structural Integrity of Cell Membranes:** It is incorporated into tissue [[phospholipids]] (often at the carbon-2 position), ensuring normal membrane fluidity and proper functioning of membrane-bound enzymes and receptors.
*   **Skin Water Barrier:** It is an essential component of skin ceramides (e.g., acylglucosylceramide). It maintains the epidermal water permeability barrier, preventing excessive transepidermal water loss.
*   **Cholesterol Metabolism:** Linoleic acid promotes the esterification and excretion of [[cholesterol]]. Diets rich in ω-6 PUFAs lower total plasma cholesterol and [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL-C) levels, acting as an anti-atherogenic agent. *(However, excessive intake can also lower cardio-protective [[High Density Lipoprotein|high-density lipoprotein]] (HDL-C) levels).*
*   **Mitochondrial Function:** Maintains the integrity of the mitochondrial membrane; its absence leads to swelling and reduced efficiency of [[Oxidative Phosphorylation|oxidative phosphorylation]].

## Deficiency Manifestations
A diet lacking in linoleic acid leads to [[Poly Unsaturated Fatty Acids#Essential Fatty Acid Deficiency|essential fatty acid deficiency]] (EFAD). While rare in normal adults, it can be seen in patients on long-term total parenteral nutrition lacking lipid emulsions, or in severe fat malabsorption syndromes.

| Clinical Feature | Biochemical/Physiological Basis |
| :--- | :--- |
| **Phrynoderma (Toad Skin)** | Scaly dermatitis and follicular hyperkeratosis typically appearing on the posterior and lateral parts of limbs and buttocks. Caused by depletion of skin ceramides containing long-chain fatty acids. |
| **[[Fatty Liver]]** | Impaired synthesis of phospholipids and [[lipoproteins]] required to mobilize triacylglycerol out of the liver. |
| **Growth Retardation** | Impaired cellular proliferation and structural membrane synthesis in growing children/animals. |
| **Reproductive Failure** | Structural defects in gonadal lipids which normally have high PUFA concentrations. |
| **Poor Wound Healing** | Lack of arachidonic acid-derived eicosanoids needed to appropriately mediate inflammation and tissue repair. |

> **💡 Mnemonic:** 
> To remember the essential fatty acids: **"Leave Little Arachidonic"**
> **L** = **Linoleic acid** (Omega-6, strictly essential)
> **L** = **[[Linolenic acid]]** (Omega-3, strictly essential)
> **A** = **Arachidonic acid** (Omega-6, semi-essential, derived from Linoleic)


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
