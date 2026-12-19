---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 30
---

# Peroxisomes

### **PEROXISOMES (MICROBODIES)**

**Structure and Characteristics**
* Peroxisomes are single-membrane-enclosed cellular organelles, frequently referred to as microbodies.
* They are spherical or oval-shaped and typically measure 0.3-1.5 mm in diameter.
* The matrix of the peroxisome is granular in nature.
* Unlike [[mitochondria]], they do not have an energy-coupled electron transport system and thus do not generate [[Adenosine Triphosphate|ATP]].
* They are formed by budding off from the [[Cytoplasm and its organelles|smooth endoplasmic reticulum]] or through the division of pre-existing peroxisomes.
* Plant cells contain a specialized type of peroxisome called glyoxysomes, which selectively participate in the glyoxylate pathway.

> [!warning] Diagram Alert
> Structure of a cell highlighting the single-membrane peroxisome budding from the smooth endoplasmic reticulum

**Marker Enzymes**
* **[[Catalase]]**: The most prominent enzyme; it protects the cell from oxidative damage by converting toxic [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$) into water and oxygen ($2H_2O_2 \rightarrow 2H_2O + O_2$).
* **Urate oxidase** and various **peroxidases**.

**Metabolic Functions**
* **$\beta$-Oxidation of [[Very Long Chain Fatty Acids]] (VLCFA):** Peroxisomes perform the initial $\beta$-oxidation of VLCFAs (fatty acids with chain lengths > $C_{20}$, $C_{22}$, $C_{26}$). The enzymes shorten the chains down to octanoyl-CoA, after which further oxidation takes place inside the mitochondria. The flavoprotein-linked dehydrogenase step in peroxisomes yields $H_2O_2$ instead of $FADH_2$, which is why this pathway does not yield ATP directly.
* **$\alpha$-Oxidation:** Peroxisomes are the primary site for the $\alpha$-oxidation of branched-chain fatty acids, most notably phytanic acid.
* **Synthesis of [[Plasmalogens]]:** Peroxisomes synthesize plasmalogens (ether glycerolipids), which are essential structural components of the myelin sheath in the nervous system and the cell membrane.
* **Bile Acid Synthesis and Conjugation:** They play a crucial role in shortening the side chains of [[cholesterol]] during the formation of primary [[bile acids]]. The conjugation of primary bile acids with [[glycine]] or taurine also takes place exclusively within liver peroxisomes.
* **Synthesis of Lipids:** They contribute to the synthesis of cholesterol, [[glycolipids]], and dolichol.
* **Scavenging of Free Radicals:** The presence of catalase and peroxidases allows peroxisomes to safely destroy unwanted peroxides and protect the cell from [[reactive oxygen species]].

**Peroxisomal vs. Mitochondrial $\beta$-Oxidation**

| Feature | Peroxisomal $\beta$-Oxidation | Mitochondrial $\beta$-Oxidation |
| :--- | :--- | :--- |
| **Substrate Affinity** | Very long chain fatty acids ($>C_{20}$) | Short, medium, and long chain fatty acids |
| **Energy Yield** | Does not generate ATP (produces heat and $H_2O_2$) | Generates large amounts of ATP |
| **End Product** | Octanoyl-CoA and [[Acetyl-CoA carboxylase\|acetyl-CoA]] | Acetyl-CoA |
| **Initial Dehydrogenase Product** | Hydrogen peroxide ($H_2O_2$) | $FADH_2$ |

### **Applied Biochemistry & Peroxisome Biogenesis Disorders**

*Note: Peroxisomal enzymes are highly inducible by a high-fat diet and the administration of hypolipidemic drugs like clofibrate.*

**1. [[Peroxisomes|Zellweger Syndrome]] (Cerebrohepatorenal Syndrome)**
* **Biochemical Defect:** A rare [[autosomal recessive]] disorder characterized by the complete absence of functional peroxisomes in tissues. It is caused by a defect in the Peroxisome Targeting Sequence (PTS), preventing newly synthesized enzymes from being imported into the organelle.
* **Pathogenesis:** Results in an inability to oxidize very long chain fatty acids ($C_{26}-C_{38}$) and phytanic acid, leading to their toxic accumulation in the brain, liver, and kidneys.
* **Clinical Features:** Resembles Down's syndrome (Mongoloid facies, hypertelorism, unslanting palpebral fissures, frontal bossing, high forehead, and Brushfield spots). It presents with severe intellectual disability, hepatomegaly, and is frequently fatal within the first year of life.

**2. Adrenoleukodystrophy (Brown-Schilder’s Disease)**
* **Biochemical Defect:** Insufficient oxidation of very long chain fatty acids due to a specific deficiency in peroxisomal matrix proteins.
* **Pathogenesis:** VLCFAs accumulate and relentlessly destroy the myelin sheaths surrounding the nerves.
* **Clinical Features:** Progressive neurodegeneration affecting the brain, liver, and kidneys.
* **Treatment:** Lorenzo's oil (a 4:1 mixture of glyceryl trioleate and glyceryl trierucate) is used as a therapeutic intervention.

**3. Refsum's Disease**
* **Biochemical Defect:** Deficiency of the peroxisomal enzyme phytanoyl-CoA oxidase (hydroxylase), which impairs the $\alpha$-oxidation pathway.
* **Pathogenesis:** Toxic accumulation of phytanic acid (a branched-chain fatty acid derived from dietary phytols) in plasma and tissues.
* **Clinical Features:** Asymptomatic initially, progressing to retinitis pigmentosa, peripheral neuropathy, cerebellar ataxia, ichthyosis (scaly skin), and cardiac arrhythmias. Symptoms rapidly aggravate upon consuming dairy products or milk.
* **Treatment:** Strict dietary restriction of phytanic acid precursors (avoiding dairy, milk, and green leafy vegetables).

> **Mnemonic for Peroxisome Functions:**
> **"V-CHAP B"**
> **V** - **V**ery long chain fatty acid $\beta$-oxidation
> **C** - **C**holesterol, Catalase, and Core lipid synthesis
> **H** - **H**ydrogen peroxide degradation
> **A** - **A**lpha-oxidation (Phytanic acid)
> **P** - **P**lasmalogen synthesis
> **B** - **B**ile acid conjugation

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
