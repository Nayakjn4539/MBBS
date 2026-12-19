---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1136
---

# Protease Inhibitors

### Mechanism of Action
Protease Inhibitors (PIs) are a crucial class of antiretroviral drugs used in the treatment of [[Human Immunodeficiency Virus]] ([[HIV  AIDS|HIV]]) infection. 
*   **Target Enzyme:** They competitively inhibit HIV aspartyl protease, an enzyme essential for the viral replication cycle.
*   **Action:** The viral [[Transcription|messenger RNA]] is translated into biochemically inert polyproteins (specifically the Gag-Pol polyprotein). The HIV protease normally cleaves this polyprotein into individual functional and structural proteins (like [[reverse transcriptase]], integrase, and core structural proteins). 
*   **Result:** By blocking this cleavage, PIs prevent the maturation of the virus. This leads to the release of immature, non-infectious virions from the host cell.
*   *Key Distinction:* Unlike [[Nucleoside Reverse Transcriptase Inhibitors]] (NRTIs), PIs do **not** require intracellular activation (phosphorylation) by host cellular kinases. Furthermore, because they act at a late step of the viral cycle, they are highly effective in both newly and chronically infected cells.

> [!warning] Diagram Alert
> mechanism of action of HIV protease inhibitors showing blockade of viral polyprotein cleavage leading to the formation of immature noninfectious virions

### Nomenclature and Drug List
All drugs in this class end with the suffix **"-navir"**.

**Mnemonic:** **"Na-vir" (Never) tease a Protease!** All protease inhibitors end in **-navir**.

*   [[Atazanavir]] (ATV)
*   [[Darunavir]] (DRV)
*   [[Ritonavir]] (RTV)
*   [[Lopinavir]] (LPV) - *usually co-formulated with Ritonavir (LPV/r)*
*   [[Indinavir]] (IDV)
*   [[Saquinavir]] (SQV)
*   [[Nelfinavir]] (NFV)
*   [[Fosamprenavir]] (FPV)
*   Tipranavir (TPV)

### Pharmacokinetics and "Ritonavir Boosting"
The pharmacokinetics of Protease Inhibitors are heavily dependent on hepatic metabolism, which is therapeutically exploited.
*   **Absorption:** Oral bioavailability varies. Some PIs (like Atazanavir) require an acidic gastric pH for optimal absorption, making co-administration with [[Proton Pump Inhibitors]] or Antacids problematic.
*   **Metabolism:** PIs are extensively metabolized in the liver by the Cytochrome P450 system, primarily by the CYP3A4 isoenzyme. (*Exception:* Nelfinavir is mainly metabolized by CYP2C19).
*   **Ritonavir Boosting:** 
    *   Ritonavir is a very potent inhibitor of CYP3A4. 
    *   Instead of being used for its primary antiviral effect, it is given at low, sub-therapeutic doses (e.g., 100 mg) alongside another primary PI.
    *   This inhibits the first-pass metabolism and systemic clearance of the companion PI, markedly increasing its bioavailability, extending its plasma half-life, and allowing for less frequent dosing and a reduced pill burden.
    *   *Note:* Nelfinavir is the only PI that is **not** boosted with Ritonavir.

### Adverse Effects
While highly effective, Protease Inhibitors are associated with significant and distinct class-wide and drug-specific toxicities.

#### Class-Wide Adverse Effects
*   **Lipodystrophy syndrome:** Characterized by altered fat distribution. Patients develop central obesity, a buffalo hump (dorsocervical fat pad), breast enlargement, and concurrent wasting of fat in the face, limbs, and buttocks.
*   **Metabolic Abnormalities:** 
    *   **[[Hyperlipidemia|Dyslipidemia]]:** Elevated serum [[triglycerides]] and [[cholesterol]], necessitating dietary modifications or lipid-lowering therapy.
    *   **Insulin resistance:** Can exacerbate or precipitate [[Diabetes mellitus]].
*   **Gastrointestinal Intolerance:** Nausea, vomiting, abdominal pain, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] are very common, especially during early therapy.
*   **Neurological:** Asthenia, dizziness, headache, and circumoral/peripheral paresthesias.

#### Drug-Specific Adverse Effects
| Drug | Notable Specific Adverse Effects |
| :--- | :--- |
| **Indinavir** | Crystallizes in the urine, leading to Nephrolithiasis (kidney stones) and [[hematuria]]. Patients must maintain excellent hydration (drink plenty of water). Can also cause asymptomatic [[Hereditary Hyperbillirubinemia\|hyperbilirubinemia]]. |
| **Atazanavir** | Inhibits hepatic glucuronyl transferase, causing benign, unconjugated hyperbilirubinemia (similar to Gilbert syndrome) leading to jaundice/icterus. *Benefit:* It causes the **least** dyslipidemia among all PIs. |
| **Ritonavir** | High rates of severe gastrointestinal intolerance and paresthesias when used at full antiviral doses (hence why it is now only used at low doses as a booster). |
| **Tipranavir** | Associated with rare but severe [[Alcohol Toxicity\|hepatotoxicity]] and intracranial hemorrhage. |

### Drug Interactions
Because PIs are potent inhibitors and substrates of the Cytochrome P450 system (especially CYP3A4), drug interactions are numerous, clinically critical, and occasionally unpredictable.

*   **Contraindicated with strong CYP3A4 inducers:** Drugs like [[Rifampin]] (an anti-tuberculosis agent) strongly induce CYP enzymes, rapidly clearing PIs from the blood and causing antiviral treatment failure. (If a TB patient needs a rifamycin, Rifabutin is preferred over Rifampin with dosage adjustments).
*   **Contraindicated with certain CYP3A4 substrates:** PIs can cause dangerous accumulation and toxicity of co-administered drugs.
    *   **[[HMG-CoA Reductase Inhibitors|Statins]]:** [[Simvastatin]] and [[Lovastatin]] are strictly contraindicated due to an exponentially increased risk of severe [[Muscular Dystrophy\|myopathy]] and [[rhabdomyolysis]].
    *   **[[Ergot alkaloids]]:** Can lead to severe vasospasm and [[gangrene]].
    *   **Amiodarone & Antiarrhythmics:** Increased risk of toxicity and fatal arrhythmias.
    *   **Sedative-hypnotics:** Prolonged sedation and respiratory depression (e.g., with [[Barbiturates and Benzodiazepines|Midazolam]] or Triazolam).

### Clinical Use and Resistance
*   **Combination Therapy:** PIs are **never** used as monotherapy because resistance develops rapidly through selective mutations in the protease gene. They are reserved as part of a highly active Antiretroviral therapy (HAART) regimen, traditionally combined with two Nucleoside Reverse Transcriptase Inhibitors (NRTIs).
*   **Current Status:** Due to their significant metabolic side effects and heavy drug-interaction profile, PIs have largely been replaced by Integrase Strand Transfer Inhibitors (InSTIs) in first-line, treatment-naive regimens. They are now predominantly utilized in second-line therapies or for patients who have developed resistance to other drug classes.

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
