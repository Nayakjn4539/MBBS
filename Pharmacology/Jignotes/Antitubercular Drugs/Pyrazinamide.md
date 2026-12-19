---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1024
---

# Pyrazinamide

### Pyrazinamide (Z)

Pyrazinamide is a synthetic analogue of nicotinamide and serves as a highly effective, first-line antitubercular drug. It is widely recognized for its potent sterilizing activity, which allows the total duration of a standard tuberculosis treatment regimen to be shortened from 9-12 months down to 6 months ("short-course" chemotherapy).

#### Mechanism of Action (MOA)
Pyrazinamide is a prodrug that requires activation within the bacterial cell and is unique because it is highly active only in an **acidic environment**. 
1. **Entry & Activation:** The drug passively diffuses into [[Mycobacterium tuberculosis]] cells residing in acidic environments, such as inside host [[macrophages]] and phagolysosomes, or within necrotic tubercular cavities. 
2. **Conversion:** Inside the bacilli, the enzyme mycobacterial pyrazinamidase (encoded by the *pncA gene*) deaminates Pyrazinamide into its active form, **pyrazinoic acid (POA-)**.
3. **Inhibition of Biosynthesis:** Pyrazinoic acid competitively binds to the enzyme PanD, which is essential for coenzyme A biosynthesis. This binding triggers the degradation of the protein by the protease complex CLPC1-ClpP. 
4. **Targeting Translation:** Another target is the ribosomal protein S1 (encoded by *RpsA*). Blocking this impairs the trans-translation process, leading to a toxic accumulation of proteins that kills the bacteria.
5. **Final Effect:** Similar to [[Isoniazid]] (but through a different pathway), it ultimately disrupts mycobacterial mycolic acid biosynthesis and impairs bacterial cell wall synthesis.

> [!warning] Diagram Alert
> Mechanism of action of Pyrazinamide inside a macrophage showing diffusion, activation by pyrazinamidase to pyrazinoic acid, and subsequent inhibition of PanD and mycolic acid synthesis

#### Antimicrobial Spectrum and Resistance
*   **Activity:** It is **tuberculocidal** (highly bactericidal against slowly dividing or dormant intracellular bacilli, known as "persisters").
*   **Resistance Mechanisms:** Resistance generally occurs via point mutations in the *pncA gene*, resulting in a loss or reduction of pyrazinamidase activity. No cross-resistance occurs with other first-line drugs like Isoniazid or [[Rifampin]].

#### Pharmacokinetics (ADME)
*   **Absorption:** Rapidly and nearly completely absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. High oral bioavailability.
*   **Distribution:** Extensively distributed throughout body tissues and fluids. It has excellent penetration into the [[cerebrospinal fluid]] (CSF) and inflamed meninges, making it highly effective for [[tuberculous meningitis]].
*   **Metabolism:** Metabolized in the liver to active and inactive metabolites. 
*   **Excretion:** Eliminated primarily by the [[kidney]] via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]]. It is significantly removed by hemodialysis (doses must be readministered post-dialysis).

#### Adverse Effects
Pyrazinamide exhibits notable toxicities that must be actively monitored during the intensive phase of tuberculosis therapy.

*   **Hepatotoxicity:** The most serious and common dose-dependent adverse effect. It is considered the most hepatotoxic among the first-line antitubercular drugs. It can lead to [[jaundice]] and, rarely, fatal hepatic necrosis. 
*   **[[Gout and Hyperuricemia\|Hyperuricemia]] and [[Gout and Hyperuricemia|Gout]]:** Pyrazinoic acid impairs the renal tubular secretion of [[Uric Acid Synthesis Inhibitors\|uric acid]]. This often results in asymptomatic hyperuricemia and can precipitate acute gout attacks or arthralgia in susceptible individuals. 
*   **Gastrointestinal (GI) Upset:** Anorexia, nausea, vomiting, and [[Chronic abdominal pain|abdominal pain]] are frequent.
*   **Other Effects:** Mild [[fever]], malaise, and maculopapular skin rashes.

#### Clinical Application and Dosage

| Clinical Parameter | Details |
| :--- | :--- |
| **Therapeutic Use** | Core component of the 2-month intensive phase (along with Isoniazid, Rifampin, and [[Ethambutol]]) for treating drug-sensitive [[Tuberculosis]]. |
| **Standard Adult/Pediatric Dose** | 25 to 35 mg/kg/day orally (Maximum doses are capped based on weight bands). |
| **Dose Adjustments** | Reduced frequency (e.g., 3 times a week) required in patients with severe renal impairment or [[Chronic renal failure\|end-stage renal disease]]. |
| **Monitoring Requirements** | Baseline and periodic [[liver function tests]] (LFTs) and serum uric acid levels. |

#### Contraindications
*   Patients with severe, pre-existing hepatic dysfunction or severe liver damage.
*   Use with extreme caution in patients with a history of gout or active [[Chronic Liver Disease|liver disease]]. If Pyrazinamide must be omitted, the treatment duration with remaining first-line agents is typically prolonged from 6 months to 9 months.

#### Mnemonic for Pyrazinamide
**"P-Z-A"**
*   **P**yrazinamidase activation / **P**enetrates CSF well
*   **Z**aps intracellular "persister" bacilli (in acidic pH)
*   **A**rthralgia / **A**cidic environment dependent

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
