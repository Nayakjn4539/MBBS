---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 899
---
# Antibacterials that Cause misreading of m-RNA

### Aminoglycosides

Aminoglycosides are a clinically important class of antibacterial agents that primarily target and disrupt bacterial protein synthesis. Unlike most other protein synthesis inhibitors which are bacteriostatic, aminoglycosides are potent bactericidal drugs. 

#### Mechanism of Action
The bactericidal activity of aminoglycosides stems from their ability to bind to the bacterial ribosome and cause the misreading of the [[Transcription|messenger RNA]] (mRNA). 

*   **Ribosomal Binding:** They passively diffuse across the outer membrane of gram-negative bacteria via porin channels and are then actively transported across the inner cell membrane via an oxygen-dependent process. Inside the cell, they bind irreversibly to the 30S ribosomal subunit.
*   **Interference with Initiation:** They block the formation of the initiation complex by fixing the 30S-50S ribosomal complex at the start codon (AUG) of the mRNA.
*   **Misreading of mRNA:** Their binding distorts the A-site of the ribosome, causing a misreading of the mRNA code. This leads to the incorporation of incorrect [[amino acids]] into the growing polypeptide chain.
*   **Premature Termination:** The disruption leads to premature termination of translation and the detachment of the ribosomal complex with incompletely synthesized proteins.
*   **Bactericidal Effect:** The resulting abnormal, misfolded proteins are inserted into the [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]], altering its permeability and leading to cell death. 

> [!warning] Diagram Alert
> Mechanism of action of aminoglycosides showing drug binding to the 30S ribosomal subunit, blockade of the initiation complex, misreading of the mRNA sequence, and the subsequent production of abnormal proteins

#### Key Drugs in the Class
| Drug | Clinical Notes |
| :--- | :--- |
| **[[Gentamicin]]** | The most commonly used aminoglycoside for severe gram-negative infections. Often combined with beta-lactam antibiotics for synergy against Enterococcus species. |
| **[[Amikacin]]** | Has the broadest [[Halogens as disinfectant#Antimicrobial Spectrum\|antimicrobial spectrum]] in the class. It is highly resistant to aminoglycoside-modifying enzymes and is reserved for multidrug-resistant hospital-acquired infections. |
| **[[Tobramycin]]** | Similar to gentamicin but has superior activity against *[[Pseudomonas aeruginosa]]*. Available as an inhaled formulation for [[cystic fibrosis]] patients. |
| **[[Streptomycin]]** | Historically the first aminoglycoside. Used currently as a second-line agent for [[Mycobacterium tuberculosis]] and for the treatment of rare infections like [[plague]] and [[tularemia]]. |
| **[[Neomycin]]** | Highly toxic if given systemically. Limited to topical use for skin infections or administered orally for gut sterilization prior to bowel surgery or in hepatic encephalopathy. |

#### Antimicrobial Spectrum
Aminoglycosides have a narrow but potent spectrum focused heavily on difficult-to-treat infections:
*   **Target Organisms:** Highly active against aerobic gram-negative bacilli (e.g., *[[Escherichia coli]]*, *Klebsiella pneumoniae*, *Enterobacter species*, *Pseudomonas aeruginosa*).
*   **Oxygen Requirement:** Because the active transport of the drug into the bacterial cell depends on oxygen, these drugs are completely ineffective against anaerobic bacteria.
*   **Synergism:** When used alone, they have limited activity against gram-positive cocci. However, when combined with a cell wall inhibitor (like a penicillin or [[vancomycin]]), they exhibit marked synergistic killing against *[[Staphylococcus aureus]]*, *Streptococcus pneumoniae*, and *Enterococcus faecalis*. 

#### Pharmacokinetics and Dosing
*   **Absorption:** Highly polar cations; they are very poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (<1%) and must be given via intravenous route or intramuscular route for systemic infections.
*   **Distribution:** Do not penetrate well into most cells, the [[central nervous system]] (CNS), or the eye. They have a low [[volume of distribution]]. 
*   **Metabolism & Excretion:** Excreted almost entirely unchanged by [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] in the kidneys. Doses must be heavily adjusted in patients with renal impairment.
*   **Dosing Strategy:** Aminoglycosides exhibit **concentration-dependent killing** and a significant **postantibiotic effect (PAE)** (continued bacterial suppression even after drug levels fall below the minimum inhibitory concentration). Because of this, **high-dose, extended-interval dosing** (once-daily dosing) is preferred to maximize efficacy and reduce toxicity.

#### Adverse Effects
Aminoglycosides have a narrow therapeutic index and can cause serious toxicity, requiring therapeutic drug monitoring. 

**Mnemonic to remember Aminoglycoside toxicities: "AMINO"**
*   **A** - **A**cute tubular necrosis (reversible nephrotoxicity)
*   **M** - **M**uscle paralysis (exacerbates [[myasthenia gravis]])
*   **I** - **I**nfant teratogenicity (contraindicated in pregnancy)
*   **N** - **N**ephrotoxicity
*   **O** - **O**totoxicity (irreversible hearing loss and vestibular damage)

1.  **Nephrotoxicity:** Manifests as [[Acute kidney Injury|acute tubular necrosis]]. It is typically reversible upon discontinuation of the drug. Risk increases with prolonged therapy, advanced age, or concurrent use of other nephrotoxic drugs (e.g., [[loop diuretics]], vancomycin).
2.  **[[Ototoxicity]]:** Can manifest as vestibular damage (vertigo, ataxia, loss of balance) or cochlear damage (tinnitus, high-frequency hearing loss). Unlike nephrotoxicity, ototoxicity is often irreversible.
3.  **Neuromuscular Blockade:** Rare but potentially fatal complication. Aminoglycosides can inhibit pre-synaptic [[acetylcholine]] release and block postsynaptic receptor sites. It can cause respiratory paralysis, particularly in patients with myasthenia gravis or those receiving concurrent neuromuscular blocking agents.

#### Mechanisms of Resistance
Bacteria develop resistance to aminoglycosides through three primary mechanisms:
1.  **Aminoglycoside-modifying enzymes:** The most common mechanism. Plasmid-encoded enzymes (acetylases, adenylases, and phosphorylases) chemically modify the drug molecule, preventing it from binding to the ribosome. 
2.  **Target Modification:** Point mutations in the ribosomal proteins or the 16S rRNA alter the binding site on the 30S ribosomal subunit. 
3.  **Decreased Accumulation:** Downregulation of porin channels or alterations in the oxygen-dependent active transport system prevent the drug from reaching effective intracellular concentrations.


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
