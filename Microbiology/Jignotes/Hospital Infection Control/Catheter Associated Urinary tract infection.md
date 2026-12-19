---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 423
---

# Catheter Associated Urinary tract infection

### Catheter Associated Urinary Tract Infection (CAUTI)

Catheter Associated Urinary Tract Infection (CAUTI) is a major subclass of [[Hospital Infection Control|Hospital Acquired Infections]] (HAIs) or [[nosocomial infections]]. Urinary tract infections account for approximately 33% of all HAIs, making them the most common type of nosocomial infection. CAUTIs are heavily predisposed by the insertion of urinary catheters which bypass the host's natural anatomical barriers and allow direct microbial entry into the [[urinary bladder]].

#### Diagnostic and Surveillance Criteria
For formal surveillance and diagnosis by the [[Hospital Infection Control Committee]] (HICC), a urinary tract infection is classified as a CAUTI if the urinary catheter has been in place for **>2 calendar days** prior to the onset of infection and the isolation of the pathogen (e.g., bacterial count $\ge$ 10^5 CFU/mL). 

#### Common Etiological Agents

| Pathogen | Characteristic Features |
| :--- | :--- |
| **[[Escherichia coli]]** | The most common overall cause of urinary tract infections, including CAUTIs. |
| **[[Pseudomonas aeruginosa]]** | Classic opportunist; strongly associated with nosocomial UTIs following catheterization or instrumentation. Known for multi-drug resistance. |
| **Staphylococcus epidermidis** | Produces a polysaccharide intercellular adhesin ("slime") that facilitates biofilm formation and adherence to the plastic surfaces of the catheter. |
| **Staphylococcus saprophyticus** | Associated with hospital-acquired infections related to the use of urinary catheters. |
| **Enterococcus species** (*E. faecalis*, *E. faecium*) | Frequent cause of nosocomial infections in intensive care units; highly associated with disrupted genitourinary tracts and catheters. |
| **[[Gram Negative Bacilli infections#Acinetobacter baumannii\|Acinetobacter baumannii]]** | An opportunistic gram-negative bacillus linked to catheter-associated UTI in hospital environments. |
| **[[Candida albicans]]** | The most common fungal nosocomial pathogen. In hospitals, most of these fungal UTIs are directly associated with urinary tract catheters. |

*Mnemonic for common CAUTI Pathogens:* **PEACES**
*   **P**seudomonas aeruginosa
*   **E**scherichia coli / **E**nterococcus
*   **A**cinetobacter baumannii
*   **C**andida albicans
*   **E**pidermidis (*Staphylococcus epidermidis*)
*   **S**aprophyticus (*Staphylococcus saprophyticus*)

#### Pathogenesis & Risk Factors
1.  **Bypass of Host Defenses:** The physical presence of a urinary catheter breaches the mucosal barrier and the mechanical flushing action of normal urine flow.
2.  **Biofilm Formation:** Organisms like Staphylococcus epidermidis and Pseudomonas aeruginosa secrete extracellular matrices to form a biofilm on the bioprosthetic material of the catheter. This biofilm acts as a protective barrier against antimicrobial agents and the host's immune system.
3.  **Cross-Infection:** Spread often occurs via the transient carriage of pathogens on the hands of healthcare workers or contaminated hospital equipment. 

> [!warning] Diagram Alert
> flowchart illustrating the step-by-step pathogenesis from catheter insertion, pathogen adherence, biofilm formation, to the ascension of bacteria into the bladder and kidneys

#### Specimen Collection Guidelines
Proper sample collection is critical to differentiate true infection from mere colonization. 
*   **Method:** In catheterized patients, urine must be aspirated directly from the catheter tube. 
*   **Procedure:** 
    1.  Clamp the catheter distally.
    2.  Disinfect the collection port/tubing with an appropriate antiseptic (e.g., 70% isopropyl alcohol).
    3.  Aspirate the urine using a sterile syringe.
*   **Strict Contraindication:** Urine should *never* be collected from the urine bag, as the stagnant fluid inside is prone to heavy contamination and bacterial overgrowth, leading to false-positive results.

#### Prevention and Infection Control
CAUTI prevention is a critical parameter monitored under [[HAI surveillance]] programs. 
*   **Strict Asepsis:** Maintain aseptic technique during catheter insertion.
*   **Hand Hygiene:** Healthcare staff must practice strict [[hand hygiene]] before and after touching the patient, the urinary catheter, or the patient's surroundings.
*   **Avoid Unnecessary Catheterization:** Remove catheters as soon as they are no longer medically indicated.
*   **Routine Surveillance:** Conduct continuous monitoring of CAUTI rates by the Hospital Infection Control Committee to adjust antibiotic policies and implement remedial measures against multidrug-resistant organisms.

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
