---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1139
---

# Lopinavir

### Class and Overview
Lopinavir is a potent antiretroviral agent belonging to the class of [[Protease inhibitors]] (PIs). It is utilized exclusively in combination with [[Ritonavir]] (formulated as LPV/r) for the management and treatment of [[HIV  AIDS|HIV infection]].

> [!warning] Diagram Alert
> mechanism of action of human immunodeficiency virus protease inhibitors blocking the maturation of viral particles

### Mechanism of Action
*   **Target:** Lopinavir selectively binds to the active site of the HIV protease enzyme. 
*   **Viral Replication Cycle:** HIV protease is an aspartic protease responsible for cleaving the large viral polyprotein into functional structural proteins and essential enzymes (including [[reverse transcriptase]] and integrase).
*   **Result:** By interfering with this late step of the viral replication cycle (maturation), Lopinavir ensures that infected cells produce immature, non-infectious viral progeny, halting further rounds of infection.
*   **Activation:** Unlike [[nucleoside reverse transcriptase inhibitors]], Lopinavir does not require intracellular activation via phosphorylation.

### Pharmacokinetic Boosting (The LPV/r Formulation)
Lopinavir is almost exclusively administered as a fixed-dose combination with a low, subtherapeutic dose of Ritonavir (typically 90% Lopinavir + 10% Ritonavir). 
*   **Mechanism of Boosting:** Ritonavir is a potent inhibitor of the CYP3A enzyme system. It inhibits the CYP3A-dependent metabolism of Lopinavir in both the gut and the liver.
*   **Clinical Benefit:** This "pharmacokinetic boosting" profoundly enhances the bioavailability of Lopinavir, increases its plasma concentrations by 50- to 100-fold, extends its elimination half-life, and reduces the pill burden for the patient.

### Pharmacokinetics Profile
| Parameter | Value / Characteristics |
| :--- | :--- |
| **Oral Bioavailability** | Absolute bioavailability is unknown, but relative bioavailability significantly increases with a high-fat meal. |
| **Protein Binding** | 98–99% bound to plasma proteins. |
| **Metabolism** | Extensively metabolized by the liver, primarily by CYP3A4. It induces its own metabolism (autoinduction). |
| **Clearance** | 1.2 mL/min/kg. |
| **Volume of Distribution** | 0.6 L/kg. |
| **Half-life (t½)** | 5.3 ± 2.5 hours. |
| **Time to Peak (Tmax)** | 4.4 ± 2.4 hours. |
| **Excretion** | <3% excreted unchanged in the urine. |

### Adverse Effects
The adverse effects of Lopinavir/Ritonavir therapy include:
*   **Gastrointestinal and Neurological:** Nausea, abdominal pain, loose motions, asthenia, headache, dizziness, and limb or facial tingling/numbness.
*   **Metabolic Complications:** As with many Protease inhibitors, long-term use is strongly associated with:
    *   **Lipodystrophy:** Abnormal fat redistribution manifesting as abdominal obesity, a "buffalo hump," and wasting of the face and limbs.
    *   **Dyslipidaemia:** Markedly raised triglycerides and cholesterol levels (often requiring dietary lipid restriction).
    *   **Insulin resistance:** Potential exacerbation or precipitation of [[diabetes mellitus]].
*   **Renal:** Associated with the formation of renal stones.

### Drug Interactions
*   **CYP3A4 Inhibition:** Lopinavir/Ritonavir acts as a potent inhibitor of CYP3A4. It interacts with numerous medications metabolized by this pathway, necessitating extreme caution and dose adjustments.
*   **Contraindicated Inducers:** Metabolism of Lopinavir is highly induced by drugs such as [[Rifampin]] (used for [[tuberculosis]]). Co-administration renders the Protease inhibitors ineffective and is generally contraindicated or requires complex dose modifications.

### Therapeutic Uses
*   **Second-Line ART:** Lopinavir is typically avoided in first-line Antiretroviral therapy regimens to preserve future options. It is often reserved for comprehensive second-line regimens in patients who have failed initial therapy (e.g., combined with [[Zidovudine]] and [[Lamivudine]]).
*   **[[Measles containing vaccine#Post-Exposure Prophylaxis|Post-exposure prophylaxis]] (PEP):** Utilized in alternative PEP regimens for occupational or non-occupational exposure if the preferred regimen (containing [[Dolutegravir]]) is unavailable or contraindicated. The recommended alternate regimen is [[Tenofovir]] + Lamivudine + Lopinavir/Ritonavir.

### Mnemonic
To remember the key profile of **LOPINAVIR**:
**L** - **Lipodystrophy** (buffalo hump, truncal obesity)
**O** - **Oral** bioavailability boosted by high-fat meals
**P** - **Protease inhibitors**
**I** - **Insulin resistance** (Watch out for diabetes!)
**N** - **Nausea** & Neurological tingling
**A** - **Autoinduction** (induces its own metabolism)
**V** - **Viral immaturity** (blocks maturation of viral particles)
**I** - **Inhibits CYP3A4** (due to ritonavir boosting)
**R** - **Ritonavir** required & **Renal stones** risk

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
