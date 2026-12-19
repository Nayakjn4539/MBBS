---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 979
---

# Amikacin

### Overview and Chemistry

Amikacin is a semisynthetic derivative of [[kanamycin]]. It belongs to the class of aminoglycoside antibiotics, which are highly polar, polycationic structures that require parenteral administration for systemic effects. Among all aminoglycosides, it possesses the widest antimicrobial spectrum and is notable for its resistance to bacterial enzymatic degradation.

### Mechanism of Action

- **Target:** Binds irreversibly to the 30S ribosomal subunit of the bacterial ribosome.
- **Action:** Interferes with the initiation of protein synthesis, blocks the translation of mRNA, and induces misreading of the genetic code, leading to the production of abnormal, nonfunctional proteins.
- **Bactericidal Profile:** Exhibits **concentration-dependent killing** (efficacy is correlated with the ratio of peak concentration to the minimum inhibitory concentration).
- **Postantibiotic Effect (PAE):** Demonstrates a prolonged postantibiotic effect, suppressing bacterial growth even after serum drug levels fall below the minimum inhibitory concentration.

> [!warning] Diagram Alert
> mechanism of action of aminoglycosides targeting the 30s ribosomal subunit and halting protein synthesis

### Antimicrobial Spectrum and Resistance

Amikacin boasts the broadest spectrum of activity among aminoglycosides.

- **Gram-Negative Bacteria:** Highly active against aerobic [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]] (e.g., _[[Escherichia coli]]*, *Klebsiella pneumoniae_, _Enterobacter*, *[[Acinetobacter Infections|Acinetobacter]]_). Relatively higher doses are required to treat \*[[Pseudomonas aeruginosa]]_ and _Proteus\* species.
- **Gram-Positive Bacteria:** Active against _[[Staphylococcus aureus]]_, but requires relatively higher doses.
- **Mycobacteria:** Highly effective against _[[Mycobacterium tuberculosis]]_ and nontuberculous mycobacteria (NTM) such as \*Mycobacterium avium complex_ (MAC) and _Mycobacterium abscessus\*.
- **Resistance Mechanism:** Its outstanding clinical feature is its resistance to bacterial aminoglycoside-modifying enzymes (acetylases, adenylases, phosphorylases) that typically inactivate other agents like [[gentamicin]] and [[tobramycin]].

### Pharmacokinetics and Dosing

- **Absorption:** Poly-cationic structure prevents adequate gastrointestinal absorption (<1%). Must be administered via intramuscular injection or intravenous infusion.
- **Distribution:** Does not cross the Blood-Brain Barrier effectively; poor penetration into [[cerebrospinal fluid]]. High concentrations are achieved in the renal cortex and inner ear fluid.
- **Elimination:** Excreted almost entirely unchanged by [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] in the kidneys. The half-life is 2-3 hours but is significantly prolonged in patients with renal impairment.
- **Dosing Strategy:**
  - **Standard dosing:** 15 mg/kg/day in 1–3 divided doses (7.5 mg/kg/day for uncomplicated [[Treatment of Urinary Tract Infections|urinary tract infections]]).
  - **High-dose, extended-interval dosing (Once-daily dosing):** 15 to 25 mg/kg given once daily. This strategy maximizes concentration-dependent bacterial killing while reducing accumulation-related toxicities in the kidneys and ears by allowing a longer drug-free interval.

### Clinical Indications

- **Nosocomial Infections:** Used as a reserve drug for empirical treatment of severe hospital-acquired infections caused by multidrug-resistant gram-negative bacteria, especially when resistance to gentamicin and tobramycin is high.
- **Mycobacterial Infections:**
  - Component of second-line therapy for multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]).
  - Used for severe or hard-to-treat nontuberculous mycobacteria infections (e.g., disseminated MAC or _M. abscessus_).
- **Synergistic Use:** Often combined with beta-lactam antibiotics for severe infections to enhance bacterial cell wall penetration and broaden coverage.

### Adverse Effects and Toxicity

All aminoglycosides share a narrow therapeutic index, necessitating strict monitoring.

1.  **[[Ototoxicity]]:**
    - Amikacin primarily causes **auditory toxicity** (sensorineural hearing loss), which is often irreversible.
    - It produces the maximum auditory toxicity among all aminoglycosides, whereas agents like [[streptomycin]] are more vestibulotoxic.
2.  **Nephrotoxicity:**
    - Causes dose- and duration-dependent damage to the proximal renal tubules.
    - Usually reversible upon discontinuation, but requires creatinine clearance monitoring and dose adjustments.
3.  **Neuromuscular Blockade:**
    - Inhibits prejunctional release of [[acetylcholine]] and reduces postsynaptic sensitivity.
    - Can lead to respiratory paralysis, particularly when co-administered with neuromuscular blocking agents (e.g., during anesthesia) or in patients with [[myasthenia gravis]]. Reversed by intravenous calcium salts or neostigmine.

### Comparison of Major Aminoglycoside Toxicities

| Drug                 | Primary Ototoxicity Focus | Notable Clinical Pearls                                                              |
| :------------------- | :------------------------ | :----------------------------------------------------------------------------------- |
| **Amikacin**     | Auditory (Maximum)        | Broadest spectrum; resistant to modifying enzymes; active against Mycobacteria.      |
| **Gentamicin**   | Vestibular                | First-line for many gram-negative infections and synergistic endocarditis treatment. |
| **Streptomycin** | Vestibular                | First-line agent primarily reserved for Tuberculosis, Plague, and Tularemia.         |
| **[[Neomycin]]**     | Auditory (Highly toxic)   | Too toxic for systemic use; limited to topical application or bowel sterilization.   |

### Mnemonics

**AMIKACIN** features:

- **A** - **A**uditory toxicity (highest risk among aminoglycosides)
- **M** - **M**ycobacterium (covers MDR-TB and MAC)
- **I** - **I**ntravenous or **I**ntramuscular only (poor oral absorption)
- **K** - **K**anamycin derivative
- **A** - **A**void in pregnancy (teratogenic deafness risk)
- **C** - **C**oncentration-dependent killing
- **I** - **I**nsusceptible to bacterial modifying enzymes
- **N** - **N**ephrotoxicity

---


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
