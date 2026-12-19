---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 200
---

# Unsaturated Fatty Acids

Unsaturated fatty acids are a class of [[fatty acids]] that contain one or more double bonds within their hydrocarbon chains. At physiological pH, the terminal carboxyl group ionizes, rendering them amphipathic (containing both hydrophilic and hydrophobic regions), although the long hydrophobic hydrocarbon chain predominates. 

#### Classification Based on the Number of Double Bonds
1. **Monounsaturated fatty acids (MUFA):** Contain exactly one double bond. 
   * Example: Oleic acid, Palmitoleic acid.
2. **Polyunsaturated fatty acids (PUFA):** Contain two or more double bonds. When multiple double bonds are present, they are almost always spaced at three-carbon intervals (separated by a methylene group).
   * Example: Linoleic acid, [[Arachidonic acid]].

#### Nomenclature and Designation Systems
The systematic naming of unsaturated fatty acids utilizes the suffix **"-enoic"** (as opposed to "-anoic" for saturated fatty acids). Two major systems are used to specify the position of the double bonds:
* **The Delta ($\Delta$) System:** Carbon atoms are numbered starting from the carboxyl carbon (C-1). The position of the double bond is indicated by a superscript number following a delta symbol. For example, 18:2($\Delta^{9,12}$) indicates an 18-carbon chain with two double bonds located between C-9/C-10 and C-12/C-13.
* **The Omega ($\omega$) or n-System:** Carbon atoms are numbered starting from the terminal methyl carbon ($\omega$-carbon). The position of the *first* double bond from this end dictates the family classification (e.g., $\omega$-3, $\omega$-6, or $\omega$-9 series).

#### Geometric Isomerism
Unsaturated fatty acids exhibit geometric isomerism based on the spatial arrangement of atoms around the rigid double bond:
* **Cis-Isomers:** The acyl chains are on the *same side* of the double bond. This introduces a "kink" or bend of approximately 120° in the hydrocarbon chain. This bend prevents tight crystalline packing, thereby lowering the melting point and increasing the fluidity of the [[cell membrane]]. Almost all naturally occurring unsaturated fatty acids exist in the cis-configuration.
* **Trans-Isomers:** The acyl chains are on *opposite sides* of the double bond, resulting in a straight chain similar to a saturated fatty acid. [[Trans fatty acids]] typically arise as a byproduct of the commercial, partial hydrogenation of vegetable oils (e.g., margarine production). 

> [!warning] Diagram Alert
> structure showing cis and trans isomerism of unsaturated fatty acids

#### Essential Fatty Acids (EFA)
Humans and other mammals possess desaturase enzymes (e.g., $\Delta^9$ desaturase) but lack the enzymatic machinery to introduce double bonds beyond carbon 9. Therefore, certain polyunsaturated fatty acids must be supplied in the diet. 
* **Linoleic acid (18:2, $\omega$-6):** The most strictly essential fatty acid. 
* **[[Linolenic acid]] (18:3, $\omega$-3):** An essential dietary requirement important for growth and development.
* **Arachidonic acid (20:4, $\omega$-6):** Considered *semi-essential*, because it can be synthesized endogenously from dietary linoleic acid. It becomes strictly essential only if linoleic acid is deficient.

> **Mnemonic for Essential Fatty Acids:** 
> **ALL** are essential:
> **A**rachidonic acid
> **L**inoleic acid
> **L**inolenic acid

#### Biologically Important Unsaturated Fatty Acids

| Common Name | Notation | Omega Class | Dietary Source / Tissue Location |
| :--- | :--- | :--- | :--- |
| **Palmitoleic acid** | 16:1($\Delta^9$) | $\omega$-7 | Body fat, most tissues |
| **Oleic acid** | 18:1($\Delta^9$) | $\omega$-9 | Olive oil, human body fat |
| **Linoleic acid** | 18:2($\Delta^{9,12}$) | $\omega$-6 | Sunflower oil, safflower oil, corn oil |
| **Linolenic acid** | 18:3($\Delta^{9,12,15}$) | $\omega$-3 | Linseed oil, flaxseed oil, canola oil |
| **Arachidonic acid** | 20:4($\Delta^{5,8,11,14}$) | $\omega$-6 | Peanut oil, animal fats, membrane [[phospholipids]] |
| **Timnodonic acid (EPA)** | 20:5($\Delta^{5,8,11,14,17}$) | $\omega$-3 | Fish oils, brain tissue |
| **[[Docosahexaenoic acid]] (DHA)** | 22:6($\Delta^{4,7,10,13,16,19}$) | $\omega$-3 | Fish oils, breast milk, retina, cerebral cortex |
| **Nervonic acid** | 24:1($\Delta^{15}$) | $\omega$-9 | [[Sphingomyelin]] in brain white matter |

#### Biomedical and Clinical Significance
1. **Membrane Fluidity:** The cis-double bonds in unsaturated fatty acids prevent tight packing of membrane [[lipids]], regulating cell membrane fluidity and the function of embedded integral proteins.
2. **Synthesis of Eicosanoids:** Arachidonic acid is the direct precursor for [[eicosanoids]], which are potent, short-range signaling molecules that include [[prostaglandins]], [[thromboxanes]], and [[leukotrienes]]. These molecules mediate the inflammatory response, pain, platelet aggregation, and smooth muscle contraction.
3. **Cardiovascular Health:** 
   * Substitution of saturated fats with MUFAs and PUFAs lowers total plasma [[cholesterol]] and low density lipoproteins (LDL).
   * **Omega-3 PUFAs (EPA and DHA):** Decrease plasma [[triacylglycerols]], suppress cardiac arrhythmias, reduce platelet aggregation (thrombosis), and exhibit systemic anti-inflammatory effects.
4. **Brain and Retina Development:** Docosahexaenoic acid (DHA) is accumulated in the fetal brain and retina and is a critical component for normal nervous system development. Deficiencies have been associated with visual impairments (e.g., retinitis pigmentosa) and neurodevelopmental issues.
5. **Trans Fatty Acid Hazards:** Dietary consumption of trans fatty acids elevates LDL levels while reducing cardioprotective [[High Density Lipoprotein|high density lipoproteins]] (HDL). This drastically increases the risk for [[atherosclerosis]] and coronary heart disease.
6. **Essential Fatty Acid Deficiency:** A rare condition resulting from lipid malabsorption or extended parenteral nutrition devoid of lipids. Clinical manifestations include:
   * **Phrynoderma (Toad skin):** Follicular hyperkeratosis characterized by scaly, horny skin eruptions on the limbs and back.
   * Hair loss and poor wound healing.
   * Increased risk of [[fatty liver]] disease.
7. **Rancidity:** The highly reactive double bonds of polyunsaturated fatty acids are susceptible to free radical-mediated non-enzymatic oxidation (lipid peroxidation). This causes oxidative degradation known as rancidity, which ruins the taste/smell of foods and contributes to cellular damage in vivo. Antioxidants such as [[Vitamin E]] (tocopherols) act as chain-breaking antioxidants to protect these bonds.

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
