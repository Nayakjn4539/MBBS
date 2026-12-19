---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 944
---

# Aminopenicillins

### Overview of Aminopenicillins
Aminopenicillins (also known as extended-spectrum penicillins) are created by chemically attaching different R groups to the 6-aminopenicillanic acid nucleus. This structural modification allows them to retain the core mechanism of all beta-lactam antibiotics while significantly expanding their antimicrobial spectrum against gram-negative organisms.

### Antimicrobial Spectrum
The addition of specific R groups extends the activity of aminopenicillins beyond the spectrum of standard penicillin G.
*   **Gram-Negative Coverage**: Active against [[Haemophilus influenzae]], [[Escherichia coli]], Proteus mirabilis, and [[Enteric Fever|Salmonella typhi]].
*   **Gram-Positive Coverage**: Retains excellent activity against [[Streptococcus pyogenes]] and many strains of Streptococcus pneumoniae. They are also highly effective against the gram-positive bacillus [[Listeria monocytogenes]] and susceptible enterococcal species (such as Enterococcus faecalis).

**Mnemonic to remember the extended spectrum:** **HELP**
*   **H** - Haemophilus influenzae
*   **E** - Escherichia coli / Enterococci
*   **L** - Listeria monocytogenes
*   **P** - Proteus mirabilis

### Resistance and Co-formulations
*   Aminopenicillins are highly susceptible to hydrolysis by bacterial beta-lactamases (also known as penicillinases).
*   Resistance mediated by plasmid-mediated penicillinases is a major clinical problem that limits the use of standalone aminopenicillins against many gram-negative organisms. For instance, methicillin-sensitive Staphylococcus aureus ([[Staphylococcal infections|MSSA]]) is inherently resistant to these drugs without an inhibitor.
*   To overcome enzymatic degradation, they are frequently co-formulated with [[beta-lactamase inhibitors]]:
    *   **[[Amoxicillin]]** + **[[Clavulanic acid]]** (Predominantly an oral formulation).
    *   **[[Ampicillin]]** + **[[Sulbactam]]** (Predominantly an intravenous formulation).
*   These co-formulations restore and expand activity against beta-lactamase-producing pathogens, such as Moraxella. The pharmacokinetic properties of the coformulated agents remain broadly similar to those of the single-agent formulations.

### Comparison: Amoxicillin vs. Ampicillin
Amoxicillin is generally preferred over ampicillin for oral use due to its superior pharmacokinetic properties. 

| Feature | Amoxicillin | Ampicillin |
| :--- | :--- | :--- |
| **Oral Absorption** | Better absorbed orally. | Poorly absorbed orally. |
| **Food Interaction** | Food does not interfere with its absorption. | Absorption is affected by food intake. |
| **Protein Binding** | Less protein-bound. | More protein-bound. |
| **Dosing Frequency** | Longer-acting; typically attains high blood levels and is dosed thrice daily (TDS). | Shorter-acting; requires more frequent dosing intervals. |
| **Gastrointestinal Effects** | [[Acute Diarrhoeal Diseases\|Diarrhea]] is rare because the drug is well absorbed in the upper GI tract. | Higher incidence of non-specific diarrhea. |
| **Efficacy against Shigella** | Not very effective for [[shigellosis]]. | More effective for the treatment of shigellosis. |

> [!warning] Diagram Alert
> Flowchart comparing the clinical utility, oral bioavailability, and tissue distribution of Amoxicillin versus Ampicillin in treating common bacterial infections

### Therapeutic Indications
*   **Respiratory Tract Infections**: Used for [[acute otitis media]] (amoxicillin is often dosed high empirically in children at 80 to 90 mg/kg per day), sinusitis, epiglottitis, acute exacerbations of [[chronic bronchitis]], and community-acquired pneumonia. Amoxicillin is the most active oral beta-lactam against both penicillin-susceptible and penicillin-nonsusceptible Streptococcus pneumoniae. It serves as a viable alternative to penicillin for bacterial pharyngitis.
*   **[[Acute Bacterial Meningitis|Meningitis]]**: High-dose ampicillin has excellent activity against Listeria monocytogenes and is the drug of choice for treating meningitis caused by this organism, which frequently targets immunocompromised individuals. For empiric therapy of suspected bacterial meningitis in at-risk patients, it is commonly combined with [[vancomycin]] and a third-generation cephalosporin.
*   **[[Infective Endocarditis|Endocarditis]] & Bloodstream Infections**:
    *   High-dose IV ampicillin (2 g IV every 4–6 h) is the primary treatment for serious [[enterococcal infections]], including infective endocarditis.
    *   Because aminopenicillins may not always be bactericidal against enterococci on their own, they are often combined synergistically with an aminoglycoside like [[gentamicin]] or a cephalosporin like ceftriaxone (the latter provides similar therapeutic effects with less toxicity).
    *   Amoxicillin is the most commonly employed agent by dentists for the prophylaxis of bacterial endocarditis in high-risk patients.
*   **Urinary Tract Infections** (UTIs): Effective as a single agent for enterococcal urinary tract infections. Ampicillin combined with gentamicin is useful in treating Escherichia coli [[pyelonephritis]]. Empiric use for UTIs is challenging due to a high prevalence of resistance among E. coli and Klebsiella, making the use of amoxicillin/clavulanate more favorable for broader coverage.
*   **Gastrointestinal Infections**: Amoxicillin is a key component in multiple triple-drug regimens for the eradication of [[Helicobacter pylori]]. It is also indicated for Salmonella gastroenteritis.

### Adverse Effects
*   **Gastrointestinal distress**: Diarrhea is a frequent nonspecific reaction to antibiotic therapy and is highly common with ampicillin, though less so with amoxicillin.
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]**: Itching and maculopapular rash are commonly reported dermatological reactions in patients receiving penicillins, though they are usually not life-threatening.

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
