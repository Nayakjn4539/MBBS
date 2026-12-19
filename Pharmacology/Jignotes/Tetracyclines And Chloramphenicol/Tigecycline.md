---
status: pending
tags: []
subject: Pharmacology
topic: Tetracyclines And Chloramphenicol
up: 976
---
# Tigecycline

**Tigecycline** is a first-in-class glycylcycline antibiotic, which is a synthetic, third-generation derivative of the tetracycline class (specifically derived from [[minocycline]]). It was developed specifically to overcome classical tetracycline-resistance mechanisms, such as efflux pumps and ribosomal protection proteins.

#### Mechanism of Action
Like other tetracyclines, tigecycline acts as a protein synthesis inhibitor.
*   It reversibly binds to the **30S ribosomal subunit** of the bacterial ribosome.
*   This binding blocks the entry of aminoacyl-tRNA into the acceptor site (A-site) of the ribosome complex.
*   This prevents the elongation of peptide chains, thereby inhibiting bacterial translation.
*   It is generally **bacteriostatic**, though it can exhibit bactericidal activity against specific isolates (e.g., *S. pneumoniae*).

> [!warning] Diagram Alert
> mechanism of action of tigecycline binding to the 30S ribosomal subunit and blocking aminoacyl-tRNA

#### Antimicrobial Spectrum
Tigecycline possesses an ultra-broad spectrum of activity, making it a valuable agent for multidrug-resistant (MDR) infections.

*   **Gram-positive bacteria:** Highly active against methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]), vancomycin-resistant enterococci (VRE), and penicillin-resistant *Streptococcus pneumoniae*.
*   **Gram-negative bacteria:** Active against most Enterobacteriaceae, including extended-spectrum beta-lactamase (ESBL) producers and [[Gram Negative Bacilli infections#Acinetobacter baumannii|Acinetobacter baumannii]].
*   **Anaerobic bacteria:** Excellent coverage, including *Bacteroides fragilis*.
*   **Atypical Pathogens:** Active against [[Mycoplasma Pneumoniae|Mycoplasma]], [[Chlamydia Trachomatis|Chlamydia]], and rapidly growing mycobacteria.

**Notable Gaps in Coverage (The "3 Ps"):**
Tigecycline lacks clinically useful activity against:
1.  *[[Pseudomonas aeruginosa]]*
2.  *Proteus* species
3.  *Providencia* species

#### Pharmacokinetics and Administration
| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Route of Administration** | Intravenous administration (IV) only. |
| **Volume of Distribution (Vd)** | Extremely high. The drug rapidly leaves the bloodstream and distributes extensively into tissues. |
| **Serum & Urine Levels** | Due to its high Vd, it achieves **very low concentrations in the blood and urine**. |
| **Metabolism & Excretion** | Primarily eliminated unchanged via biliary excretion and feces; only a small fraction is cleared by the kidneys. |
| **Dose Adjustments** | No adjustment is needed in renal impairment. Dose reduction is required in severe hepatic impairment. |

#### Clinical Indications
Due to its unique pharmacokinetic profile and broad spectrum, tigecycline is reserved as a last-line drug for specific complicated infections:
*   Complicated skin and soft tissue infections (cSSTI).
*   Complicated intra-abdominal infections (cIAI).
*   Community-acquired pneumonia (CAP).

***Crucial Clinical Restriction:*** 
Because tigecycline does not concentrate well in the serum or the urinary tract, it is **CONTRAINDICATED** for the treatment of bacteremia (bloodstream infections) and [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTIs).

#### Adverse Effects & Warnings
*   **Gastrointestinal Distress:** Nausea and vomiting are the most common side effects (often severe enough to require antiemetic therapy or discontinuation).
*   **Black Box Warning:** The FDA issued a warning for an **increased all-cause mortality** risk when tigecycline is used for severe infections (especially ventilator-associated pneumonia and bacteremia) compared to other antibiotics. It must be reserved for situations where alternative treatments are not suitable.
*   **Class Effects of Tetracyclines:** Though less common, it carries the potential for typical tetracycline side effects, including:
    *   Incorporation into calcifying tissues (avoid in pregnancy and children <8 years due to tooth discoloration and bone growth inhibition).
    *   Photosensitivity.
    *   Hepatotoxicity and [[Acute Pancreatitis|pancreatitis]].

#### Mnemonics

To remember the key features of Tigecycline, use the **TIGER** mnemonic:
*   **T**hirty S subunit (binds to the 30S ribosomal subunit).
*   **I**V administration only.
*   **G**lycylcycline class (derivative of minocycline).
*   **E**fflux pump resistant (overcomes classical tetracycline resistance).
*   **R**eserved for last-line therapy (due to increased mortality risk; do not use in blood/urine infections).

To remember the major organisms that are **inherently resistant** to Tigecycline, remember the **3 Ps**:
*   *Pseudomonas*
*   *Proteus*
*   *Providencia*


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
