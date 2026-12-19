---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 57
---

# Properties of amino acids

### Physical Properties of Amino Acids
*   **Physical State:** [[Amino acids]] are colorless, crystalline substances.
*   **Melting Point:** They possess high melting points (generally >200°C), which reflects their ionic nature.
*   **Solubility:** Highly soluble in polar solvents like water and alcohol; insoluble in non-polar organic solvents like benzene or General Anaesthetics.
*   **Taste Profile:** 
    *   *Sweet:* [[Glycine]], [[alanine]], [[valine]], [[serine]], [[tryptophan]], [[histidine]], and [[proline]].
    *   *Bitter:* [[Isoleucine]] and [[arginine]].
    *   *Tasteless:* [[Leucine]].
    *   *Flavoring agents:* Monosodium glutamate (MSG) is a widely used flavor enhancer. Aspartame (a dipeptide of [[aspartic acid]] and [[phenylalanine]]) is a common artificial sweetener.

### Stereoisomerism and Optical Activity
*   **Chirality:** Every standard alpha-amino acid, with the sole exception of glycine, has an asymmetric (chiral) alpha-carbon atom bound to four different groups. 
*   **Optical Activity:** Due to this chirality, amino acids are optically active and exist as *D* and *L* stereoisomers.
*   **Biological Distribution:** Mammalian tissue proteins are composed exclusively of **L-amino acids**. 
*   **Clinical Note:** **D-amino acids** are not found in human proteins but do occur in nature, specifically in bacterial cell walls and certain polypeptide antibiotics (e.g., gramicidin, [[bacitracin]]).

### Ultraviolet (UV) Light Absorption
*   While amino acids do not absorb visible light (hence they are colorless), the **aromatic amino acids** strongly absorb ultraviolet light between **250 nm and 290 nm**.
*   **Tryptophan** is responsible for the maximum UV light absorption at **280 nm**, followed by **[[tyrosine]]** and **phenylalanine**. This property is widely used in laboratory assays to quantify protein concentration.
*   *Mnemonic for Aromatic Amino Acids:* **P**ine and **T**imber **T**rees (Phe, Tyr, Trp).

### Acid-Base Properties and Charge
Amino acids are **amphoteric** molecules, meaning they can act as both acids (proton donors) and bases (proton acceptors) depending on the pH of the surrounding medium.

#### The Zwitterion (Dipolar Ion)
At a specific pH, an amino acid carries both a positive charge (on the protonated amino group, -NH3⁺) and a negative charge (on the deprotonated carboxyl group, -COO⁻). This form is called a **[[Zwitterion]]**.
*   **Isoelectric pH (pI):** The exact pH at which the amino acid exists exclusively as a Zwitterion with a **net charge of zero**.
*   **Characteristics of an amino acid at its pI:**
    *   No mobility in an electric field (does not migrate towards cathode or anode).
    *   Minimum solubility (can easily precipitate).
    *   Maximum precipitability.
    *   Minimum buffering capacity.
*   **Behavior in varied pH:**
    *   **pH < pI (Acidic environment):** The amino acid is fully protonated and carries a **net positive charge** (migrates to the cathode).
    *   **pH > pI (Basic/Alkaline environment):** The amino acid is deprotonated and carries a **net negative charge** (migrates to the anode).

> [!warning] Diagram Alert
> Titration curve of an amino acid demonstrating the transition from a positively charged cation at low pH, to the zwitterion form at the isoelectric pH (pI), to a negatively charged anion at high pH

#### Buffering Capacity
*   An amino acid exhibits its maximum buffering capacity at a pH equal to its pKa (according to the **Henderson-Hasselbalch equation**).
*   **Physiological importance:** The imidazole side chain of **histidine** has a pKa of approximately 6.1 (ranging functionally up to 7.4 depending on the protein environment). Because this is closest to the physiological pH of 7.4, histidine provides the maximum buffering capacity in blood proteins like **[[hemoglobin]]**.

### Chemical Reactions of Amino Acids
The chemical reactions of amino acids are driven by their specific functional groups: the carboxyl group, the amino group, and the variable side chain (R-group).

#### 1. Reactions due to the Carboxyl Group (-COOH)
*   **Decarboxylation:** Removal of carbon dioxide to form biologically highly active **biogenic amines**. This reaction requires **pyridoxal phosphate** (PLP, Vitamin B6 derivative) as a coenzyme.
    *   *Histidine* → **[[Histamine]]** (mediates allergic reactions and gastric acid secretion).
    *   *[[Glutamic acid|Glutamate]]* → **[[Gamma-aminobutyric acid]]** (GABA, major inhibitory neurotransmitter).
    *   *Tyrosine* → **Tyramine** (and eventually [[Dopamine Precursor - Levodopa|dopamine]], [[norepinephrine]], [[epinephrine]]).
    *   *Tryptophan* → **Tryptamine** (and eventually [[serotonin]]/[[melatonin]]).
    *   *Serine* → **Ethanolamine**.

#### 2. Reactions due to the Amino Group (-NH2)
*   **Transamination:** The transfer of an alpha-amino group to an alpha-keto acid to synthesize non-essential amino acids. Catalyzed by aminotransferases (requires PLP).
*   **Oxidative Deamination:** The removal of the amino group as free ammonia (NH3) to enter the [[Urea Cycle|urea cycle]]. Specifically performed on a large scale by **glutamate dehydrogenase**.

#### 3. Peptide Bond Formation
The alpha-carboxyl group of one amino acid links covalently with the alpha-amino group of a second amino acid, releasing a molecule of water to form a **[[Peptide bond formation|peptide bond]]**. This is the primary linkage in protein structure.

### Color Reactions of Amino Acids
These qualitative biochemical tests are used to detect specific amino acids based on their unique side chains.

| Reaction/Test | Target Amino Acid(s) | Group Detected |
| :--- | :--- | :--- |
| **Ninhydrin test** | All alpha-amino acids | Alpha-amino group (Yields *Ruhemann's purple*) |
| **Xanthoproteic test** | Tryptophan, Tyrosine, Phenylalanine | Benzene ring (Aromatic groups) |
| **Millon's test** | Tyrosine | Phenol group |
| **Hopkins-Cole test** | Tryptophan | Indole ring |
| **Sakaguchi's test** | Arginine | Guanidinium group |
| **Lead sulfide test** (Sulfur test) | [[Cysteine]] | Sulfhydryl (-SH) group |
| **Pauly's test** | Histidine, Tyrosine | Imidazole ring, Phenol ring |

*Mnemonic for Sakaguchi's Test:* **A**rgentina has **S**akura **G**ardens (Arginine = Sakaguchi's test = Guanidinium group).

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
