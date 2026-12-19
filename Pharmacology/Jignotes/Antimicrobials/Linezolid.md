---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 898
---

# Linezolid

Linezolid is the first member of a synthetic class of antimicrobial agents known as [[Oxazolidinones]]. It is a critical reserve antibiotic utilized primarily for combating multidrug-resistant gram-positive bacteria.

#### Mechanism of Action
*   **Target:** Binds to the 50S ribosomal subunit (specifically interacting with the 23S ribosome component) and blocks the A-site, effectively inhibiting bacterial protein synthesis.
*   **Activity Type:** 
    *   Primarily **bacteriostatic** against most organisms (e.g., *[[Staphylococcus aureus]]* and enterococci).
    *   **Bactericidal** against most strains of *Streptococcus pneumoniae*, *[[Streptococcus pyogenes]]*, and *Bacteroides fragilis*.
*   **Cross-resistance:** Because of its unique target site, cross-resistance with other antibiotic classes is not observed.

> [!warning] Diagram Alert
> Flowchart demonstrating Linezolid binding to the 50S ribosomal subunit at the A-site and the subsequent termination of bacterial protein translation

#### Antimicrobial Spectrum
Linezolid has a targeted spectrum and is inactive against gram-negative bacteria. It is highly active against:
*   **Gram-Positive Cocci:**
    *   Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]) and some Vancomycin-resistant Staphylococcus aureus (VRSA).
    *   Vancomycin-resistant enterococci (VRE), particularly *Enterococcus faecium* and *Enterococcus faecalis*.
    *   Penicillin-resistant Streptococcus pneumoniae and other streptococci.
*   **Other Organisms:**
    *   *Corynebacterium*, *Listeria*, *Clostridia*, and *Bacteroides fragilis*.
    *   *[[Mycobacterium tuberculosis]]*: Used as a core second-line therapy for Multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]) and Extensively drug-resistant tuberculosis ([[National Tuberculosis Elimination Program|XDR-TB]]). It is a key component of the novel 6-month regimen for XDR-TB along with bedaquiline and [[pretomanid]].

#### Pharmacokinetics

| Parameter | Clinical Profile |
| :--- | :--- |
| **Absorption** | Rapid and completely absorbed orally. Possesses **100% oral bioavailability**, meaning the oral and intravenous (IV) doses are identical. Can be taken without regard to food. |
| **Distribution** | Widely distributed in well-perfused tissues, with excellent penetration into the [[central nervous system]] and [[cerebrospinal fluid]]. |
| **Metabolism** | Undergoes nonenzymatic oxidation into inactive derivatives (aminoethoxyacetic acid and hydroxyethyl glycine). No [[cytochrome P450]] enzyme involvement. |
| **Excretion** | Excreted primarily in the urine (~80%), with 30% as active compound and 50% as oxidation products. |
| **Half-Life** | 4 to 6 hours. |
| **Renal Considerations** | **No dose reduction is required** in renal dysfunction or renal insufficiency. However, it is removed in the dialysate, so it must be administered *after* hemodialysis. |

#### Clinical Uses and Indications
To prevent the emergence of resistance, the use of Linezolid is strictly reserved for serious infections caused by multidrug-resistant pathogens. Standard adult dosing is typically 600 mg twice daily (BD) PO/IV.
*   Nosocomial pneumonia (HAP) and Ventilator-associated pneumonia (VAP) caused by *Staphylococcus aureus* (including MRSA).
*   Community-acquired pneumonia (CAP) due to *Streptococcus pneumoniae*.
*   Complicated skin and soft tissue infections (SSTI) and wound infections.
*   [[Sepsis|Septicemia]] / bacteremia.
*   Infections caused by VRE.
*   *Note:* It is **not** suitable for the treatment of enterococcal endocarditis because its action against enterococci is bacteriostatic rather than bactericidal.

#### Adverse Effects
Short-term use is generally well-tolerated, with side effects increasing significantly if used for >2 weeks.
*   **Common/Mild (Short-term):** Mild [[Chronic abdominal pain|abdominal pain]], nausea, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], taste disturbance, pruritus, and skin rash.
*   **Hematological Toxicity:** Reversible bone marrow suppression leading to [[Drug Induced Thrombocytopenia\|thrombocytopenia]], [[neutropenia]], and [[Definition and Classification of Anemia|anemia]] (platelet monitoring is required). 
*   **Mitochondrial Toxicity:** Seen with prolonged use (>4 weeks); presents as optic neuropathy, [[Inherited Peripheral Neuropathy\|peripheral neuropathy]], and [[Metabolic Acidosis|lactic acidosis]].

#### Drug Interactions
*   **Serotonergic Agents:** Linezolid acts as a weak, reversible monoamine oxidase inhibitor (MAOI). Co-administration with serotonergic drugs such as [[selective serotonin reuptake inhibitors]] (SSRIs) can precipitate a potentially fatal serotonin syndrome.

#### Mnemonic
To easily remember the major toxicities of Linezolid, use the mnemonic **BONE MARROW**:
*   **BONE MARROW** suppression (monitor [[platelets]] for thrombocytopenia)
*   **M**AO inhibition (risk of serotonin syndrome)
*   **M**itochondrial toxicity (causes [[optic neuritis]], peripheral neuropathy, and lactic acidosis)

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
