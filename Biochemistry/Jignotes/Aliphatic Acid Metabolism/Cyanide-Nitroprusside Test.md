---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 493
---

# Cyanide-Nitroprusside Test

#### Overview
The Cyanide-Nitroprusside test (often referred to as the Lewis test) is a rapid and highly valuable biochemical screening test used primarily to detect the abnormal presence of sulfur-containing amino acids that possess disulfide bonds, specifically cystine and homocystine, in a urine sample. It is a critical first-line diagnostic tool in the evaluation of specific [[aminoacidurias]].

#### Principle of the Test
1. **Alkalinization:** The urine environment is first made alkaline, typically using ammonium hydroxide.
2. **Reduction of Disulfide Bonds:** Sodium cyanide (NaCN) or potassium cyanide (KCN) is added to the alkaline urine. The cyanide acts as a potent reducing agent that cleaves the disulfide bonds present in the target molecules:
   * Cystine is reduced to yield two molecules of [[cysteine]].
   * Homocystine is reduced to yield two molecules of [[One-Carbon Metabolism|homocysteine]].
3. **Colorimetric Reaction:** Freshly prepared sodium nitroprusside is then added to the mixture. The newly freed sulfhydryl (-SH) groups of cysteine or homocysteine react with the nitroprusside ion. This reaction produces a characteristic magenta-red colored complex (or deep purple color). The intensity of the resulting color is directly proportional to the free –SH content in the sample.

> [!warning] Diagram Alert
> Flowchart demonstrating the chemical reduction of cystine to cysteine by sodium cyanide, followed by the colorimetric reaction between free sulfhydryl groups and sodium nitroprusside to form a magenta-red complex

#### Standard Laboratory Procedure
1. Saturate 5 mL of the urine sample with sodium chloride.
2. Add a few drops of ammonium hydroxide to alkalinize the solution. *(Note: Some variations of the test involve adding 4 drops of ammoniacal silver nitrate).*
3. Add a few drops of sodium cyanide or potassium cyanide and wait for about 1 minute until the solution is clear. This waiting period allows the chemical reduction of the disulfide bonds to occur.
4. Add 4 drops of freshly prepared sodium nitroprusside solution.
5. **Observation:** A positive result is indicated by a magenta-red colored complex or purple ring/color appearing within 2–3 minutes, which usually persists for at least 2–3 minutes.

#### Clinical Significance
A positive Cyanide-Nitroprusside test indicates the presence of abnormal levels of disulfide-containing amino acids and warrants further confirmatory testing, such as chromatography or tandem mass spectrometry, to identify the specific metabolic disorder. It is characteristically positive in two major clinical conditions:

*   **[[Cystinuria]]:** An autosomal recessive disorder caused by a mutation affecting the dibasic amino acid transporter located in the renal tubular cells and [[intestinal mucosa]]. This defect leads to a failure in reabsorption and massive urinary excretion of the dibasic amino acids. Because cystine is relatively insoluble, its accumulation frequently leads to the formation of cystine stones (a form of nephrolithiasis) causing urinary tract obstruction and secondary infections.
*   **Homocystinuria:** An [[Inborn errors of metabolism\|inborn error of metabolism]] most commonly caused by a deficiency in the enzyme cystathionine beta-synthase. This enzymatic block leads to severely elevated levels of homocysteine, homocystine, and [[methionine]] in the blood and urine. Clinical hallmarks include mental retardation, [[ectopia lentis]] (subluxation of the lens), skeletal deformities similar to [[Marfan syndrome]], and life-threatening thromboembolic episodes.

#### Important Differential Notes
| Feature | Cystinuria | Homocystinuria |
| :--- | :--- | :--- |
| **Primary Defect** | Membrane transporter defect | Enzyme deficiency |
| **Main Urinary Metabolites** | Cystine, Ornithine, Lysine, Arginine | Homocystine, Homocysteine, Methionine |
| **Cyanide-Nitroprusside Test** | Positive | Positive |
| **Key Clinical Presentation** | Renal calculi, Flank pain, Hematuria | Ectopia lentis, Mental retardation, Thrombosis, Osteoporosis |

> **Mnemonic for Amino Acids excreted in Cystinuria:**
> Remember **COLA**
> **C** - Cystine *(This specific amino acid yields the positive Cyanide-Nitroprusside test!)*
> **O** - Ornithine
> **L** - [[Lysine]]
> **A** - [[Arginine]]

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
