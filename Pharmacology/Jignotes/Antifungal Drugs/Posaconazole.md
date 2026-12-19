---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1076
---

# Posaconazole

Posaconazole is a potent, synthetic, broad-spectrum triazole antifungal agent and a structural analogue of [[itraconazole]]. It is unique among older azoles for its expanded activity against the organisms that cause [[mucormycosis]].

#### **Mechanism of Action**
Like other azole antifungals, posaconazole exerts its fungistatic and fungicidal effects by targeting the fungal cell membrane.
*   It competitively inhibits the fungal [[cytochrome P450]]-dependent enzyme **sterol 14-α-demethylase**.
*   This inhibition blocks the conversion of lanosterol to [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]], a vital component of the fungal cell membrane.
*   The depletion of ergosterol and accumulation of toxic methylated sterols lead to increased membrane permeability, leakage of cellular contents, and ultimately, fungal cell death.

> [!warning] Diagram Alert
> Flowchart showing the fungal ergosterol biosynthesis pathway, highlighting the conversion of lanosterol to ergosterol and indicating exactly where posaconazole competitively blocks sterol 14-α-demethylase.

#### **Antifungal Spectrum and Clinical Indications**
Posaconazole has an expanded spectrum of activity in vitro that is up to 4-fold greater than itraconazole against yeasts and filamentous fungi.

**Primary Therapeutic Uses:**
1.  **Mucormycosis**: Used as salvage therapy for this difficult-to-treat and highly lethal fungal infection. 
2.  **[[Aspergillosis|Invasive Aspergillosis]]**: Reserved for nonresponsive/refractory cases.
3.  **[[Candidiasis]]**: Effective against invasive candidiasis and oropharyngeal candidiasis (including infections refractory to [[fluconazole]] or itraconazole).
4.  **Prophylaxis**: Highly effective as a prophylactic agent against fungal infections in severely immunosuppressed patients, such as those with febrile neutropenia or undergoing hematopoietic stem cell transplantation.
5.  **Chromomycosis**: Used as an alternative to itraconazole.

#### **Pharmacokinetics (ADME)**

| Parameter | Description |
| :--- | :--- |
| **Formulations** | Available as oral suspension, delayed-release tablets, and intravenous (IV) formulations. |
| **Absorption** | Bioavailability of the **oral suspension** (40 mg/mL) is highly dependent on a low gastric pH and is **significantly enhanced by fatty meals**. Delayed-release tablets and IV formulations offer more consistent bioavailability. |
| **Distribution** | Extremely large volume of distribution (331–1341 L) indicating extensive tissue penetration. High plasma protein binding (>98%). |
| **Metabolism** | Undergoes minimal CYP-mediated metabolism. The major metabolic pathway is hepatic **UDP glucuronidation**. *Note:* Systemic exposure is 4 times higher in homozygous CYP2C19 slow metabolizers. |
| **Elimination** | Excreted primarily unchanged in the feces (~80%, with 66% as unchanged drug). Less than 1% is excreted unchanged in urine. |
| **Half-life (t½)** | Long elimination half-life of **25 to 31 hours** (permits once or twice daily dosing after steady-state is reached). |

#### **Adverse Effects**
Posaconazole is generally well-tolerated, but adverse effects are common.
*   **Gastrointestinal (Most Common):** Nausea, vomiting, [[Chronic abdominal pain|abdominal pain]], and [[Epidemiology & control of acute diarrheal disease\|diarrhea]] (Note: diarrhea can reduce the drug's absorption by up to 37%).
*   **Central Nervous System:** Headache, dizziness, and drowsiness.
*   **Cardiovascular:** Prolongation of the [[QT interval]], potentially leading to [[cardiac arrhythmias]] (rare but serious).
*   **Hematologic:** [[Definition and Classification of Anemia|Anemia]] and [[neutropenia]] (rare).
*   **Hepatic:** Modest elevation of hepatic transaminases.

#### **Drug Interactions**
*   **CYP3A4 Inhibition:** Posaconazole is a potent inhibitor of the CYP3A4 isoenzyme. It significantly increases the plasma concentrations and toxicity of drugs metabolized by this pathway (e.g., [[tacrolimus]], [[cyclosporine]], statins).
*   **Gastric Acid Reducers:** Drugs that reduce gastric acidity (like [[cimetidine]], [[esomeprazole]], or other [[proton pump inhibitors]]) decrease the systemic exposure of the posaconazole oral suspension by 32% to 50%. These should be avoided or used with extreme caution when utilizing the suspension form. 

#### **Dosage and Administration**
*   *Oral Suspension:* Typically administered as 200 mg QID (four times a day) or 400 mg BD (twice a day) strictly **with meals** to ensure adequate absorption.
*   *Delayed-Release Tablets:* Do not require a strict fasting/fed state to the same extent as the suspension and achieve steady-state faster. 
*   No dose adjustment is required for renal impairment (the drug is not cleared by hemodialysis). A modest increase in drug concentration is seen in hepatic impairment.

> **Mnemonic for Posaconazole: POSA**
> **P** - **P**rophylaxis for neutropenic/immunocompromised patients
> **O** - **O**ral suspension needs fatty food & acid for absorption
> **S** - **S**alvage therapy for Mucormycosis
> **A** - **A**zole that strongly inhibits CYP3A4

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
