---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 896
---

# Erythromycin

## Classification and Origin
*   **Class:** First-generation member of the Macrolides class of protein synthesis inhibitors.
*   **Source:** A naturally occurring antibiotic obtained from the bacterial strain *Streptomyces erythreus*.

## Mechanism of Action
*   **Target:** Binds irreversibly to a specific site on the 50S ribosomal subunit of the bacterial ribosome.
*   **Action:** Inhibits the translocation step of protein synthesis, preventing the growing peptide chain from moving from the A site to the P site.
*   **Activity Type:** Generally considered a bacteriostatic agent, but can exhibit bactericidal activity at high concentrations. It is more effective in an alkaline pH.
*   **Competitive Inhibition:** The binding site is identical to or in close proximity to that of [[chloramphenicol]] and [[clindamycin]]; therefore, these drugs can antagonize each other's effects and should not be co-administered.

> [!warning] Diagram Alert
> mechanism of action of macrolide antibiotics showing binding to the 50S ribosomal subunit and blockade of the translocation step

## Antimicrobial Spectrum
Erythromycin has a narrow-spectrum antibiotic profile, primarily effective against aerobic gram-positive bacteria and select gram-negative organisms.
*   **Gram-Positive Organisms:** Streptococci, Pneumococci, Staphylococci, *[[Corynebacterium diphtheriae]]*.
*   **Gram-Negative Organisms:** *[[Bordetella pertussis]]*, *[[Campylobacter jejuni]]*, Gonococci.
*   **Atypical Organisms & Others:** *[[Mycoplasma Pneumoniae|Mycoplasma]]*, *[[Chlamydia Trachomatis|Chlamydia]]*, *[[Legionella]]*, *[[Treponema pallidum]]*, and some [[atypical mycobacteria]].

## Pharmacokinetics (ADME)

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Erythromycin base is destroyed by gastric acid; therefore, it is administered as enteric-coated tablets or as esterified forms (e.g., erythromycin stearate, erythromycin estolate) to improve oral absorption. The presence of food decreases its absorption. |
| **Distribution** | Widely distributed in the body, enters cells and [[abscesses]], and crosses serous membranes and the placenta. It does **not** cross the [[Blood-Brain Barrier\|blood-brain barrier]]. Therapeutic concentrations are successfully attained in the prostate. |
| **Metabolism** | Extensively metabolized in the liver. It is a potent inhibitor of cytochrome P450 enzymes, particularly CYP3A4. |
| **Excretion** | Primarily excreted in the [[bile]] in its active form. Renal excretion is minor (less than 10%), meaning **no dose adjustment is needed in [[Acute renal failure\|renal failure]]**. The plasma half-life is approximately 1.5 to 2 hours. |

## Clinical Indications
*   **Alternative to Penicillin:** Highly useful in patients with a penicillin allergy for the treatment of [[syphilis]], [[streptococcal infections]], and [[tetanus]].
*   **Respiratory Tract Infections:** Drug of choice for eradicating the carrier state of *Corynebacterium diphtheriae* ([[diphtheria]]) and treating *Bordetella pertussis* (whooping cough). Used for community-acquired pneumonia caused by atypical pathogens like *Chlamydia pneumoniae* and *Mycoplasma pneumoniae*.
*   **Bowel Preparation:** Administered orally alongside [[neomycin]] for preoperative gut sterilization before colorectal surgery.
*   **Dermatology:** Used topically in the management of [[acne vulgaris]], often in combination with benzoyl peroxide.
*   **Prokinetic Use:** Due to its effects on gastric motility, it is sometimes used off-label for gastroparesis.

## Adverse Effects
To easily remember the major side effects of Erythromycin, use the mnemonic **MACRO SD Card** (or just **MACRO**):

*   **M** - **Motilin receptor agonist:** Causes severe gastrointestinal disturbances (nausea, vomiting, [[Epidemiology & control of acute diarrheal disease|diarrhea]], abdominal pain) by directly stimulating gut motility. It is associated with hypertrophic pyloric stenosis in infants.
*   **A** - **Arrhythmia:** Can cause QTc prolongation, leading to serious cardiac arrhythmias.
*   **C** - **Cholestatic jaundice:** A prominent hepatic side effect, especially associated with the erythromycin estolate formulation.
*   **R** - **Rash:** [[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]] including skin rashes and fever.
*   **O** - **[[Ototoxicity]]:** Can cause hearing loss (usually reversible but can be irreversible) at high doses.

## Drug Interactions
Erythromycin is a potent inhibitor of hepatic microsomal enzymes, notably CYP3A4. It decreases the metabolism and increases the plasma concentrations (and toxicity risk) of numerous co-administered drugs.
*   **Key Interacting Drugs:** Theophylline, [[carbamazepine]], valproate, [[Warfarin Sodium|warfarin]], [[phenytoin]], [[digoxin]], [[cyclosporine]], and statins.
*   **Fatal Arrhythmia Risk:** Co-administration with drugs like terfenadine or [[cisapride]] is dangerous due to the compounded risk of QTc prolongation.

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
