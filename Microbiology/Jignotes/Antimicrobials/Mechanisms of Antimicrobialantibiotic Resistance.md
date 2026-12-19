---
status: pending
tags: []
subject: Microbiology
topic: Antimicrobials
up: 100
---
# Mechanisms of Antimicrobialantibiotic Resistance

# [[Enterococcal infections#Antimicrobial Resistance|Antimicrobial Resistance]] (AMR)

### Genetic Basis of [[Drug Resistance]]
*   **Intrinsic Resistance**: The innate ability of a bacterium to resist an antimicrobial agent due to its inherent structural or functional characteristics. For example, Gram-negative bacteria are naturally resistant to [[vancomycin]] because the drug is too large to cross their outer membrane.
*   **Acquired Resistance**: The emergence of resistance in normally susceptible bacteria through genetic adaptation.
    *   **Mutational Resistance**: Arises via spontaneous chromosomal mutations that alter the drug's target site or cellular permeability. A classic example is [[Mycobacterium tuberculosis]] developing resistance to [[streptomycin]] or [[isoniazid]].
    *   **[[Transferable Drug Resistance]]**: The acquisition of new resistance genes via horizontal gene transfer mechanisms such as [[conjugation]], [[transformation]], or [[transduction]]. This is frequently mediated by plasmids (e.g., R factor or Resistance transfer factor) and transposons.

### Core Mechanisms of Antibiotic Resistance

> [!warning] Diagram Alert
> mechanism of antibiotic resistance showing a bacterial cell with an active efflux pump, altered outer membrane porins, drug-inactivating enzymes in the periplasm, and a mutated ribosomal target site

**Mnemonic to remember mechanisms: IDEA**
*   **I**nactivation of the drug (Enzymatic)
*   **D**ecreased permeability
*   **E**fflux pumps
*   **A**lteration or Acquisition of a target site

#### 1. Enzymatic Inactivation or Modification of the Drug
Bacteria can produce specific [[Enzyme|enzymes]] that chemically modify or completely destroy the antibiotic, rendering it harmless.
*   **Beta-lactamases**: Enzymes that hydrolytically cleave the beta-lactam ring of [[penicillins]], cephalosporins, and related drugs. Notable examples include Extended spectrum beta-lactamases (ESBL), Metallo-beta-lactamases (MBL), and AmpC beta-lactamases.
*   **Acetyltransferases**: Enzymes that transfer an acetyl group to inactivate antibiotics like [[chloramphenicol]] or [[aminoglycosides]].
*   **Esterases**: Enzymes that hydrolyze the lactone ring of macrolides.

#### 2. Alteration of the Target Site
Modification of the intracellular target site physically prevents the antimicrobial agent from binding effectively to inhibit cellular function.
*   **Altered Penicillin-Binding Proteins (PBPs)**: Seen in Streptococcus pneumoniae resistance to beta-lactam antibiotics; structural changes in PBPs result in a vastly decreased binding affinity for the drug.
*   **Mutated DNA gyrase**: Point mutations in *gyrA* genes confer resistance to [[Fluroquinolones|fluoroquinolones]].
*   **Ribosomal Target Alteration**: Modification of the 30S ribosomal subunit or 50S ribosomal subunit confers resistance to aminoglycosides and macrolides, respectively.
*   **Mutations in [[Inhibitors of RNA Synthesis|RNA polymerase]]**: Structural mutation of this enzyme confers resistance to [[rifampicin]] (frequently observed in Mycobacterium tuberculosis).

#### 3. Acquisition of a New Target
The microorganism acquires genetic material to produce a bypass mechanism or a completely novel target that the antibiotic cannot recognize.
*   **Methicillin-resistant Staphylococcus aureus (MRSA)**: These strains acquire the *mecA gene*, which codes for an altered penicillin-binding protein known as PBP-2a. This new protein takes over cell wall synthesis but has an extremely low affinity for all currently available beta-lactam antibiotics.
*   **Vancomycin-resistant Enterococci (VRE)**: The normal peptidoglycan target *D-alanyl-D-alanine* is genetically modified by the *VanA gene* to *D-alanyl-D-lactate* (or D-ala-D-ser). This mutated stem peptide maintains cell wall stability but cannot be bound by vancomycin.

#### 4. Decreased Permeability / Reduced Uptake
Changes in the bacterial cell envelope prevent the drug from entering the cell and reaching its intracellular target.
*   This mechanism is predominantly utilized by Gram-negative bacteria, which restrict the cellular entry of beta-lactam antibiotics, [[tetracyclines]], and chloramphenicol by altering the number, size, or structure of porin channels in their outer membrane.

#### 5. Active Efflux Pumps
Bacteria express specialized transmembrane proteins that actively pump accumulated intracellular antibiotic molecules out of the bacterial cell.
*   Efflux pumps can be an intrinsic survival mechanism or acquired via plasmids or transposons.
*   Because these pumps often have broad substrate specificity, their overexpression frequently leads to multidrug resistance.
*   This is a highly common resistance mechanism against tetracyclines, macrolides, and fluoroquinolones.

### Summary of Mechanisms and Pathogen Examples

| Mechanism of Resistance | Target Antibiotic Class | Common Bacterial Examples |
| :--- | :--- | :--- |
| **Enzymatic destruction** | Penicillins, Cephalosporins | [[Staphylococcus aureus]] (produces penicillinase), Klebsiella pneumoniae (ESBL) |
| **Enzymatic modification** | Aminoglycosides, Chloramphenicol | Various Gram-negative enteric bacilli |
| **Target site alteration** | Fluoroquinolones (mutated DNA gyrase) | Staphylococcus aureus, Streptococcus pneumoniae |
| **New target synthesis** | [[Methicillin]] (PBP-2a), Vancomycin (D-ala-D-lac) | [[Staphylococcal infections\|MRSA]], VRE |
| **Decreased permeability** | Beta-lactam antibiotics, Tetracyclines | Various Gram-negative bacteria (altered porins) |
| **Active Efflux** | Tetracyclines, Macrolides | Various Gram-negative bacteria |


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
