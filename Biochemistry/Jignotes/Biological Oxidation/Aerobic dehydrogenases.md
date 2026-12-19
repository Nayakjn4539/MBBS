---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 251
---

### Aerobic Dehydrogenases

Aerobic dehydrogenases belong to the major enzyme class of [[oxidoreductases]] and play a vital role in biological oxidation. They catalyze the removal of hydrogen atoms from a substrate and can directly transfer them to oxygen.

#### Structure and Cofactors
*   **Protein Nature:** They are primarily flavoproteins.
*   **Prosthetic Groups:** They contain tightly bound flavin mononucleotide (FMN) or flavin adenine dinucleotide (FAD) as their prosthetic group.

#### Mechanism of Action
1.  **Substrate Oxidation:** The enzyme accepts two hydrogen atoms (2H⁺ and 2e⁻) from the substrate.
2.  **Reduction of Coenzyme:** The hydrogen atoms are transferred to the bound FMN or FAD, reducing them to FMNH₂ or FADH₂.
3.  **Transfer to Oxygen:** The reduced flavin coenzymes are auto-oxidizable. They directly donate the hydrogen atoms to molecular oxygen (O₂). 
4.  **Product Formation:** This direct transfer to oxygen results in the formation of [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] (H2O2) rather than water. 
5.  **Alternative Acceptors:** In laboratory or experimental settings, these enzymes can also donate hydrogens to artificial electron-acceptors such as methylene blue.

> [!warning] Diagram Alert
> Flowchart illustrating the transfer of electrons from a substrate to FMN/FAD, generating FMNH2/FADH2, and the subsequent transfer to molecular oxygen to yield hydrogen peroxide

#### Handling of Toxic Byproducts
The hydrogen peroxide (H2O2) produced by aerobic dehydrogenases is highly toxic to tissues. It is continuously scavenged and broken down into water and oxygen by [[hydroperoxidases]], primarily the enzyme [[catalase]].

#### Important Examples
**FAD-Dependent Aerobic Dehydrogenases:**
*   **D-amino acid oxidase**: Converts D-amino acids into alpha-keto acids and ammonia.
*   **Xanthine oxidase**: Converts hypoxanthine to xanthine, and xanthine to [[Uric Acid Synthesis Inhibitors|uric acid]]. (Contains FAD, [[molybdenum]], and [[iron]]).
*   **Aldehyde oxidase**: Oxidizes aldehydes to their corresponding acids.

**FMN-Dependent Aerobic Dehydrogenases:**
*   **L-amino acid oxidase**: Catalyzes the oxidative deamination of L-amino acids.

> **Mnemonic for Examples of Aerobic Dehydrogenases:**
> **D**ual **A**ction **X**-rays **L**eave **U**lcers
> *   **D** - D-amino acid oxidase
> *   **A** - Aldehyde oxidase
> *   **X** - Xanthine oxidase
> *   **L** - L-amino acid oxidase
> *   **U** - Urate oxidase

#### Aerobic vs. Anaerobic Dehydrogenases

| Feature | Aerobic Dehydrogenases | Anaerobic Dehydrogenases |
| :--- | :--- | :--- |
| **Interaction with Oxygen** | Can react directly with molecular oxygen (O₂) | Cannot react directly with molecular oxygen |
| **Electron Transfer** | Transfers hydrogens/electrons to flavoprotein (Fp) which is auto-oxidizable | Transfers hydrogens/electrons to NAD+ or Fp, which must be oxidized via the [[electron transport chain]] |
| **Generation of H₂O₂** | Produces hydrogen peroxide (H2O2) | Never produces H2O2 |
| **Primary Products** | Oxidized substrate + H2O2 | [[NADH]] + H⁺ or FpH₂ + Oxidized substrate |
| **Fate of Electrons** | Does not generate [[Adenosine Triphosphate\|ATP]] directly from the transfer to oxygen | Electrons funnel into the electron transport chain for [[Oxidative Phosphorylation\|oxidative phosphorylation]] (ATP synthesis) |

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
