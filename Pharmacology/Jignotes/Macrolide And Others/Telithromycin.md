---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 989
---

# Telithromycin 

**Telithromycin** is the first approved antimicrobial agent in the ketolide class. It is a semisynthetic derivative and congener of the macrolide antibiotic [[erythromycin]], designed specifically to overcome macrolide resistance in respiratory pathogens.

### Mechanism of Action
Telithromycin functions as a protein synthesis inhibitor by targeting the bacterial ribosome. 
*   **Binding Site:** Binds irreversibly to a specific site on the 50S ribosomal subunit. This binding site is identical to or very close to the binding sites for [[clindamycin]] and [[chloramphenicol]].
*   **Action:** It primarily inhibits the translocation step of protein synthesis and may also interfere with transpeptidation.
*   **Effect:** It is generally bacteriostatic, though it can exhibit bactericidal activity at higher concentrations.

> [!warning] Diagram Alert
> Flowchart illustrating Telithromycin entering the bacterial cell, irreversibly binding to the 50S ribosomal subunit, and physically blocking the translocation step of nascent peptide chains during protein synthesis

### Antimicrobial Spectrum
While its spectrum is largely similar to erythromycin, its major structural modifications provide enhanced activity against clinically significant resistant strains.
*   **Gram-Positive Aerobes:** Highly active against penicillin-resistant Streptococcus pneumoniae and erythromycin-resistant Streptococcus pneumoniae.
*   **Anaerobes:** Demonstrates activity against Bacteroides fragilis.
*   **Others:** Active against some species of nontuberculous mycobacteria.

### Pharmacokinetics (ADME)
Telithromycin features favorable properties that allow for once-daily dosing, but requires attention to liver function.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Administered via the oral route with a bioavailability of ~60%. |
| **Distribution** | Exhibits excellent tissue penetration, reaching high concentrations in pulmonary tissues. |
| **Metabolism** | Undergoes hepatic metabolism and is converted into an active metabolite. |
| **Elimination Half-life (t½)** | Approximately 10 to 12 hours, allowing for once-daily (OD) dosing. |
| **Excretion** | Eliminated through both the biliary system (bile) and the renal system, with about 13% of the dose excreted unchanged in the urine. |

### Clinical Indications
Due to significant safety concerns, the clinical use of Telithromycin is strictly limited. It is primarily restricted to the treatment of the following respiratory conditions when caused by multi-drug resistant streptococci (like resistant *S. pneumoniae*):
*   Community-acquired pneumonia (CAP).
*   Acute bacterial sinusitis.
*   Acute exacerbations of [[chronic bronchitis]].

### Dosage and Administration
*   **Standard Dose:** 800 mg orally once daily (OD).
*   **Duration:** Therapy should be strictly limited and must not exceed 7 to 10 days to minimize the risk of severe toxicity.

### Adverse Effects and Toxicity
Telithromycin carries a higher risk profile compared to standard macrolides.
*   **Hepatotoxicity:** Reports of serious, potentially fatal hepatitis and liver failure are the primary reasons for its highly restricted clinical use.
*   **Cardiac Toxicity:** Has the potential to cause QTc interval prolongation, predisposing patients to fatal [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
*   **Gastrointestinal Effects:** Abdominal pain, nausea, and [[diarrhoea]] are commonly reported.
*   **Neurological/Sensory:** Can cause notable taste disturbance (dysgeusia).

### Drug Interactions
*   **[[Cytochrome P450]] Inhibition:** Telithromycin is a strong CYP3A4 inhibitor. Its drug interaction profile is very similar to erythromycin, meaning it can dangerously elevate the plasma levels of co-administered drugs metabolized by this pathway.
*   **Contraindications:** It must never be co-administered with other drugs that prolong the QTc interval due to the additive risk of torsades de pointes.

### Mnemonic for Telithromycin
Remember **TELITHRO** to recall its most critical exam points:
*   **T** - **T**ranslocation inhibition on the 50S subunit.
*   **E** - **E**rythromycin derivative (First ketolide).
*   **L** - **L**iver toxicity (Serious hepatitis restricts use).
*   **I** - **I**nhibits CYP3A4.
*   **T** - **T**aste disturbances.
*   **H** - **H**eavy hitter for resistant *Streptococcus pneumoniae*.
*   **R** - **R**espiratory tract infections only (community-acquired pneumonia, bronchitis).
*   **O** - **O**D dosing (Once Daily, 800 mg for 7-10 days) & **O**t/QTc prolongation.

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
