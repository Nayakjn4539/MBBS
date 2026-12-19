---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1137
---
# Ritonavir

### Overview of Ritonavir
**Ritonavir** (RTV) is an antiretroviral agent belonging to the class of **[[Protease Inhibitors]]** (PIs). While originally developed for its direct antiviral properties, it is almost exclusively used today at low, subtherapeutic doses as a **pharmacokinetic enhancer** or "booster" for other antiretroviral drugs. 

### Mechanism of Action
**Ritonavir** possesses two distinct mechanisms, depending on the dosage and context of use:

1. **Pharmacokinetic Enhancer (Booster)**:
   * **Ritonavir** is one of the most potent known inhibitors of the hepatic enzyme **cytochrome P450 3A4** (**CYP3A4**). 
   * When administered at low doses (e.g., 100–200 mg), it significantly inhibits the first-pass metabolism and systemic clearance of co-administered Protease Inhibitors that are CYP3A4 substrates (e.g., [[Lopinavir]], [[Atazanavir]], [[Darunavir]], [[Fosamprenavir]]). 
   * This "boosting" effect increases the bioavailability, peak plasma concentration, and half-life of the companion drug, allowing for lower doses, reduced pill burden, and less frequent dosing intervals.
2. **Direct Antiretroviral Activity** *(Historic/High-dose mechanism)*: 
   * As a Protease Inhibitor, it competitively binds to the active site of the **HIV aspartyl protease** enzyme.
   * This prevents the cleavage of the viral Gag-Pol polyprotein precursors, leading to the production of immature, non-infectious viral progeny. At current "boosting" doses, it lacks significant anti-HIV activity.

> [!warning] Diagram Alert
> A flowchart showing the inhibition of CYP3A4 by Ritonavir in the liver and intestinal mucosa, leading to increased plasma concentrations of a co-administered Protease Inhibitor like Lopinavir

### Pharmacokinetics (ADME)
| Parameter | Characteristic |
| :--- | :--- |
| **Absorption** | Good oral bioavailability (>60%). Absorption is slightly enhanced (by ~13%) when taken with food. |
| **Distribution** | Highly bound to [[plasma proteins]] (98%–99%). |
| **Metabolism** | Extensively metabolized in the liver, primarily by **CYP3A4** and to a lesser extent by **CYP2D6**. Exhibits **autoinduction** (induces its own metabolism upon multiple dosing, decreasing its half-life over time). |
| **Excretion** | Renal excretion of the parent drug is minimal (<3.5%). |
| **Half-life** | 3 to 5 hours (at steady state). |

### Therapeutic Uses
* **Pharmacokinetic Booster**: It is combined with other primary Protease Inhibitors in [[Ritonavir|Highly Active Antiretroviral Therapy]] (HAART). Commonly co-formulated as **Lopinavir/Ritonavir** (LPV/r).
* **Super-Boosting in HIV-TB Co-infection**: Because the anti-tuberculosis drug **[[Rifampicin]]** is a potent CYP inducer, it drastically lowers PI levels. In patients taking Lopinavir/Ritonavir, additional doses of Ritonavir (super-boosting) can be prescribed to overcome the [[Gamma-glutamyl transferase|enzyme induction]] effect of Rifampicin.

### Adverse Effects
Although low-dose Ritonavir is generally better tolerated than historical high doses, it still presents significant adverse effects:
* **Gastrointestinal**: Nausea (very common), vomiting, [[diarrhoea]], and [[Chronic abdominal pain|abdominal pain]]. 
* **Metabolic**: Hyperlipidaemia (elevated [[cholesterol]] and [[triglycerides]]), [[Metabolic Syndrome|insulin resistance]], and lipodystrophy (fat redistribution, often presenting as abdominal obesity or "buffalo hump" with limb wasting).
* **Neurological**: Paraesthesias (including circumoral and peripheral tingling/numbness), asthenia, dizziness, and altered taste.
* **Hepatic**: Elevation of serum transaminases and potential [[Alcohol Toxicity|hepatotoxicity]].

### Drug Interactions
Due to its profound inhibition of **CYP3A4** (and induction of other pathways), Ritonavir features a massive and often unpredictable drug-drug interaction profile. Co-administration requires careful dose modification or avoidance of several drug classes:

| Drug Class | Specific Examples Requiring Caution/Dose Modification |
| :--- | :--- |
| **Anticoagulants** | Warfarin |
| **Anticonvulsants** | [[Phenytoin]] |
| **Antifungals** | [[Voriconazole]], [[Ketoconazole]], [[Itraconazole]] |
| **Antimycobacterials** | Rifampicin (contraindicated unless specifically managed), Rifabutin |
| **Erectile Dysfunction Agents** | Sildenafil, Tadalafil, Vardenafil |
| **Lipid-Lowering Agents** | [[Atorvastatin]], [[Simvastatin]] (often contraindicated) |
| **Narcotics** | [[Methadone]], Meperidine |

> *Mnemonic for Ritonavir function:*
> **RITONAVIR** = **R**ides **I**n **TO** **N**eutralize **A**ll **V**iral **I**nhibitor **R**emoval. (It neutralizes the removal/metabolism of other viral inhibitors, boosting their levels).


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
