---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1075
---

# Voriconazole

**Voriconazole** is a broad-spectrum, synthetic, second-generation **triazole antifungal** agent. It is a derivative of **[[fluconazole]]** with enhanced in vitro activity, an expanded spectrum, and a unique pharmacokinetic and adverse effect profile.

#### Mechanism of Action
*   Like other **[[azoles]]**, voriconazole exerts its fungistatic and fungicidal effects by inhibiting the fungal cytochrome P450 enzyme **14-alpha-demethylase**.
*   This enzyme is responsible for the conversion of **lanosterol** to **[[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]]**, a vital structural component of the **fungal cell membrane**. 
*   The depletion of ergosterol and the accumulation of toxic sterol intermediates lead to increased membrane permeability, disruption of membrane-bound enzymes, and ultimately fungal cell death.

> [!warning] Diagram Alert
> flow chart illustrating the ergosterol biosynthesis pathway highlighting the specific step where 14-alpha-demethylase is inhibited by voriconazole

#### Spectrum of Activity and Clinical Indications
Voriconazole is a highly potent agent and is considered the standard of care for several severe, life-threatening **systemic mycoses**.

| Clinical Indication | Role of Voriconazole |
| :--- | :--- |
| **[[Aspergillosis\|Invasive Aspergillosis]]** | **Drug of Choice (First-line)**. It has demonstrated superior efficacy and survival benefits compared to **[[amphotericin B]]**. |
| **Candidemia** and **[[Invasive Candidiasis]]** | Effective alternative for non-neutropenic patients; active against many fluconazole-resistant strains of *Candida species*. |
| **Esophageal Candidiasis** | Approved as a primary treatment or step-down oral therapy. |
| **[[Fusariosis]]** (infection by *Fusarium species*) | Used as salvage therapy for refractory cases. |
| **Scedosporiosis** (infection by *Scedosporium apiospermum*) | Used as salvage therapy. |
| **Febrile Neutropenia** | Used as empirical antifungal therapy in patients with persistent fever unresponsive to broad-spectrum antibacterial agents. |

#### Pharmacokinetics (ADME)
The pharmacokinetic profile of voriconazole is complex and requires careful clinical management due to its non-linear absorption and clearance.

*   **Absorption:**
    *   Highly bioavailable (**96%**) via the oral route.
    *   **Food Effect:** High-fat meals significantly reduce bioavailability and peak plasma concentrations. *Clinical Pearl: Oral doses must be administered 1 hour before or 1 hour after meals.*
*   **Distribution:**
    *   High volume of distribution (4.6 L/kg) indicating extensive tissue penetration.
    *   Penetrates well into the **[[cerebrospinal fluid]]** (CSF) and brain, making it useful for central nervous system fungal infections.
*   **Metabolism:**
    *   Undergoes extensive hepatic metabolism primarily by **CYP2C19** and **CYP2C9**, with a minor role by **CYP3A4**.
    *   **Non-linear Pharmacokinetics:** In adults, increasing the dose leads to a disproportionate (greater-than-linear) increase in systemic exposure. 
    *   **Genetic Polymorphism:** Variations in the CYP2C19 gene cause massive inter-individual variability. Approximately 20% of the Asian population are homozygous poor metabolizers (resulting in up to 4-fold higher drug exposure) compared to ~2% in Caucasian and African American populations.
*   **Excretion:**
    *   Elimination half-life is approximately 6 hours.
    *   Less than 2% of the active parent drug is excreted unchanged in the urine.

#### Route-Specific Toxicity and Organ Impairment
*   **Renal Impairment:** The intravenous (IV) formulation of voriconazole contains an excipient vehicle known as **sulfobutyl ether beta-cyclodextrin** (SBECD) which solubilizes the drug.
    *   SBECD is cleared by the kidneys and can accumulate in patients with **[[Acute renal failure|renal failure]]**.
    *   If **creatinine clearance** (CrCl) is < 50 mL/min, the IV formulation should be used with extreme caution. The **oral formulation is preferred** since it does not contain SBECD.
*   **Hepatic Impairment:** In patients with mild-to-moderate **cirrhosis** (Child-Pugh Class A and B), the standard loading dose is given, but the maintenance dose should be reduced by 50%.

#### Adverse Effects
Voriconazole is generally well-tolerated but carries a unique side-effect profile compared to other azoles.

*   **Visual Disturbances:** Transient visual changes (photophobia, altered color perception, blurred vision, or visual hallucinations) occur in ~30% of patients. These usually happen 30 minutes after a dose (especially IV), are most prominent during the first week of therapy, and diminish over time.
*   **Hepatotoxicity:** Elevated transaminases, bilirubin, and alkaline phosphatase. Can rarely progress to severe hepatic failure. Routine liver function monitoring is mandatory.
*   **Cardiovascular:** **QTc prolongation**, which can predispose patients to life-threatening arrhythmias like **torsades de pointes**.
*   **Dermatological:** Skin rash (in ~6% of patients) and severe photosensitivity. Rarely progresses to **[[Stevens-Johnson syndrome]]**. 
*   **Infusion Reactions:** Anaphylactoid reactions can occur with the first IV infusion.
*   **Teratogenicity:** Contraindicated in pregnancy due to risk of fetal harm.

> **Mnemonic for Voriconazole Adverse Effects: "VORI"**
> **V** – **V**isual changes & hallucinations
> **O** – **O**ut of rhythm (**QTc prolongation**)
> **R** – **R**ash & Renal caution (IV form)
> **I** – **I**ncreased LFTs (**Hepatotoxicity**)

#### Drug Interactions
Voriconazole is a potent inhibitor of multiple hepatic cytochromes, notably **CYP3A4**, **CYP2C9**, and **CYP2C19**.
*   It significantly increases the plasma concentrations of drugs metabolized by these pathways, such as **statins**, **[[cyclosporine]]**, **[[tacrolimus]]**, **[[Warfarin Sodium|warfarin]]**, and certain **oral hypoglycemics**.
*   Conversely, strong CYP inducers (e.g., **[[rifampin]]**, **[[carbamazepine]]**, **phenobarbital**) drastically reduce voriconazole levels, potentially leading to clinical failure.

#### Dosing & Therapeutic Drug Monitoring (TDM)
*   **Loading Dose:** Treatment is usually initiated with an IV loading dose (e.g., 6 mg/kg every 12 hours for 2 doses) to quickly achieve steady-state concentrations, followed by a maintenance dose (e.g., 3 to 4 mg/kg IV every 12 hours, or 200 mg orally every 12 hours).
*   **Therapeutic Drug Monitoring (TDM):** Highly recommended due to non-linear kinetics and variable metabolism. Target trough serum concentrations between **1 to 5 mg/L** are associated with maximal efficacy and minimal neuro/hepatotoxicity. 
*   *Pediatric note:* Children eliminate voriconazole more rapidly than adults and have highly unpredictable plasma levels, making TDM especially critical in the pediatric population.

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
