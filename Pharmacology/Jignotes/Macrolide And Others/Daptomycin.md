---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1002
---
# Daptomycin

### Class and Structure
Daptomycin is a novel, concentration-dependent **lipopeptide antibiotic** that exhibits rapid bactericidal activity. It is specifically designed to target resistant Gram-positive organisms.

### Mechanism of Action
Daptomycin possesses a unique and distinct mechanism of action compared to other antibiotics:
1. **Insertion**: The lipoidal tail of the daptomycin molecule binds and inserts itself into the [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]] via a calcium-dependent process.
2. **Pore Formation**: Several molecules aggregate to form a pore or channel within the membrane.
3. **Ion Efflux**: Rapid leakage of intracellular ions, particularly **potassium ions (K+)**, occurs through these pores.
4. **Membrane Depolarization**: The massive efflux of potassium leads to profound **membrane depolarization**.
5. **Cell Death**: The loss of membrane potential halts vital metabolic processes, including the synthesis of [[DNA]], RNA, and [[Protein|proteins]], ultimately culminating in the death of the bacterial cell without causing cell lysis.

> [!warning] Diagram Alert
> A flowchart illustrating the mechanism of action of daptomycin: from lipoidal tail insertion into the bacterial cell membrane, pore formation, massive K+ efflux, membrane depolarization, halting of DNA/RNA/protein synthesis, to eventual bacterial cell death.

### Antimicrobial Spectrum
The activity of daptomycin is strictly limited to **Gram-positive bacteria**. It is highly effective against multidrug-resistant strains, including:
*   Methicillin-resistant Staphylococcus aureus (**[[Staphylococcal infections|MRSA]]**)
*   Methicillin-susceptible Staphylococcus aureus (**MSSA**)
*   Vancomycin-resistant Staphylococcus aureus (**VRSA**)
*   Vancomycin-resistant Enterococci (**VRE**), including *Enterococcus faecalis* and *Enterococcus faecium*
*   Multidrug-resistant Streptococci
*   Corynebacteria

### Pharmacokinetics & Administration
*   **Route of Administration**: It is poorly absorbed orally and must be administered strictly via the **intravenous route (IV)**. 
*   **Dosing Schedule**: Given as a once-daily (OD) infusion.
    *   *Complicated skin and soft tissue infections*: 4 mg/kg IV OD.
    *   *Bacteremia and [[infective endocarditis]]*: 6 mg/kg IV OD.
*   **Metabolism & Excretion**: Daptomycin is primarily excreted unchanged in the urine. 
*   **Half-Life**: Biological half-life (tÂ½) is approximately 7-11 hours.
*   **Dose Adjustment**: Because it is renally cleared, the dosing interval must be adjusted or the dose reduced in patients with **renal insufficiency** or [[chronic kidney disease]].

### Clinical Indications
Daptomycin is indicated as a potent alternative to [[vancomycin]] and [[linezolid]] for severe Gram-positive infections:
*   **Complicated skin and soft tissue infections (cSSTI)** caused by susceptible strains of *[[Staphylococcus aureus]]* (including MRSA and VRSA).
*   **Staphylococcal bacteremia**.
*   **Right-sided infective endocarditis** caused by MSSA and MRSA. *(Note: Efficacy against enterococcal endocarditis is not firmly established)*.

### Contraindications & Important Limitations
*   **[[Pneumonia]]**: Daptomycin is strictly **contraindicated** for the treatment of any form of pneumonia. 
    *   *Mechanism of Failure*: The antibiotic strongly binds to and is inactivated by **pulmonary surfactants**, rendering it completely ineffective in the lungs.

### Adverse Effects & Toxicity
*   **Myopathy and [[Rhabdomyolysis]]**: This is the most significant specific toxicity of daptomycin. 
    *   The risk of severe muscle toxicity and rhabdomyolysis is heavily exacerbated if the patient is concurrently taking **statins** ([[HMG-CoA reductase inhibitors]]). 
    *   **Monitoring**: Regular monitoring of creatine phosphokinase (**CPK**) levels is mandatory during therapy.
*   **Eosinophilic pneumonia**: A rare but serious complication reported when the drug is used for prolonged periods (> 2 weeks).
*   **General Side Effects**: Can include [[Chronic abdominal pain|abdominal pain]], nausea, arthralgia, insomnia, pruritus, [[Common Respiratory symptoms#Dyspnea|dyspnea]], and injection site reactions.

### Drug Interactions
*   **Statins**: Co-administration significantly increases the risk of myopathy and skeletal muscle toxicity. Temporary discontinuation of statin therapy is generally advised while a patient is on daptomycin.

---

### Mnemonic
To easily remember the high-yield features of Daptomycin, use the mnemonic **DAPTO**:
*   **D**epolarizes membrane (Massive potassium ion efflux)
*   **A**ctive strictly against Gram-positives (MRSA, VRE, VRSA)
*   **P**neumonia is a NO! (Inactivated by pulmonary surfactants)
*   **T**oxicity involves muscles (Myopathy / Rhabdomyolysis; check CPK and stop statins)
*   **O**nce daily dosing (via IV route, adjust in renal insufficiency)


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
