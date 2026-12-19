---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 90
---

# SelenoCysteine

### Overview and Chemistry

Selenocysteine (often abbreviated as **Sec** or **U**) is universally recognized as the **21st protein-forming amino acid**. 
* **Structure:** It is a rare structural analog of [[Cysteine]] where the [[Sulfur]] atom is replaced by a [[Selenium]] atom.
* **Occurrence:** It is found exclusively at the active sites of a specific group of mammalian enzymes and proteins known collectively as Selenoproteins. There are approximately 25 known human genes encoding selenoproteins.
* **Formation:** Unlike most modified amino acids, it is not formed via post-translational modification. Instead, it is inserted **cotranslationally** directly into the growing polypeptide chain during [[protein biosynthesis]].

### Genetic Coding and the "Recoding" Mechanism

One of the most unique features of Selenocysteine is its genetic encoding. It does not have its own dedicated standard codon. 

* **The UGA Codon:** Selenocysteine is encoded by the UGA codon, which normally functions as a translation termination signal (a stop codon).
* **Recoding:** The process of converting the UGA codon from a stop signal to an amino acid coding signal is termed **recoding**.
* **Requirements for Recoding:** For the [[Ribosome]] to recognize UGA as Selenocysteine rather than a stop signal, specific cis-acting sequences and trans-acting factors are required:
  1. **SECIS element:** A specific stem-loop structure in the [[Transcription|messenger RNA]] (mRNA) called the **Selenocysteine Insertion Sequence**. In eukaryotes, this is located in the 3' Untranslated Region (3' UTR) of the mRNA.
  2. **tRNAsec:** A highly specific, dedicated transfer RNA that recognizes the UGA codon.
  3. **Trans-acting factors:** Includes a Selenocysteine-specific translation elongation factor (**eEFSec**) and a SECIS-binding protein (**SBP2**).

> [!warning] Diagram Alert
> Flowchart illustrating the recoding of the UGA stop codon in the presence of the SECIS element and tRNAsec during translation

### Biosynthesis and Cotranslational Incorporation

The biosynthesis of Selenocysteine occurs directly on its transfer RNA (tRNAsec), utilizing [[Serine]] as its precursor. 

1. **Charging:** The tRNAsec is initially charged with Serine by the enzyme Seryl-tRNA synthetase.
2. **Modification:** The serine attached to the tRNA is enzymatically modified to Selenocysteine. The Selenium donor for this reaction is Selenophosphate (synthesized by Selenophosphate synthetase).
3. **Incorporation:** The newly formed **Selenocysteinyl-tRNAsec** delivers the amino acid to the Ribosome where it is incorporated cotranslationally into the nascent [[Protein|protein]] at the UGA codon site.

### Key Selenoproteins and Enzymes

Selenocysteine is predominantly found in enzymes that catalyze oxidation-reduction reactions (redox reactions), where the Selenium atom plays a critical catalytic role. 

| Enzyme/Protein | Primary Function |
| :--- | :--- |
| **Glutathione peroxidase** | An essential antioxidant enzyme that neutralizes [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] and lipid peroxides, protecting cells (especially [[Red Cells\|Erythrocytes]]) from [[oxidative stress]]. |
| **Thioredoxin reductase** | Maintains the cellular redox state by reducing Thioredoxin; essential for cell proliferation and viability. |
| **Iodothyronine deiodinase** | Converts the prohormone [[Thyroxine]] (T4) to the active [[Triiodothyronine]] (T3) in peripheral tissues. |
| **Selenoprotein P** | A major extracellular glycoprotein in plasma that contains multiple selenocysteine residues; functions as a Selenium transport protein and antioxidant. |
| **Glycine reductase** | A bacterial enzyme (less emphasized in human clinical biochemistry) involved in amino acid metabolism. |

> **Mnemonic:** To remember the key aspects of Selenocysteine synthesis and coding:
> **"Serina's sister Selena from UGANda"** 
> * **Serina** = Serine (the precursor amino acid)
> * **Selena** = Selenocysteine
> * **UGANda** = UGA codon (the genetic code used)

### Clinical and Biological Significance

* **Antioxidant Defense:** Because most selenoproteins (like Glutathione peroxidase) are vital for scavenging [[reactive oxygen species]], a deficiency in Selenium compromises this defense mechanism, making cell membranes susceptible to free radical damage.
* **Keshan disease:** An endemic cardiomyopathy historically observed in regions of China with severe soil Selenium deficiency. The lack of dietary selenium restricts the synthesis of Selenoproteins, leading to oxidative damage to the Myocardium.
* **Thyroid Function:** Adequate selenium is required for the proper functioning of Iodothyronine deiodinase. Combined deficiency of [[Iodine]] and Selenium severely impairs Thyroid hormone metabolism.
* **Statin-Induced Myopathy:** Certain drugs, like [[HMG-CoA Reductase Inhibitors|Statins]], inhibit the cholesterol pathway, decreasing isopentenyl groups required for the full maturation/activity of tRNAsec. This mechanism is hypothesized to contribute to statin-induced myopathy, as it clinically mimics Selenium deficiency.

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
