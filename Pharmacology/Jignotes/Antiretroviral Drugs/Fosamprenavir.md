---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1144
---
# Fosamprenavir

Fosamprenavir is a potent antiretroviral agent belonging to the class of [[Protease Inhibitors]] (PIs). It is utilized in the management and treatment of [[HIV  AIDS|HIV infection]] (specifically HIV-1) as part of a highly active antiretroviral therapy (ART) regimen. It is primarily used in treatment-experienced patients or when first-line therapies fail. 

#### Mechanism of Action
Fosamprenavir selectively targets and competitively inhibits the HIV aspartyl protease enzyme. 
* **Target Enzyme:** The viral protease is a homodimer composed of two 99-amino-acid monomers, each contributing an aspartic acid residue vital for catalytic activity. It cleaves at the N-terminal side of [[proline]] residues (especially between [[phenylalanine]] and proline).
* **Viral Maturation:** Normally, the HIV virus transcribes its genetic material into a large, inert polyprotein (the Gag-Pol polyprotein). The viral protease cleaves this polyprotein into individual, active structural proteins and viral enzymes (such as [[reverse transcriptase]], protease, and integrase).
* **Inhibition:** By blocking this cleavage process, Fosamprenavir halts the late stages of the viral life cycle. This forces the host cell to release immature, non-infectious virions, effectively preventing further rounds of infection.
* **Selectivity:** It does not significantly inhibit human [[aspartyl proteases]] (e.g., renin, [[pepsin]], cathepsins).

> [!warning] Diagram Alert
> A flowchart showing the HIV life cycle, highlighting the late stage where the HIV protease enzyme cleaves the Gag-Pol polyprotein, with a block symbol indicating where Fosamprenavir acts to result in immature virions.

#### Pharmacokinetics & Pharmacokinetic Boosting
* **Absorption & Route:** Administered via the oral route. 
* **Metabolism:** Like most PIs, it undergoes extensive hepatic metabolism, primarily by the CYP3A4 isoenzyme of the cytochrome P450 system. 
* **Pharmacokinetic Boosting:** Because of rapid metabolism and variable bioavailability, Fosamprenavir is almost always co-administered with a subtherapeutic dose of [[Ritonavir]] (a practice known as "boosting"). 
    * Ritonavir is a potent inhibitor of CYP3A4. 
    * This combination reduces first-pass metabolism, decreases systemic clearance, and increases the half-life and plasma concentration of Fosamprenavir. This allows for a reduced pill burden, less frequent dosing, and better patient compliance.

#### Adverse Effects
The adverse effect profile of Fosamprenavir heavily overlaps with the hallmark toxicities of the Protease Inhibitors class. 

| Category | Associated Symptoms and Conditions |
| :--- | :--- |
| **Gastrointestinal** | Nausea, vomiting, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], [[Chronic abdominal pain\|abdominal pain]], and general gastrointestinal intolerance. These are the most common early side effects. |
| **Metabolic** | **Lipodystrophy syndrome**: Abnormal fat redistribution causing central obesity, a "buffalo hump" (cervicodorsal fat pad), and wasting of the face and extremities.<br>**[[Hyperlipidemia\|Dyslipidemia]]**: Elevated plasma [[triglycerides]] and [[cholesterol]].<br>**Insulin resistance**: Can lead to [[Diabetes Mellitus\|hyperglycemia]] or exacerbate existing [[diabetes mellitus]]. |
| **Neurological** | Headache, dizziness, asthenia (weakness), and peri-oral or limb paresthesias (tingling and numbness). |
| **Hepatic** | Elevated hepatic transaminases and potential [[Alcohol Toxicity\|hepatotoxicity]]. |
| **Dermatological** | Skin rashes are occasionally reported and can occasionally lead to severe hypersensitivity reactions. |

**Mnemonic for Protease Inhibitor Side Effects:** 
**"PIs make you FAT and MAD"**
* **F**at redistribution (Lipodystrophy)
* **A**bnormal lipids (Dyslipidemia)
* **T**hick blood sugar (Insulin resistance/Diabetes)
* **M**etabolism inhibited (CYP3A4 inhibition causing drug interactions)
* **A**bdominal upset (GI intolerance)
* **D**iarrhea

#### Drug Interactions
Because it relies on the CYP3A4 pathway and is given with Ritonavir, Fosamprenavir has a high propensity for severe drug-drug interactions. 
* **Contraindicated Inducers:** Potent enzyme inducers, notably [[Rifampin]] (an antitubercular drug) and St. John's wort, dramatically accelerate the metabolism of PIs. This leads to subtherapeutic ARV levels, clinical failure, and the rapid emergence of [[Abacavir#Viral Resistance|viral resistance]]. 
* **Inhibited Substrates:** Through the action of its booster Ritonavir, concurrent administration can dangerously elevate levels of other medications metabolized by CYP3A4 (e.g., certain statins, sedative-hypnotics, and antiarrhythmic drugs). 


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
