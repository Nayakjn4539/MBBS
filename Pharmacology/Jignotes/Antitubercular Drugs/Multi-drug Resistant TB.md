---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1040
---

# Multi-drug Resistant TB

### Definitions and Classification of Drug-Resistant TB
Multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]) is a severe form of tuberculosis caused by [[Mycobacterium tuberculosis]] bacilli that are resistant to at least [[Isoniazid]] (H) and [[Rifampicin]] (R), the two most potent first-line antitubercular drugs. 

To properly contextualize MDR-TB, it is essential to understand the spectrum of [[drug resistance]] in tuberculosis:
*   **Monoresistance:** Resistance to only one first-line anti-TB drug.
*   **Polydrug resistance (PDR-TB):** Resistance to more than one first-line anti-TB drug, but *not* both Isoniazid and Rifampicin simultaneously.
*   **Rifampicin-resistant TB (RR-TB):** Resistance to Rifampicin with or without resistance to other drugs. Clinically and programmatically, RR-TB is managed with the same regimens as MDR-TB.
*   **[[Extensively drug-resistant TB]] ([[National Tuberculosis Elimination Program|XDR-TB]]):** MDR-TB with additional resistance to any [[Fluroquinolones|fluoroquinolones]] and at least one additional Group A drug (or historically, a second-line injectable agent like [[amikacin]], [[kanamycin]], or capreomycin).

### Etiology of Resistance
Drug resistance in Mycobacterium tuberculosis is primarily chromosomally mediated. The most common cause of acquired drug resistance is an inadequate or poorly administered anti-tubercular drug regimen. This includes:
*   Monotherapy (treating with only one drug).
*   Irregular consumption or poor patient compliance.
*   Frequent interruptions in therapy.
*   Suboptimal drug dosing leading to subtherapeutic blood levels.

> [!warning] Diagram Alert
> Flowchart illustrating the progression of Mycobacterium tuberculosis from Drug-Sensitive TB to MDR-TB and ultimately XDR-TB due to selective mutation pressure and treatment failure

### WHO Groupings of Drugs for MDR-TB Treatment
The [[World Health Organization#World Health Organization|World Health Organization]] (WHO) classifies second-line antitubercular drugs into three groups to guide the design of longer MDR-TB regimens. A complete regimen should contain all 3 Group A drugs, plus 1 or 2 Group B drugs. Group C drugs are added only if a regimen cannot be completed using A and B drugs.

| WHO Group | Drug Name | Clinical Comments & Role |
| :--- | :--- | :--- |
| **Group A** <br>*(Include all 3 unless contraindicated)* | [[Levofloxacin]] OR [[Moxifloxacin]]<br>Bedaquiline<br>[[Linezolid]] | Core second-line agents. Highly bactericidal and crucial for sterilizing activity. |
| **Group B** <br>*(Add 1 or both)* | [[Clofazimine]]<br>[[Cycloserine]] OR [[Terizidone]] | Used routinely alongside Group A drugs to ensure at least 4-5 active drugs in the regimen. |
| **Group C** <br>*(Add to complete regimen if A & B cannot be used)* | [[Ethambutol]]<br>[[Delamanid]]<br>[[Pyrazinamide]]<br>[[Meropenem]] (+ Amoxicillin-clavulanate)<br>Amikacin<br>[[Ethionamide]] OR [[Prothionamide]]<br>p-aminosalicylic acid (PAS) | Agents with limited efficacy, severe toxicity profiles, or requiring parenteral administration. Used as salvage or substitute therapies. |

> **Mnemonic to remember WHO Group A Drugs:**
> **B**ig **F**at **L**ungs!
> **B** = **B**edaquiline
> **F** = **F**luoroquinolones (Levofloxacin/Moxifloxacin)
> **L** = **L**inezolid

### Principles of MDR-TB Management
1. **Never use a single drug:** A minimum of 4 to 5 effective drugs to which the pathogen is susceptible must be used to prevent further resistance.
2. **Prolonged Treatment Duration:** Therapy typically lasts 18 to 20 months for standard longer regimens, though standardized shorter regimens (9 to 12 months) can be used for patients whose isolates are susceptible to fluoroquinolones.
3. **Prevention of Neuropathy:** [[Vitamin B6|Pyridoxine]] (Vitamin B6) 100 mg/day must be co-administered throughout the entire course of therapy to prevent peripheral neuropathy and CNS toxicity caused by drugs like Isoniazid, Cycloserine, and Ethionamide.
4. **Directly Observed Treatment (DOT):** Crucial to ensure adherence, as these regimens are complex, toxic, and highly prone to causing patient default.

### Standardized Treatment Regimens (Example: RNTCP / NTEP India)
Under national guidelines, standardized regimens are often employed before individualized susceptibility testing is finalized. 

**Standard MDR-TB Regimen (24 Months Total):**
*   **Intensive Phase (6 to 9 months):** 6 drugs are given daily to rapidly kill the multiplying bacilli. 
    *   *Drugs:* Kanamycin (Km) + Levofloxacin (Lfx) + Ethionamide (Eto) + Cycloserine (Cs) + Pyrazinamide (Z) + Ethambutol (E) + Pyridoxine.
    *   *Note:* The intensive phase is extended up to 9 months if sputum cultures remain positive at the 4th, 5th, or 6th month.
*   **Continuation Phase (18 months):** 4 drugs are given daily to eliminate dormant persister bacilli.
    *   *Drugs:* Levofloxacin (Lfx) + Ethionamide (Eto) + Cycloserine (Cs) + Ethambutol (E) + Pyridoxine.

*(Note: Newer guidelines are actively replacing injectables like Kanamycin with oral Bedaquiline based on the recent WHO Group A prioritizations).*

### Novel Drugs and Rescue Regimens
The development of highly resistant strains like XDR-TB has necessitated the creation of novel drugs with unique mechanisms of action.

*   **Bedaquiline:** A diarylquinoline that inhibits mycobacterial [[ATP synthase]]. It is highly bactericidal against dormant and actively replicating bacilli. It has a very long half-life (~160 days) and carries a risk of QT interval prolongation.
*   **Delamanid & [[Pretomanid]]:** Nitroimidazole prodrugs that inhibit mycolic acid biosynthesis and possess unique activity against dormant bacilli via intracellular NO release.
*   **[[BPaL regimen]]:** A novel, highly effective 6-month regimen consisting of **B**edaquiline, **P**retomanid, and **L**inezolid. It is specifically approved for the treatment of highly drug-resistant pulmonary TB, including XDR-TB and treatment-intolerant MDR-TB.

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
