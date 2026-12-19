---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1073
---

# Fluconazole

### Fluconazole Overview
Fluconazole is a highly effective, synthetic, first-generation triazole antifungal agent. It is widely utilized due to its excellent oral bioavailability, favorable side-effect profile, and superior penetration into the [[cerebrospinal fluid]] (CSF). It is a primary agent for the management of superficial and systemic fungal infections.

### Mechanism of Action
*   **Target Enzyme:** Like other azole antifungals, fluconazole acts by inhibiting the fungal [[cytochrome P450]]-dependent enzyme, lanosterol 14-alpha-demethylase.
*   **Biochemical Effect:** This inhibition blocks the conversion of lanosterol to [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]], the essential sterol component of the fungal cell membrane.
*   **Cellular Outcome:** The depletion of ergosterol alters membrane fluidity and function, leading to the accumulation of toxic methyl sterols, growth arrest (fungistatic effect), and eventual fungal cell death.

> [!warning] Diagram Alert
> Flowchart showing the ergosterol biosynthesis pathway, highlighting the conversion of lanosterol to ergosterol and indicating where fluconazole blocks lanosterol 14-alpha-demethylase.

### Antifungal Spectrum
Fluconazole has a broad but specific spectrum of activity. It is primarily **fungistatic**.
*   **Highly Susceptible:** [[Candida albicans]], [[Cryptococcus neoformans]], Coccidioides immitis, [[Histoplasma capsulatum]], [[Paracoccidioides brasiliensis]].
*   **Intrinsic Resistance:** It is largely ineffective against specific non-albicans Candida species such as Candida krusei and has variable efficacy against Candida glabrata. 
*   **No Activity:** It has no clinical activity against [[Aspergillus fumigatus]] or the agents of [[Mucormycosis]].

### Pharmacokinetics (ADME)
Fluconazole possesses pharmacokinetic properties that make it highly versatile for both outpatient and severe inpatient infections.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Almost completely absorbed after oral administration (>90% bioavailability). Absorption is **not** dependent on gastric acidity and is unaffected by food. |
| **Distribution** | Widely distributed throughout the body with low plasma protein binding (~11-12%). Penetrates excellently into cerebrospinal fluid (CSF), ocular fluids, vaginal tissue, saliva, skin, and nails. |
| **Metabolism** | Undergoes minimal hepatic metabolism. |
| **Excretion** | Predominantly excreted largely unchanged in the urine (75-80%). Requires dose adjustment in patients with renal impairment or [[Acute renal failure\|renal failure]]. |
| **Half-life** | Long plasma half-life of 25-30 hours, allowing for **once-daily dosing**. |

### Clinical Indications and Dosages
*   **Vulvovaginal Candidiasis:** The drug of choice for uncomplicated infections. Given as a single 150 mg oral dose.
*   **Oropharyngeal Candidiasis (Thrush) & Esophageal Candidiasis:** Used effectively in [[HIV  AIDS|HIV/AIDS]] patients or immunocompromised individuals. Usual dose is 100–200 mg/day for 2–3 weeks.
*   **[[Cryptococcal Meningitis]]:** 
    *   *Induction therapy:* Often paired with [[flucytosine]] if [[Amphotericin B]] cannot be used.
    *   *Consolidation phase:* 400 mg daily for 8 weeks following successful induction with Amphotericin B.
    *   *Maintenance/Prophylaxis:* 200 mg daily indefinitely (or until immune reconstitution in HIV/AIDS patients) to prevent relapse.
*   **Candidemia & Disseminated Candidiasis:** Used extensively in non-neutropenic patients. Loading dose is typically twice the daily maintenance dose.
*   **Coccidioidal Meningitis:** Often the drug of choice due to its excellent CSF penetration.

### Adverse Effects
Fluconazole is generally well tolerated, but the following adverse events can occur, especially with prolonged or high-dose therapy:
1.  **Gastrointestinal Disturbances:** Most common. Includes nausea, vomiting, [[Chronic abdominal pain|abdominal pain]], and [[Epidemiology & control of acute diarrheal disease\|diarrhea]].
2.  **Dermatologic:** Skin rash, pruritus. In rare instances, severe exfoliative skin lesions such as [[Stevens-Johnson syndrome]] have been reported (mostly in patients with AIDS). Reversible [[Alopecia Areata|alopecia]] may occur with prolonged high-dose therapy (e.g., 400 mg/day).
3.  **Hepatic:** Asymptomatic elevation of hepatic transaminases. Severe [[Alcohol Toxicity|hepatotoxicity]] or hepatic failure is exceedingly rare.
4.  **Pregnancy & Teratogenicity:** Fluconazole is **teratogenic** at high doses and should be avoided during pregnancy. It has been associated with severe skeletal and cardiac deformities, such as [[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]]. 

### Drug Interactions
Compared to other azoles (like [[ketoconazole]] or [[itraconazole]]), fluconazole has the *lowest* interaction potential but still causes significant interactions via enzyme inhibition.
*   **CYP450 Enzyme Inhibition:** It is a strong inhibitor of CYP2C9 and a moderate inhibitor of CYP3A4.
*   **Drugs with increased plasma levels/toxicity:** Co-administration elevates blood levels of [[phenytoin]], [[cyclosporine]], [[Warfarin Sodium\|warfarin]] (causing increased bleeding risk), [[zidovudine]], and [[sulfonylureas]] (causing severe [[Hypoglycemia in neonate|hypoglycemia]]).

### Mnemonic for Fluconazole
**FLUCONAZOLE**
*   **F** - **F**luids (Excellent CSF penetration)
*   **L** - **L**owest CYP450 inhibition among systemic azoles
*   **U** - **U**rine excretion (Mostly unchanged; needs dose adjustment in renal failure)
*   **C** - **C**andida & **C**ryptococcus treatment
*   **O** - **O**ral bioavailability is excellent (>90%)
*   **N** - **N**on-albicans resistance (*C. krusei*, *C. glabrata*)
*   **A** - **A**lopecia (associated with long-term, high doses)
*   **Z** - **Z**idovudine, warfarin, and phenytoin levels are increased
*   **O** - **O**ne dose (150 mg) for vaginal candidiasis
*   **L** - **L**iver toxicity (rare but possible)
*   **E** - **E**rgosterol synthesis inhibitor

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
