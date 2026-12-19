---
status: pending
tags: []
subject: Biochemistry
topic: Nucleotides Chemistry And Metabolism
up: 713
---

# Nucleoside Triphosphate

A nucleoside triphosphate (NTP) is a molecule containing a nitrogenous base bound to a pentose sugar (which together form a nucleoside), along with three phosphate groups. These molecules are essential to life, acting as the primary carriers of chemical energy, the building blocks for [[nucleic acids]], and key regulators of cellular metabolism.

### Structural Components
The structure of a nucleoside triphosphate is defined by three distinct components linked together:
1. **Nitrogenous base**: Either a purine (Adenine, Guanine) or a pyrimidine (Cytosine, Thymine, Uracil).
2. **Pentose sugar**: Either ribose (in RNA) or deoxyribose (in DNA). The base is attached to the C-1' carbon of the sugar via a **beta-N-glycosidic bond**.
3. **Phosphate groups**: Three phosphate groups (designated α, β, and γ) are attached to the C-5' hydroxyl group of the sugar.
   * The first phosphate (α) is linked to the sugar via a **phosphoester bond**.
   * The second (β) and third (γ) phosphates are linked to each other by **phosphoanhydride bonds**. The cleavage of these high-energy bonds releases the energy required for cellular work.

> [!warning] Diagram Alert
> Molecular structure of a generic nucleoside triphosphate showing the nitrogenous base, pentose sugar, and three phosphate groups (alpha, beta, gamma) highlighting the high-energy phosphoanhydride bonds

### Nomenclature and Types

Nucleoside triphosphates are classified based on their pentose sugar into ribonucleoside triphosphates (NTPs) and deoxyribonucleoside triphosphates (dNTPs).

| Base | Pentose Sugar | Nucleoside | Nucleoside Triphosphate (RNA Precursor) | Deoxyribonucleoside Triphosphate (DNA Precursor) |
| :--- | :--- | :--- | :--- | :--- |
| **Adenine** | Ribose / Deoxyribose | [[Adenosine]] | [[Adenosine Triphosphate\|ATP]] (Adenosine triphosphate) | dATP (Deoxyadenosine triphosphate) |
| **Guanine** | Ribose / Deoxyribose | Guanosine | GTP (Guanosine triphosphate) | dGTP (Deoxyguanosine triphosphate) |
| **Cytosine** | Ribose / Deoxyribose | Cytidine | CTP (Cytidine triphosphate) | dCTP (Deoxycytidine triphosphate) |
| **Uracil** | Ribose | Uridine | UTP (Uridine triphosphate) | *Not applicable* |
| **Thymine** | Deoxyribose | Thymidine | *Not applicable* | dTTP (Deoxythymidine triphosphate) |

### Biological Functions

Nucleoside triphosphates are highly versatile molecules performing specific physiological functions beyond being monomeric precursors for [[ribonucleic acid]] (RNA) and deoxyribonucleic acid (DNA). 

* **ATP (Adenosine Triphosphate)**: 
  * The universal "energy currency" of the cell.
  * Powers [[Mechanism of Skeletal Muscle Contraction|muscle contraction]], [[active transport]] across cell membranes (e.g., Na+/K+ ATPase), and maintains ion gradients.
  * Acts as a phosphate donor in kinase reactions.
* **GTP (Guanosine Triphosphate)**: 
  * Drives protein synthesis (translation) and mRNA capping.
  * Functions in signal transduction via [[G Proteins|G-proteins]].
  * Acts as a required precursor for the synthesis of tetrahydrobiopterin (a crucial cofactor for amino acid hydroxylases).
* **UTP (Uridine Triphosphate)**: 
  * Drives carbohydrate metabolism and sugar interconversions.
  * Required for the formation of [[Glycogenesis 1|UDP-glucose]], the activated precursor for [[glycogenesis]] (glycogen synthesis) and glucuronidation processes.
* **CTP (Cytidine Triphosphate)**: 
  * Required for lipid biosynthesis.
  * Drives the synthesis of phosphoglycerides and [[sphingomyelin]] via activated intermediates like CDP-choline and CDP-diacylglycerol.

> **Mnemonic for Specific NTP Functions:**
> **A**lways **T**hink **P**ower (**ATP** = Energy/Power)
> **G**reat **T**ranslation **P**roteins (**GTP** = Protein synthesis & G-proteins)
> **U**ses **T**he **P**olysaccharides (**UTP** = Sugars/Glycogen)
> **C**reates **T**he **P**hospholipids (**CTP** = Cell membrane lipids)

### Biosynthesis and Interconversion

To participate in metabolic reactions and nucleic acid synthesis, nucleoside monophosphates (NMPs) must be converted into their active triphosphate forms. This is achieved through sequential phosphorylation, mostly utilizing the high-energy phosphate donated by ATP.

1. **Formation of Diphosphates**: 
   Catalyzed by base-specific **nucleoside monophosphate kinases** (e.g., adenylate kinase, guanylate kinase). They do not discriminate between ribose and deoxyribose sugars.
   * *Reaction:* NMP + ATP ⇌ NDP + ADP

2. **Formation of Triphosphates**:
   Catalyzed by **nucleoside diphosphate kinase**. Unlike the monophosphate kinases, this enzyme possesses broad substrate specificity, acting on any purine or pyrimidine NDP or dNDP.
   * *Reaction:* NDP + ATP ⇌ NTP + ADP 

3. **Formation of Deoxyribonucleotides**:
   Ribonucleoside diphosphates (NDPs) are directly reduced to deoxyribonucleoside diphosphates (dNDPs) by the enzyme **ribonucleotide reductase**. The dNDPs are subsequently phosphorylated to dNTPs to be utilized in [[DNA replication]].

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
