---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 929
---

# Levofloxacin

Levofloxacin is a widely used third-generation fluoroquinolone antibiotic. It is characterized by excellent oral bioavailability, enhanced tissue penetration, and a broadened spectrum of activity that includes atypical organisms and Gram-positive bacteria, particularly making it a valuable respiratory fluoroquinolone.

#### Mechanism of Action
Like all [[Fluroquinolones|fluoroquinolones]], levofloxacin exerts bactericidal activity by directly interfering with bacterial [[DNA Replication|DNA synthesis]]. It does so by targeting two essential bacterial enzymes:
*   **DNA gyrase**: The primary target in Gram-negative bacteria. It prevents the enzyme from introducing negative supercoils into the bacterial DNA double helix to combat excessive positive supercoiling during replication.
*   **Topoisomerase IV**: The primary target in Gram-positive bacteria. It prevents the separation (decatenation) of interlinked daughter DNA molecules post-replication.

> [!warning] Diagram Alert
> Flowchart illustrating levofloxacin entering the bacterial cell, inhibiting DNA gyrase and Topoisomerase IV, leading to disrupted DNA replication and bacterial cell death

#### Antimicrobial Spectrum
Levofloxacin maintains the Gram-negative spectrum of earlier generations but features significantly improved coverage.
*   **Gram-Positive Bacteria**: Excellent activity against Streptococcus pneumoniae and methicillin-susceptible Staphylococcus aureus (MSSA).
*   **Gram-Negative Bacteria**: Effective against Enterobacteriaceae, [[Pseudomonas aeruginosa]], and [[Haemophilus influenzae]].
*   **Atypical Organisms**: Highly active against Chlamydia spp., Legionella spp., and Mycoplasma spp..
*   **Mycobacteria**: Exhibits significant activity against Mycobacterium spp., including [[Mycobacterium tuberculosis]].

#### Pharmacokinetics
The pharmacokinetic profile of levofloxacin allows for both oral and intravenous administration with equivalent efficacy. 

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Highly absorbed orally with a bioavailability exceeding 90% (up to ~100%). |
| **Distribution** | Distributes widely into body tissues and fluids; achieves high concentrations in bone, urine, [[kidney]], prostate tissue, and [[Anantomical development of lungs\|lungs]] compared to serum. It also accumulates in [[macrophages]] and polymorphonuclear leukocytes, allowing activity against intracellular pathogens. |
| **Metabolism** | Undergoes minimal hepatic metabolism (approximately 5%). |
| **Elimination** | Eliminated primarily unchanged via the kidneys in the urine; has an elimination half-life of approximately 8 hours, allowing for once-daily dosing. |

#### Clinical Uses
Because of its enhanced coverage against respiratory and atypical pathogens, levofloxacin is broadly utilized in various clinical scenarios.

*   **Community-acquired pneumonia (CAP)**: Considered a primary drug of choice due to its efficacy against *S. pneumoniae* and atypical pathogens.
*   **[[Tuberculosis]] (TB)**: Serves as a crucial second-line agent for the treatment of multidrug-resistant tuberculosis (MDR-TB). Typically dosed at 1000 mg once daily for patients over 45 kg.
*   **Urinary Tract Infections (UTIs) and [[Prostatitis]]**: High renal and prostatic concentrations make it highly effective.
*   **Skin and soft tissue infections**: Used for complicated and uncomplicated infections.

#### Adverse Effects & Toxicity
Levofloxacin shares the adverse effect profile of the fluoroquinolone class, which includes both mild and severe, boxed-warning toxicities.

**Mnemonic to remember Fluoroquinolone Side Effects:**
**PQRST**
*   **P** - **Photosensitivity**
*   **Q** - **QT prolongation** (can lead to [[cardiac arrhythmias]])
*   **R** - **Rash** (and other GI upsets like nausea and [[Epidemiology & control of acute diarrheal disease|diarrhea]])
*   **S** - **[[Seizures]]** (CNS symptoms including headache and dizziness)
*   **T** - **Tendonitis** and **tendon rupture** (especially the Achilles tendon)

#### Contraindications and Drug Interactions
*   **Pregnancy and Pediatrics**: Contraindicated due to the risk of cartilage damage (arthropathy) in weight-bearing joints of developing organisms. 
*   **Cationic Binding**: The absorption of oral levofloxacin is significantly reduced when ingested with [[sucralfate]], aluminum antacids, magnesium antacids, or dietary supplements containing [[iron]] or zinc. 
*   **Proarrhythmic Drugs**: Should be used with caution when co-administered with drugs that prolong the QTc interval due to the additive risk of cardiac arrhythmias.
*   **Theophylline and NSAIDs**: Concurrent use can lower the seizure threshold and increase the risk of convulsions.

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
