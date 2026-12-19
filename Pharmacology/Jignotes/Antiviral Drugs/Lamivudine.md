---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1105
---

# Lamivudine

### Lamivudine (3TC)

**Drug Class & Profile**
*   **Classification:** Nucleoside Reverse Transcriptase Inhibitor (NRTI). 
*   **Chemical Nature:** Synthetic cytosine analog / deoxycytidine analogue.
*   **Antiviral Spectrum:** Potent activity against both [[Human Immunodeficiency Virus]] (HIV) and [[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV).

---

### Mechanism of Action
Lamivudine acts as a prodrug that requires intracellular activation to exert its antiviral effects.
1.  **Entry and Activation:** Enters the host cell via passive diffusion and is sequentially phosphorylated by host cellular enzymes into its active form, lamivudine 5′-triphosphate.
2.  **Target Inhibition:** The active triphosphate form competitively inhibits viral enzymes: HIV reverse transcriptase and HBV RNA-dependent DNA polymerase.
3.  **Chain Termination:** It lacks a 3′-hydroxyl group; thus, its incorporation into the nascent proviral DNA results in premature chain termination, halting viral replication.
4.  **Host Safety:** Demonstrates low affinity for human DNA polymerases (e.g., mitochondrial DNA polymerase), which explains its highly favorable safety profile and low host toxicity.

> [!warning] Diagram Alert
> Flowchart demonstrating the intracellular phosphorylation of Lamivudine to its triphosphate form and its subsequent incorporation into growing viral DNA by reverse transcriptase leading to chain termination

---

### Pharmacokinetics (ADME)

| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | High oral bioavailability; rapidly absorbed. |
| **Distribution** | Penetrates tissues well; freely crosses the placenta into the fetal circulation. |
| **Half-life (t½)** | **Plasma t½:** 6–8 hours. <br> **Intracellular t½:** Much longer (> 12 hours), which permits once or twice-daily dosing. Intracellular t½ is longer in HBV-infected cells than in HIV-infected cells. |
| **Metabolism & Excretion** | Mostly excreted unchanged in the urine. |
| **Organ Impairment** | Can be safely used in hepatic insufficiency. Dose adjustment is strictly recommended for patients with a creatinine clearance < 50 mL/min. |

---

### Clinical Uses & Dosing

#### 1. HIV Infection
*   **Role:** Essential backbone component of first-line Highly Active Antiretroviral Therapy (HAART) triple-drug regimens (WHO and NACO guidelines).
*   **Combinations:** Synergizes well with other NRTIs. Commonly co-formulated with [[Zidovudine]], [[Tenofovir]], or [[Abacavir]], along with NNRTIs (e.g., [[Efavirenz]]) or Integrase Inhibitors (e.g., [[Dolutegravir]]).
*   **Post-Exposure Prophylaxis (PEP):** Standard adult PEP regimen utilizes Tenofovir (300 mg) + Lamivudine (300 mg) + Dolutegravir (50 mg) for 28 days.
*   **Standard HIV Dose:** 150 mg BD (twice daily) or 300 mg OD (once daily).

#### 2. [[Hepatitis B|Chronic Hepatitis B]]
*   **Role:** Historically used to suppress HBV DNA, normalize aminotransferases, and improve hepatic histology. 
*   **Limitation:** The rate of HBV resistance is exceptionally high following long-term monotherapy; therefore, it is no longer recommended in current first-line hepatitis B guidelines.
*   **Standard HBV Dose:** 100 mg OD. 
*   **Pediatric HBV Dose (2-17 years):** 3 mg/kg/day (maximum 100 mg/day).

---

### Adverse Effects & Toxicity
Lamivudine is widely considered one of the least toxic antiretroviral drugs.
*   **Common/Mild Effects:** Headache, fatigue, nausea, anorexia, rashes, and abdominal pain.
*   **Rare Effects:** [[Acute Pancreatitis|Pancreatitis]] (more frequently reported in pediatric patients) and [[Inherited Peripheral Neuropathy\|peripheral neuropathy]].
*   **High Dose Effects:** [[Neutropenia]].
*   **Notable Absences:** Does *not* typically cause the severe hematological toxicity seen with Zidovudine, and nephrotoxicity is uncommon.
*   **Critical Warning:** In patients co-infected with HIV and HBV, **abrupt discontinuation** of Lamivudine can trigger a massive rebound in HBV replication, leading to acute, life-threatening hepatitis flares.

---

### Viral Resistance
*   Develops rapidly via point mutations in the viral polymerase enzymes.
*   **M184V mutation:** A single-amino-acid substitution (M184V or M184I) in the reverse transcriptase gene causes high-level resistance, reducing in vitro sensitivity by up to 1000-fold.
*   **Clinical Advantage of M184V:** Interestingly, the M184V mutation partially impairs viral fitness and remarkably **restores susceptibility** to Zidovudine in previously Zidovudine-resistant HIV strains, and partially restores susceptibility to Tenofovir. This forms the pharmacological basis for combining Lamivudine with Zidovudine or Tenofovir.
*   Cross-resistance is commonly seen with the cytidine analogue [[Emtricitabine]].

---

### Mnemonic for Lamivudine (3TC)
**"L-A-M-I-V-U-D-I-N-E"**
*   **L**ow toxicity profile (one of the safest NRTIs)
*   **A**ctive against both HIV and HBV
*   **M**184V mutation causes high-level resistance (but restores Zidovudine sensitivity)
*   **I**ntracellular half-life is long (>12 hrs), allowing OD/BD dosing
*   **V**ery low affinity for human DNA polymerase (spares host cells)
*   **U**rine excretion (primarily unchanged)
*   **D**ose adjustment mandatory in renal failure (ClCr < 50 mL/min)
*   **I**ncorporation into viral DNA causes chain termination
*   **N**o hematological toxicity (unlike Zidovudine)
*   **E**xacerbation of Hepatitis B if abruptly withdrawn in co-infected patients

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
