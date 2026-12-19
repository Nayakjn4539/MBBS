---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 945
---

# Ampicillin

Ampicillin is a semisynthetic, extended-spectrum penicillin belonging to the aminopenicillin class of beta-lactam antibiotics. It is created by chemically attaching specific R groups to the 6-aminopenicillanic acid nucleus, which significantly broadens its antimicrobial coverage against gram-negative bacteria. 

#### Mechanism of Action
*   Like all beta-lactam antibiotics, ampicillin is a bactericidal agent.
*   It exerts its pharmacological effect by binding to specific penicillin-binding proteins (PBPs) and disrupting the synthesis of the bacterial peptidoglycan cell wall.
*   This disruption of bacterial cell wall synthesis causes the loss of cell wall integrity, leading to bacterial cell lysis and death.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of beta-lactam antibiotics disrupting bacterial cell wall synthesis via binding to penicillin-binding proteins

#### Antimicrobial Spectrum
Ampicillin expands upon the spectrum of natural penicillins to include several gram-negative bacilli, while maintaining good gram-positive coverage.

**Gram-Positive Organisms:**
*   **[[Listeria monocytogenes]]:** Ampicillin is the drug of choice for this gram-positive bacillus.
*   **Enterococcus faecalis** and other susceptible Enterococcus species.

**Gram-Negative Organisms:**
*   *[[Haemophilus influenzae]]*
*   *[[Escherichia coli]]*
*   *Proteus mirabilis*
*   *[[Enteric Fever|Salmonella typhi]]*
*   *[[Shigella]]* species

> **Mnemonic:** Remember the extended gram-negative and specific gram-positive spectrum of Ampicillin with **"HELPSS"**
> **H**aemophilus influenzae
> **E**scherichia coli
> **L**isteria monocytogenes
> **P**roteus mirabilis
> **S**almonella
> **S**higella

#### Pharmacokinetics
*   **Absorption:** Ampicillin is incompletely absorbed after oral administration. Because of this, a related aminopenicillin, [[amoxicillin]], is often preferred for oral therapy as it is better absorbed and not significantly impaired by food.
*   **Distribution:** It is widely distributed in tissues and body fluids. It crosses the Blood-Brain Barrier to achieve adequate concentrations in the cerebrospinal fluid only when the meninges are inflamed, making it useful in meningitis.
*   **Excretion:** It is primarily excreted unchanged by the kidneys.

#### Clinical Indications
*   **Bacterial Meningitis:** It is highly effective against Listeria monocytogenes. For the empiric treatment of suspected bacterial meningitis in high-risk patients (e.g., the immunocompromised), it is combined with [[vancomycin]] and a third-generation cephalosporin.
*   **[[Infective Endocarditis]] / Enterococcal Bloodstream Infections:** High doses of intravenous ampicillin (e.g., 2 g every 4-6 hours) represent the drug of choice for serious Enterococcus faecalis infections. It is usually combined with [[gentamicin]] or ceftriaxone to achieve a synergistic bactericidal effect.
*   **Respiratory Tract Infections:** It constitutes effective therapy for susceptible strains causing sinusitis, [[otitis media]], epiglottitis, and acute exacerbations of [[chronic bronchitis]].
*   **Urinary Tract Infections (UTIs):** It is useful for treating UTIs, including *E. coli* [[pyelonephritis]] (often in combination with gentamicin), although the high prevalence of resistance among *E. coli* makes its use as an empiric single agent challenging.
*   **[[Shigellosis]]:** It is highly effective for Shigella infections of the gastrointestinal tract, a clinical scenario where amoxicillin is not very effective.

#### Resistance and Combinations
*   **Beta-Lactamase Susceptibility:** Ampicillin is readily hydrolyzed and inactivated by beta-lactamase enzymes produced by many gram-positive and gram-negative bacteria. Resistance in the form of plasmid-mediated penicillinases is a major clinical problem.
*   **Combination Therapy:** To overcome this mechanism of bacterial resistance, ampicillin is frequently co-formulated with a beta-lactamase inhibitor, such as [[sulbactam]] (yielding ampicillin/sulbactam).
*   This specific combination extends its antimicrobial spectrum to cover beta-lactamase producing organisms such as methicillin-sensitive Staphylococcus aureus (MSSA), *H. influenzae*, and *Bacteroides fragilis*.

#### Adverse Effects

| Adverse Effect | Description |
| :--- | :--- |
| **[[Hypersensitivity#Hypersensitivity Reactions\|Hypersensitivity Reactions]]** | Like all penicillins, it can cause severe drug allergy ranging from a maculopapular rash to life-threatening [[anaphylaxis]] (presenting with [[urticaria]], severe hypotension, and bronchospasm). |
| **Gastrointestinal Upset** | [[Acute Diarrhoeal Diseases\|Diarrhea]] is a frequent, nonspecific reaction of antibiotic therapy and is particularly common with ampicillin. It causes diarrhea more frequently than amoxicillin because a larger portion of the unabsorbed drug remains in the gastrointestinal tract to alter the normal bacterial flora. |
| **Superinfections** | The use of ampicillin is heavily associated with the overgrowth of [[Clostridium difficile]] in the gut, leading to severe pseudomembranous enterocolitis. |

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
