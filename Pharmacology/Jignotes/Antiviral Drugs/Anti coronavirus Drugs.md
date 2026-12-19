---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1118
---

# Anti coronavirus Drugs

### Pharmacotherapy of COVID-19

[[COVID-19]] is a severe viral infection caused by the novel SARS-CoV-2, an obligate intracellular parasite that predominantly affects the respiratory tract. Because of the rapid clinical progression from viral replication to a hyperinflammatory state (often termed a cytokine storm), the pharmacological management incorporates antiviral drugs, [[immunosuppressants]], and [[anticoagulants]] tailored to the severity of the disease.

> [!warning] Diagram Alert
> flowchart showing the clinical progression of COVID-19 from the early viral replication phase to the late hyperinflammatory phase with corresponding pharmacological interventions at each stage

### Treatment Protocols Based on Disease Severity

Clinical management of COVID-19 categorizes patients into mild, moderate, and severe groups, applying specific pharmacotherapeutic regimens for each.

| Disease Severity | Antiviral Therapy | Immunosuppression | Anticoagulation |
| :--- | :--- | :--- | :--- |
| **Mild** | **Hydroxychloroquine (HCQS):** 400 mg BD (day 1) → 200 mg BD (next 4 days) <br> *OR* <br> **Favipiravir:** 1800 mg BD (day 1) → 800 mg BD (next 6 days) <br> *OR* <br> **[[Ivermectin]]:** 12 mg OD (3 days) + **[[Doxycycline]]:** 100 mg BD (5 days) | Generally not required unless progressing. | Not routinely indicated. |
| **Moderate** | **[[Remdesivir]]:** IV 200 mg (day 1) → 100 mg daily (next 4 days) <br> *OR* <br> **Hydroxychloroquine** if Remdesivir is unavailable. | **Methylprednisolone:** 0.5–1 mg/kg <br> *OR* <br> **[[Dexamethasone]]:** 0.1–0.2 mg/kg <br> (Given for 3–5 days) | **Enoxaparin:** 40 mg SC for 7 days (if necessitated by X-ray or D-dimer levels). |
| **Severe** | **Remdesivir:** IV 200 mg (day 1) → 100 mg daily (next 4 days). <br> *Note: Avoid combining Remdesivir + HCQS.* | **Methylprednisolone:** 0.5–1 mg/kg <br> *OR* <br> **Dexamethasone:** 0.1–0.2 mg/kg <br> (Given for 3–5 days) <br><br> **Biologics:** <br> **Tocilizumab:** 8 mg/kg IV infusion over 1 hr. Repeat after 12–24 hr if needed. <br> *OR* <br> **Itolizumab:** 1.6 mg/kg IV (1st dose) → 0.8 mg/kg weekly infusion if required. | **Enoxaparin:** 1 mg/kg SC twice daily. |

### Specific Antiviral Agents for SARS-CoV-2

#### 1. Remdesivir
*   **Mechanism of Action:** Remdesivir is a nucleotide prodrug (specifically a phosphoramidate prodrug of a pyrrolo-triazin-amino adenine C-nucleoside). Intracellularly, it acts as a broad-spectrum inhibitor of the viral RNA-dependent RNA polymerase, terminating viral RNA chain elongation.
*   **Clinical Use:** The primary antiviral of choice for moderate to severe COVID-19 requiring hospitalization.
*   **Important Precaution:** Concurrent use of Remdesivir and Hydroxychloroquine should be avoided due to potential antagonism or combined toxicities.

#### 2. Oral Antivirals and Repurposed Agents
*   **Favipiravir:** An oral antiviral utilized for mild cases to inhibit viral replication early in the disease course. 
*   **Hydroxychloroquine (HCQS):** An antimalarial agent repurposed for mild to moderate cases. It alters intracellular pH, potentially hindering viral entry and endosomal fusion.
*   **Ivermectin + Doxycycline:** Often used as a synergistic combination in mild outpatient settings to reduce viral loads and provide mild anti-inflammatory properties.

> **Mnemonic:** To remember the oral options for **Mild** COVID-19, use **HIF**:
> **H**ydroxychloroquine
> **I**vermectin (+ Doxycycline)
> **F**avipiravir

### Immunomodulators and Monoclonal Antibodies
Severe COVID-19 is characterized by profound hyperinflammation driven by proinflammatory cytokines (such as PGE2 and interleukins), which heavily damage lung tissue and lead to [[acute respiratory distress syndrome]].

*   **Corticosteroids:** Dexamethasone and Methylprednisolone are the bedrock of therapy in hypoxic patients, dampening the immune overreaction and reducing mortality.
*   **Tocilizumab:** A monoclonal antibody that blocks the Interleukin-6 receptor (IL-6R). Given as a slow IV infusion to quickly arrest the cytokine storm.
*   **Itolizumab (Italizumab):** An alternative monoclonal antibody targeting the CD6 receptor on T-cells to curb the inflammatory cascade.
*   **Bamlanivimab / Etesevimab:** Neutralizing [[monoclonal antibodies]] targeting the spike protein to block viral attachment (used specifically for early-stage disease or post-exposure prophylaxis).

### Prophylaxis: COVID-19 Vaccines
Vaccination remains the most effective strategy against SARS-CoV-2. Modern platforms have bypassed traditional attenuated virus methods:

#### mRNA Vaccines
*   **Mechanism:** These utilize engineered mRNA that is enclosed within a lipid nanoparticle formulation. The lipid nanoparticle protects the unstable RNA from enzymatic degradation and facilitates its entry into the host's [[cytoplasm]].
*   Once inside, host ribosomes translate the mRNA into the SARS-CoV-2 spike protein, which triggers a robust adaptive immune response.

#### Adenovirus Vector Vaccines (e.g., Oxford/AstraZeneca Vaccine)
*   **Mechanism:** Employs a replication-deficient, safe adenovirus vector containing dsDNA encoding the SARS-CoV-2 spike protein. 
*   Once injected, the vector delivers the dsDNA to host [[Antigen Presenting Cells|antigen-presenting cells]], driving the expression of the spike protein.
*   **Administration:** Typically administered in two doses, 12 weeks apart, yielding an approximately 82% efficacy against severe or fatal infection. 
*   **Storage:** Advantageous for global distribution as it can be stored at standard refrigerator temperatures (+2 to +8°C).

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
