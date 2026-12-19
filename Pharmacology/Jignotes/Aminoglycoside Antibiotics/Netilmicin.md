---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 984
---

# Netilmicin

## Classification and Overview
*   Netilmicin is a broad-spectrum, bactericidal systemic aminoglycoside antibiotic.
*   Like other [[aminoglycosides]], it is primarily utilized for the treatment of severe infections caused by aerobic gram-negative bacteria. 

## Mechanism of Action
*   Inhibits bacterial protein synthesis by binding irreversibly to the 30S ribosomal subunit of the bacterial ribosome.
*   It blocks the A-site, which causes misreading of the mRNA transcript and interferes with the translocation of the peptide chain. This leads to the production of abnormal, non-functional proteins, ultimately resulting in bacterial cell death.
*   **Killing Kinetics:** Exhibits concentration-dependent killing (higher plasma concentrations kill bacteria more rapidly and extensively).
*   **Post-antibiotic effect (PAE):** It possesses a significant PAE, meaning bacterial growth continues to be suppressed even after plasma drug levels fall below the minimum inhibitory concentration (MIC).

> [!warning] Diagram Alert
> Mechanism of action of aminoglycosides entering the bacterial cell and binding to the 30S ribosomal subunit to block protein synthesis

## Spectrum of Activity
*   Highly active against serious infections caused by aerobic gram-negative bacilli, including [[Pseudomonas aeruginosa]], [[Escherichia coli]], Klebsiella pneumoniae, and Enterobacter species.
*   **Synergism:** Often combined with beta-lactam antibiotics (which break down the cell wall and facilitate aminoglycoside entry) for a synergistic effect against organisms like Enterococcus faecalis and [[Staphylococcus aureus]].
*   It is generally inactive against anaerobic bacteria because the transport of aminoglycosides across the bacterial cell membrane is an oxygen-dependent active process.

## Pharmacokinetics
*   **Absorption:** Highly polar and poorly lipid-soluble; therefore, it has negligible oral absorption and must be administered via intravenous injection (IV) or intramuscular injection (IM).
*   **Distribution:** Does not readily cross the Blood-Brain Barrier (BBB) and achieves poor concentrations in the [[cerebrospinal fluid]] (CSF) and the eye. It concentrates highly in the renal cortex and the endolymph of the inner ear (which contributes to its specific toxicities).
*   **Excretion:** Eliminated almost entirely unchanged by the kidneys via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]]. 
*   **Dose Adjustment:** Strictly requires dose modification based on creatinine clearance in patients with renal impairment to prevent systemic accumulation and toxicity.

## Adverse Effects
*   **[[Ototoxicity]]:** Can cause irreversible damage to the 8th cranial nerve, affecting both hearing (auditory) and balance (vestibular). *High-Yield Fact:* Among all aminoglycosides, Netilmicin is clinically renowned for having the **minimum ototoxicity** and minimum vestibular toxicity.
*   **Nephrotoxicity:** Causes damage to the proximal convoluted tubules leading to [[Acute kidney Injury|acute tubular necrosis]]. This is usually reversible upon discontinuation of the drug.
*   **Neuromuscular Blockade:** It decreases the presynaptic release of [[acetylcholine]] and blocks postsynaptic receptor sensitivity, causing temporary paralysis. It can severely worsen [[myasthenia gravis]]. 
    *   *Treatment:* Reversible with intravenous calcium gluconate or neostigmine.
*   **Teratogenicity:** Contraindicated during pregnancy as it crosses the placenta and can cause permanent fetal deafness.

### Aminoglycoside Toxicity Mnemonic
> **NNOT** your average antibiotic!
> **N** - Nephrotoxicity
> **N** - Neuromuscular blockade
> **O** - Ototoxicity *(Remember: Netilmicin has the least!)*
> **T** - Teratogenicity

## Clinical Uses
*   Severe [[nosocomial infections]] or [[Sepsis|septicemia]] caused by multi-drug resistant gram-negative bacteria.
*   Empirical therapy for febrile neutropenia (typically combined with an antipseudomonal penicillin or cephalosporin).
*   Complicated [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTIs) where alternative safer antibiotics have failed.

## Comparison Table: Aminoglycoside Toxicities
| Toxicity Type | Maximum Toxicity | Minimum Toxicity |
| :--- | :--- | :--- |
| **Auditory Ototoxicity** | [[Amikacin]] | Netilmicin |
| **Vestibular Ototoxicity** | [[Streptomycin]] | Netilmicin |
| **Nephrotoxicity** | [[Neomycin]] | Streptomycin |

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
