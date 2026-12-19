---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 925
---

# Fluroquinolones

### General Pharmacology and Properties
[[Fluroquinolones|Fluoroquinolones]] are synthetic, broad-spectrum antimicrobial agents characterized by excellent bactericidal activity. 
*   **Killing Kinetics:** They exhibit concentration-dependent killing (the rate and extent of killing increase with higher drug concentrations). 
*   **Postantibiotic Effect:** They possess a long postantibiotic effect (PAE), which represents persistent suppression of microbial growth even after the antibiotic levels fall below the minimum inhibitory concentration (MIC), allowing for once-daily dosing regimens for certain infections.

### Mechanism of Action
Fluoroquinolones exert their bactericidal effects by targeting and inhibiting two key bacterial enzymes essential for [[DNA replication]] and transcription:
1.  **DNA gyrase (Topoisomerase II):** This is the primary target in most gram-negative bacteria. It introduces negative supercoils into bacterial DNA to relieve the excessive positive supercoiling that occurs as the DNA strands separate during replication. 
2.  **Topoisomerase IV:** This is the primary target in many gram-positive bacteria. This enzyme separates (decatenates) interlinked daughter DNA molecules after replication.

The drug forms a drug-metal complex that blocks these enzymes, halting DNA synthesis and inducing rapid bacterial cell death.

> [!warning] Diagram Alert
> mechanism of action of fluoroquinolones on DNA gyrase and topoisomerase IV during bacterial DNA replication

### Classification and Antimicrobial Spectrum
Based on structural modifications that improve topoisomerase inhibitory activity and bacterial cell wall penetration, fluoroquinolones are classified into four generations.

| Generation | Key Drugs | Antimicrobial Spectrum & Clinical Notes |
| :--- | :--- | :--- |
| **First Generation** | Nalidixic acid | Narrow-spectrum agents active against aerobic [[Bacterial Classification#Gram-Negative Bacilli\|gram-negative bacilli]], mostly *Enterobacteriaceae*. |
| **Second Generation** | [[Ciprofloxacin]], [[Norfloxacin]], [[Ofloxacin]] | Broadened coverage including *Enterobacteriaceae*, *[[Pseudomonas aeruginosa]]*, *[[Haemophilus influenzae]]*, *Neisseria* spp., and atypical organisms (*[[Chlamydia Trachomatis\|Chlamydia]]*, *[[Legionella]]*). Good intracellular penetration. |
| **Third Generation** | [[Levofloxacin]] | Maintains 2nd generation spectrum but with improved activity against *Streptococcus spp.* (including *Streptococcus pneumoniae*), methicillin-susceptible Staphylococcus aureus (MSSA), and *Mycobacterium spp.*. Has maximum oral bioavailability. |
| **Fourth Generation** | [[Moxifloxacin]], [[Gemifloxacin]], Delafloxacin | Enhanced gram-positive activity. Covers anaerobes like *Bacteroides fragilis* and *Prevotella spp.*. Delafloxacin specifically covers *methicillin-resistant Staphylococcus aureus* (MRSA), *Enterococcus faecalis*, and *Pseudomonas aeruginosa*. |

### Pharmacokinetics (ADME)
*   **Absorption:** They are generally well absorbed following oral administration. Levofloxacin exhibits maximum oral bioavailability. Absorption is significantly impaired by aluminum antacids and magnesium antacids.
*   **Distribution:** They achieve excellent tissue penetration, concentrating highly in the [[kidney]], prostate, [[lung]], and within phagocytes. Most do not cross the Blood-Brain Barrier, with the exception of ofloxacin.
*   **Metabolism & Excretion:** Elimination is partly via hepatic metabolism and partly via renal excretion. Moxifloxacin specifically has maximum hepatic excretion. 

### Therapeutic Uses
Fluoroquinolones are frequently used for definitive therapy or in patients who cannot tolerate beta-lactam antibiotics.
*   **Respiratory Tract Infections:** Levofloxacin, moxifloxacin, and gemifloxacin are termed "respiratory fluoroquinolones" because of their excellent activity against *Streptococcus pneumoniae* and atypical pathogens (*[[Mycoplasma Pneumoniae|Mycoplasma]]*, *Legionella*).
*   **Gastrointestinal Infections:** Used for traveler's diarrhea and infections caused by *[[Shigella]]*, *[[Enteric Fever|Salmonella]]*, *[[Escherichia coli]]*, and *Campylobacter*. Ciprofloxacin is the drug of choice for treating a typhoid carrier.
*   **Urinary Tract Infections (UTIs):** Highly effective due to renal concentration, particularly for [[pyelonephritis]] (e.g., ciprofloxacin). Note: moxifloxacin is generally not used for UTIs due to hepatic excretion.
*   **Mycobacterial Infections:** Used as second-line treatment for multidrug-resistant tuberculosis (MDR-TB) and other atypical mycobacterial infections. 

### Adverse Effects
Fluoroquinolones carry boxed warnings and should be used with caution. The major side effects can be easily remembered using a mnemonic.

**Mnemonic: PQRST**
*   **P** - **Photosensitivity**: Risk of severe sunburn-like reactions.
*   **Q** - **QT prolongation**: Can cause electrocardiographic QT interval prolongation, maximum risk seen with moxifloxacin.
*   **R** - **Rash**: Reversible skin reactions and hypersensitivity.
*   **S** - **[[Seizures]]**: Central nervous system symptoms including headache, dizziness, and convulsions (especially if given with NSAIDs).
*   **T** - **Tendonitis** & **Tendon rupture**: High risk of tendon inflammation and rupture.

*Additional adverse effects:* In hospitals, their broad-spectrum use increases the risk of *Clostridium difficile infection*. They are also associated with arthropathy in young individuals.

### Drug Interactions
*   **Theophylline toxicity:** Ciprofloxacin and norfloxacin inhibit the hepatic cytochrome P450 system, decreasing the clearance of theophylline and leading to dangerous toxicity in asthmatic patients.
*   **Decreased Absorption:** Coadministration with polyvalent cations (e.g., antacids, iron supplements) significantly impairs the gastrointestinal absorption of fluoroquinolones.

### Mechanisms of Resistance
Resistance to fluoroquinolones has been increasing worldwide. Common mechanisms include:
*   **Target Modification:** Chromosomal mutations in the genes encoding DNA gyrase or topoisomerase IV, reducing the binding affinity of the drug.
*   **Decreased Accumulation:** Downregulation of porins limits drug entry into the bacterial cell.
*   **Active Efflux:** Overexpression of efflux pumps that actively remove the antibiotic from the intracellular space.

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
