---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 987
---

# Clarithromycin

### Mechanism of Action
Clarithromycin is a semi-synthetic macrolide antibiotic. It exerts its antimicrobial effect by binding reversibly to the 50S ribosomal subunit of susceptible bacteria, which blocks the translocation step of peptides and thereby inhibits bacterial protein synthesis. It exhibits primarily bacteriostatic activity but can be bactericidal against certain organisms depending on the dose.

> [!warning] Diagram Alert
> Illustration of the 50S and 30S bacterial ribosomal subunits showing Clarithromycin binding to the 50S subunit and blocking the A-site to P-site translocation of the nascent peptide chain

### Pharmacokinetics
The pharmacokinetic profile of clarithromycin makes it suitable for twice-daily dosing compared to the older macrolide, [[erythromycin]]. 

| Parameter | Characteristic |
| :--- | :--- |
| **Oral Absorption** | Well absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. |
| **Half-life** | Approximately 3.5 hours. |
| **Metabolism** | Undergoes extensive hepatic first-pass metabolism to form an active metabolite, 14-hydroxyclarithromycin, which works synergistically with the parent drug. |
| **Excretion** | 30–50% is excreted in the urine, requiring dosage adjustments in severe renal impairment. |

### Antimicrobial Spectrum & Clinical Uses
Clarithromycin has a broad spectrum of activity covering gram-positive cocci, some gram-negative bacilli, and atypical pathogens.

*   **Respiratory Tract Infections**: Used for upper and lower respiratory tract infections, including [[atypical pneumonia]] (e.g., caused by [[Mycoplasma pneumoniae]] or Chlamydia pneumoniae), sinusitis, [[otitis media]], and whooping cough.
*   **[[Peptic Ulcer Disease]]**: A cornerstone in the triple-drug regimen for the eradication of [[Helicobacter pylori]]. It is typically combined with a proton pump inhibitor (e.g., [[Lansoprazole]] or [[Omeprazole]]) and [[Amoxicillin]] for 1 to 2 weeks.
*   **Mycobacterium avium complex (MAC)**: A first-line drug in combination regimens for both prophylaxis and treatment of MAC infections in patients with [[HIV  AIDS|HIV/AIDS]].
*   **Nontuberculous mycobacteria (NTM)**: Highly active against rapid growers like Mycobacterium fortuitum, Mycobacterium chelonae, and Mycobacterium abscessus.
*   **[[Leprosy]]**: Utilized as a second-line drug in multidrug therapy regimens.
*   **Skin and soft-tissue infections**: Effective against infections caused by [[Streptococcus pyogenes]] and susceptible strains of [[Staphylococcus aureus]].

### Dosage
*   **Standard Adult Dose**: 250 mg BD (twice daily) for 7 days.
*   **Severe Infections**: 500 mg BD for up to 14 days.

### Adverse Effects
Clarithromycin is generally well tolerated, but specific adverse effects must be monitored:
*   **Gastrointestinal disturbance**: Nausea, vomiting, diarrhea, and abdominal pain are the most common side effects.
*   **QTc prolongation**: Macrolides delay ventricular repolarization, which can predispose patients to life-threatening arrhythmias like torsades de pointes.
*   **Hepatotoxicity**: Can present as cholestatic jaundice or elevated liver enzymes.
*   **[[Ototoxicity]]**: Transient [[hearing loss]] or [[tinnitus]] can occur, particularly with high doses.

> **Mnemonic for Macrolide Toxicity:**
> **MACRO**
> **M**otility issues (GI distress)
> **A**rrhythmias (QTc prolongation)
> **C**holestatic jaundice
> **R**ash
> **O**totoxicity

### Significant Drug Interactions
Clarithromycin is a potent inhibitor of both the CYP3A4 enzyme and the P-glycoprotein efflux pump (P-gp/MDR-1). Co-administration with drugs metabolized by these pathways drastically increases their plasma concentrations and risk of toxicity.

| Co-administered Drug | Mechanism of Interaction | Clinical Consequence |
| :--- | :--- | :--- |
| **[[HMG-CoA Reductase Inhibitors\|Statins]]** (e.g., [[Simvastatin]], [[Atorvastatin]]) | Inhibition of CYP3A4 and OATP1B1 transporter | Severe statin toxicity, leading to [[Muscular Dystrophy\|myopathy]] and [[rhabdomyolysis]]. |
| **[[Digoxin]]** | Inhibition of P-glycoprotein in the gut and kidney | Increased absorption and decreased clearance, leading to life-threatening digoxin toxicity (arrhythmias). |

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
