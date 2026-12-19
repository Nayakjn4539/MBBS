---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1025
---

# Ethambutol

### Classification and Overview
Ethambutol (E / EMB) is a synthetic, straight-chain compound that serves as a core first-line antitubercular drug. Unlike highly bactericidal agents such as [[Isoniazid]] or [[Rifampin]], Ethambutol is primarily bacteriostatic (tuberculostatic) and is highly effective against fast-multiplying bacilli. 

### Mechanism of Action
Ethambutol acts by impairing the synthesis of the bacterial cell wall. 

*   **Target Enzyme:** It selectively inhibits the enzyme arabinosyl transferase III, which is encoded by the *embB gene*.
*   **Pathological Effect:** This inhibition disrupts the transfer of arabinose into arabinogalactan biosynthesis, thereby preventing the proper assembly of the mycobacterial cell wall.

> [!warning] Diagram Alert
> Flowchart demonstrating Ethambutol inhibiting arabinosyl transferase III, leading to blocked arabinogalactan synthesis and disrupted mycobacterial cell wall assembly

### Antimicrobial Spectrum
Ethambutol is highly specific to the *Mycobacterium* genus and has no activity against other types of bacteria.

| Susceptible Organisms | Resistant Organisms |
| :--- | :--- |
| [[Mycobacterium tuberculosis]] (MIC 0.5–2 mg/L) | *Mycobacterium xenopi* |
| Mycobacterium avium complex (MAC) | *Mycobacterium fortuitum* |
| Mycobacterium kansasii | *Mycobacterium abscessus* |
| *Mycobacterium marinum*, *M. gordonae*, *M. szulgai* | *Mycobacterium chelonae* |

### Role in Therapy and Dosage
*   **[[Tuberculosis]] (TB):** Used as part of the standard first-line short-course regimen (HRZE: Isoniazid, Rifampin, Pyrazinamide, Ethambutol). The primary clinical role of Ethambutol in this multidrug regimen is not to dramatically reduce bacillary load, but rather to **protect companion drugs against the emergence of bacterial resistance**.
*   **Other Mycobacterial Infections:** Used in the treatment of disseminated MAC infection and Mycobacterium kansasii infections.
*   **Standard Dosage:** Administered orally at **15 to 25 mg/kg/day** for both adults and children. It is supplied as tablets containing the D-isomer. 

### Pharmacokinetics
*   **Absorption:** Well absorbed after oral administration (~75% or 3/4th of the dose is absorbed). 
*   **Distribution:** Widely distributed throughout the body. It penetrates the meninges inconsistently, but penetration is significantly increased when the meninges are inflamed.
*   **Metabolism:** Approximately 20% of the drug is oxidized in the liver by aldehyde dehydrogenase to inactive aldehyde and dicarboxylic acid derivatives. 
*   **Excretion:** About 80% is excreted unchanged in the urine via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and [[tubular secretion]]. 
*   **Half-Life:** Approximately 4 hours. 
*   **Pharmacodynamic Target:** Microbial kill of Mycobacterium tuberculosis is optimized by the AUC/MIC ratio, while action against disseminated MAC infection correlates best with Cmax/MIC.

### Adverse Effects
Ethambutol produces relatively few systemic untoward effects, but its ocular toxicity is highly significant and well-documented.

1.  **Ocular Toxicity:**
    *   Causes dose- and duration-dependent retrobulbar neuritis (or [[optic neuritis]]). 
    *   Manifests as decreased visual acuity, loss of colour vision (especially red-green color blindness), and visual field defects (central scotomata). 
    *   *Management:* Patients must be instructed to stop the drug immediately at the first sign of visual impairment. If recognized and stopped early, the visual toxicity is largely reversible.
2.  **Other Adverse Effects:**
    *   Gastrointestinal upset, nausea, and abdominal pain.
    *   Neurological symptoms like headache, dizziness, mental confusion, disorientation, and occasional hallucinations. 
    *   Allergic reactions including skin rash (0.5%), pruritus, and drug fever (0.3%).
    *   Joint pain and rare peripheral neuritis.

### Precautions and Special Populations
*   **[[Acute renal failure|Renal Failure]]:** Because 80% of the drug is excreted unchanged in the urine, it accumulates to toxic levels in patients with renal impairment. The dose frequency **must** be reduced (e.g., 15–25 mg/kg three times a week instead of daily), including for patients on hemodialysis. 
*   **Pediatric Patients:** Previously contraindicated in very young children due to their inability to reliably report early visual impairment (making optic neuritis difficult to monitor). It is now permitted in pediatric regimens but with due precaution.
*   **Pregnancy:** Considered safe for use during pregnancy. 

> **Mnemonic for Ethambutol:** 
> Remember the **E's** of **E**thambutol:
> *   **E**ye toxicity -> **E**ye-thambutol causes optic neuritis (decreased visual acuity, red-green color blindness).
> *   **E**mbB gene -> Target mutation site.
> *   **E**xcreted by kidneys -> Requires dose adjustment in renal failure.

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
