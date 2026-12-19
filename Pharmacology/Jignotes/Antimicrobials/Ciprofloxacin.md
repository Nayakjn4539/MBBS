---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 904
---

# Ciprofloxacin

### Classification and Overview
Ciprofloxacin is a broad-spectrum, second-generation member of the [[Fluroquinolones|Fluoroquinolones]] class of antibiotics. It is a highly potent, bactericidal antimicrobial agent primarily indicated for infections caused by aerobic [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]], though it possesses activity against some gram-positive bacteria and atypical organisms.

### Mechanism of Action
Ciprofloxacin acts by targeting and inhibiting two essential bacterial enzymes necessary for [[DNA replication]], [[transcription]], and repair:
1. **DNA gyrase (Topoisomerase II):** The primary target in gram-negative bacteria. Normally, DNA gyrase introduces negative supercoils into the bacterial [[DNA]] to combat excessive positive supercoiling that occurs during replication. Ciprofloxacin forms a drug-metal complex that inhibits this nicking and closing activity.
2. **Topoisomerase IV:** The primary target in gram-positive bacteria. It normally separates interlinked (catenated) daughter DNA molecules after replication. Ciprofloxacin blocks this decatenating activity.

> [!warning] Diagram Alert
> flowchart showing ciprofloxacin entering the bacterial cell and blocking dna gyrase and topoisomerase iv preventing dna uncoiling and replication ultimately leading to bactericidal cell death

### Antimicrobial Spectrum
*   **Highly Susceptible:** Enterobacteriaceae (e.g., [[Escherichia coli]], Proteus, [[Klebsiella]], [[Shigella]], [[Enteric Fever|Salmonella typhi]]), [[Pseudomonas aeruginosa]], [[Haemophilus influenzae]], [[Neisseria gonorrhoeae]], Campylobacter spp.
*   **Atypical Organisms:** Chlamydia spp, Legionella spp, Mycoplasma spp, and Mycobacterium avium complex (MAC).
*   **Weakly Susceptible:** Streptococci and pneumococci. 
*   **Resistant:** High incidence of staphylococcal resistance. It must be avoided in methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]) infections. 

### Pharmacokinetics (ADME)
The pharmacokinetic profile of Ciprofloxacin allows for both oral and intravenous administration, making it highly versatile in clinical settings. 

| Pharmacokinetic Parameter | Value / Characteristic |
| :--- | :--- |
| **Oral Bioavailability** | ~70% (Well absorbed, but impacted by certain foods/drugs) |
| **Plasma Protein Binding** | 20-35% |
| **Volume of Distribution (Vd)** | 3-4 L/kg (Indicates wide tissue distribution) |
| **Tissue Penetration** | Accumulates heavily in the [[kidney]], prostate, and [[lung]]. Concentrated inside phagocytes. |
| **CNS Penetration** | Does not cross the [[Blood-Brain Barrier\|blood-brain barrier]] well (unlike [[Ofloxacin]]). |
| **Metabolism** | ~20% metabolized in the liver via the cytochrome P450 system (specifically acts as a strong CYP1A2 inhibitor). |
| **Excretion** | Primarily renal excretion. |
| **Elimination Half-life (tÂ½)** | 3-5 hours |

### Clinical Indications and Therapeutic Uses
Ciprofloxacin is best reserved for susceptible infections or situations where other agents are ineffective due to rising resistance rates and potential toxicities.
*   **Urinary Tract Infections (UTIs):** Highly effective due to high concentration in urine. Drug of choice for complicated UTIs and [[Pyelonephritis]].
*   **Gastrointestinal Infections:** Highly effective for Traveler's diarrhea, [[Shigellosis]], Salmonella gastroenteritis, and eradicating the Typhoid carrier state.
*   **Respiratory Tract Infections:** Useful for Pseudomonas aeruginosa respiratory infections, especially in patients with [[cystic fibrosis]]. Not recommended as primary therapy for community-acquired pneumonia due to weak activity against Streptococcus pneumoniae.
*   **Bone, Joint, and Soft Tissue Infections:** Highly effective for deep-seated infections, including osteomyelitis caused by susceptible gram-negative organisms.
*   **[[Anthrax]]:** Considered the drug of choice for post-exposure prophylaxis and treatment of inhalational anthrax.
*   **Ear Infections:** Drug of choice for invasive external otitis ("malignant otitis externa") caused by Pseudomonas aeruginosa.
*   **[[Acute Bacterial Meningitis|Meningitis]]:** Used off-label to eradicate the meningococcal carrier state. 

### Adverse Effects
While generally well-tolerated, Ciprofloxacin carries specific black-box warnings and notable toxicities. 

**Mnemonic to remember Fluoroquinolone Side Effects: PQRST**
*   **P** - **Photosensitivity**: Patients should avoid excessive sun exposure due to risk of severe sunburn-like reactions.
*   **Q** - **QT prolongation**: Can precipitate severe [[cardiac arrhythmias]].
*   **R** - **Rash** & **[[Acute renal failure|Renal failure]]** (rare but possible).
*   **S** - **[[Seizures]]**: Due to central nervous system toxicity. Risk increases with concurrent NSAID use or preexisting CNS pathology.
*   **T** - **Tendonitis** & **Tendon Rupture**: Particularly affects the Achilles tendon. Risk is elevated in the elderly, patients on [[Topical and Systemic Corticosteroids|corticosteroids]], and solid organ transplant recipients.
*   *Other Effects:* Gastrointestinal distress, risk of [[Clostridium difficile]] superinfection, and arthropathy in young/growing individuals (often contraindicated in children and pregnancy).

### Important Drug Interactions
*   **Absorption Inhibitors:** Co-administration with aluminum, magnesium, or calcium-containing antacids, or dietary supplements containing iron or zinc, significantly impairs the gastrointestinal absorption of Ciprofloxacin via chelation.
*   **[[Cytochrome P450]] Inhibition:** Ciprofloxacin is a strong inhibitor of CYP1A2. It decreases the clearance and increases the toxicity of drugs metabolized by this pathway, most notably theophylline (can lead to fatal theophylline toxicity) and tizanidine.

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
