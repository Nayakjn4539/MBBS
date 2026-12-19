---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1074
---

# Itraconazole

### Overview of Itraconazole
**Itraconazole** is a broad-spectrum triazole antifungal agent used for the treatment of various systemic, subcutaneous, and superficial mycotic infections. Unlike its predecessor [[ketoconazole]], it lacks significant antiandrogenic and endocrine side effects. 

### Mechanism of Action
Like other azole antifungal drugs, itraconazole acts by inhibiting the fungal cytochrome P450 enzyme 14Î±-demethylase, which is required for the conversion of lanosterol to [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]]. The depletion of ergosterol disrupts the fungal cell membrane, increasing its permeability and ultimately leading to fungal cell death.

### Pharmacokinetics (ADME)
The pharmacokinetic profile of itraconazole is highly dependent on the formulation and the patient's gastric environment.
*   **Absorption**: Oral absorption is variable and highly dependent on an acidic gastric environment. 
    *   *Capsule formulation*: Absorption is significantly enhanced by food and gastric acid. 
    *   *Oral solution formulation*: Better absorbed when taken in a fasting state and vigorously swished in the mouth before swallowing to optimize local effects.
*   **Distribution**: It is extensively bound to [[plasma proteins]] (>99%) and has a very large volume of distribution (~10.7 L/kg). It accumulates well in highly keratinized tissues like skin and [[Nail#Nails|nails]], as well as in the vaginal mucosa. However, it exhibits poor penetration into the [[cerebrospinal fluid]] (CSF).
*   **Metabolism**: It is extensively metabolized in the liver primarily by the CYP3A4 isoenzyme. It forms a major active metabolite, hydroxyitraconazole, which exhibits antifungal activity.
*   **Excretion**: The inactive metabolites are excreted primarily in the feces. It has a long elimination half-life ranging from 24 to 40 hours.

> [!warning] Diagram Alert
> Flowchart depicting the absorption differences between itraconazole capsules and oral solution, including the requirement of acidic pH for capsules.

### Clinical Uses (Indications)
Itraconazole is considered the preferred azole for most systemic mycoses that do not involve the central nervous system. 

**1. Deep/Systemic Mycoses:**
*   **Drug of choice** for [[blastomycosis]], [[sporotrichosis]], [[paracoccidioidomycosis]], and [[histoplasmosis]].
*   Used as prolonged maintenance therapy in HIV-infected patients with disseminated histoplasmosis or [[penicilliosis]] to prevent relapse.
*   *Note: It is NOT recommended for maintenance therapy of [[cryptococcal meningitis]] due to a high incidence of relapse*.

**2. Cutaneous and Superficial Mycoses:**
*   [[Onychomycosis]] (fungal nail infections): Highly effective using a "pulse therapy" regimen (e.g., 200 mg twice daily for 1 week followed by a 3-week period of no therapy).
*   [[Tinea capitis]], [[tinea corporis]], and [[tinea pedis]].
*   Oropharyngeal candidiasis and esophageal candidiasis: The oral solution is effective and typically reserved for patients unresponsive or refractory to [[fluconazole]].

**3. Prophylaxis:**
*   Used for [[Aspergillus]] prophylaxis in patients wit[[Chronic Granulomatous Disease]]]] (CGD).

### Adverse Effects
Itraconazole is generally well-tolerated at doses below 200 mg/day, but doses greater than 400 mg/day are poorly tolerated. 
*   **Gastrointestinal**: Nausea, vomiting, diarrhea, anorexia, and abdominal cramps (more common with the oral solution than capsules).
*   **Cardiovascular (Boxed Warning)**: It carries a severe risk of negative inotropic effects and can worsen impaired left ventricular function. It is strongly associated with [[heart failure]]. Other cardiovascular effects include lower limb [[edema]] and [[Systemic hypertension|hypertension]].
*   **Hepatotoxicity**: Elevations in serum aminotransferase can occur. Rarely, serious [[Alcohol Toxicity|hepatotoxicity]] leading to hepatic failure and death has been reported. Liver function monitoring is warranted if symptoms arise.
*   **Electrolyte Imbalances**: Profound [[hypokalemia]] has been observed, particularly in patients receiving prolonged therapy (>600 mg/day) or those recently treated with [[Amphotericin B]].
*   **Other Effects**: Dizziness, pruritus, headache, hypertriglyceridemia, and rarely [[adrenal insufficiency]] or [[rhabdomyolysis]]. Severe skin reactions like [[Stevens-Johnson syndrome]] are extremely rare.

> **Mnemonic for Itraconazole Boxed Warnings & Major Side Effects:**
> **C-H-E-A-P**
> **C** - Cardiac failure (Negative inotrope)
> **H** - Hepatotoxicity
> **E** - Edema (lower limb)
> **A** - Acid dependent absorption
> **P** - Potassium loss (Hypokalemia)

### Contraindications
*   Patients with evidence of ventricular dysfunction or a history of congestive heart failure.
*   Treatment of onychomycosis in pregnant women or women contemplating pregnancy.

### Drug Interactions
Itraconazole has a very high potential for significant drug-drug interactions due to its reliance on gastric acid for absorption and its extensive interaction with the CYP450 system.

**1. Altered Absorption of Itraconazole:**
*   Drugs that raise gastric pH will **reduce** the absorption of itraconazole capsules. Co-administration with antacids, H2-receptor antagonists, and [[proton pump inhibitors]] should be avoided.

**2. Altered Metabolism of Itraconazole:**
*   **CYP3A4 Inducers** (reduce itraconazole efficacy): [[Rifampin]], [[phenobarbitone]], [[phenytoin]], and [[carbamazepine]] accelerate itraconazole clearance.
*   **CYP3A4 Inhibitors** (increase itraconazole levels): [[Clarithromycin]] and HIV [[protease inhibitors]].

**3. Itraconazole Inhibiting Metabolism of Other Drugs:**
*   Itraconazole is a strong inhibitor of CYP3A4. 
*   It significantly increases the serum concentrations and toxicities of [[digoxin]], [[sulfonylureas]], statins, dihydropyridines, [[Warfarin Sodium|warfarin]], [[cyclosporine]], and [[tacrolimus]].
*   **Fatal Arrhythmia Risk**: Co-administration with Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, halofantrine, [[pimozide]], or [[cisapride]] is strictly contraindicated, as increased levels of these drugs can lead to fatal [[cardiac arrhythmias]] and QT prolongation.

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
