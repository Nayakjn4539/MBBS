---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 679
---

# Indirect Thrombin Inhibitors

Indirect thrombin inhibitors are a major class of parenterally administered anticoagulants. Unlike direct thrombin inhibitors, these agents do not bind to coagulation factors directly. Instead, they produce their anticoagulant effect by binding to and dramatically enhancing the activity of the endogenous protease inhibitor antithrombin III (AT-III). 

> [!warning] Diagram Alert
> mechanism of action showing heparin binding to antithrombin III and subsequent inhibition of factor Xa and thrombin

### Classification of Indirect Thrombin Inhibitors
1. **Unfractionated heparin (UFH)**
2. **Low-molecular-weight heparins (LMWHs)**: Examples include enoxaparin, dalteparin, nadroparin, and reviparin.
3. **Synthetic pentasaccharide**: Fondaparinux.

### Mechanism of Action
All agents in this class exert their anticoagulant effects via antithrombin III.
*   **Unfractionated heparin (UFH):** UFH is a large, heterogeneous mixture of sulfated [[mucopolysaccharides]]. It binds to antithrombin III and causes a conformational change that accelerates its interaction with coagulation factors. Because of its large chain length, UFH acts as a scaffold that simultaneously binds both AT-III and [[Direct Thrombin Inhibitors\|thrombin]] (Factor IIa), inhibiting both [[Coagulation Cascade)|Factor Xa]] and thrombin equally.
*   **Low-molecular-weight heparins (LMWHs):** These are smaller fragments of heparin. They successfully bind AT-III to inhibit Factor Xa, but their chains are generally too short to bridge AT-III to thrombin. Thus, they preferentially inhibit Factor Xa over thrombin.
*   **Fondaparinux:** This is a synthetic molecule consisting only of the critical five-saccharide sequence required for AT-III binding. It exclusively and selectively inhibits Factor Xa and has zero effect on thrombin.

### Comparison of Agents

| Feature | Unfractionated heparin (UFH) | Low-molecular-weight heparins (LMWHs) | Fondaparinux |
| :--- | :--- | :--- | :--- |
| **Size** | Large (15,000 Daltons) | Smaller (4,000-5,000 Daltons) | Smallest (Pentasaccharide) |
| **Target Inhibition** | Factor Xa and thrombin (equal) | Predominantly Factor Xa | Exclusively Factor Xa |
| **Route of Administration** | IV or Subcutaneous (SC) | Subcutaneous (SC) | Subcutaneous (SC) |
| **Bioavailability** | Low and variable | High (~90%) | Very High (100%) |
| **Half-life** | Short (1-2 hours) | Longer (3-6 hours) | Longest (17 hours, once-daily) |
| **Clearance** | Reticuloendothelial system / Macrophages | Renal | Renal |
| **Use in Renal Failure** | Safe (drug of choice) | Avoid or dose-reduce | Contraindicated |
| **Monitoring Required?** | Yes, strict monitoring | Usually None | None |
| **Monitoring Test** | Activated partial thromboplastin time (aPTT) | Anti-Factor Xa activity (if needed) | Not applicable |
| **Risk of HIT** | Highest | Low | Zero |

### Clinical Indications
*   **Treatment and Prophylaxis of [[Venous Thromboembolism]] (VTE):** First-line for the prevention and treatment of [[deep vein thrombosis]] (DVT) and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] (PE) in surgical and immobilized patients. LMWHs are preferred for routine prophylaxis.
*   **Acute Coronary Syndromes (ACS):** Used in the management of unstable angina, non-ST-segment elevation myocardial infarction (NSTEMI), and ST-segment elevation myocardial infarction (STEMI) alongside antiplatelet drugs.
*   **Pregnancy:** Both UFH and LMWH are safe because their large molecular weight and negative charge prevent them from crossing the placental barrier. LMWH is preferred for prophylaxis.
*   **Medical Procedures:** To prevent clotting during haemodialysis and [[cardiopulmonary bypass]] (UFH is preferred due to rapid onset, short duration, and easy reversibility).

### Adverse Effects
1. **Bleeding:** The most common and major complication. Incidence is highest with UFH.
2. **Heparin-induced thrombocytopenia (HIT):** A potentially life-threatening, immune-mediated prothrombotic state caused by IgG antibodies directed against the heparin-platelet factor 4 complex. This leads to paradoxical platelet activation and widespread thrombosis despite low platelet counts.
3. **[[Osteoporosis]]:** Specifically associated with long-term use (usually >3-6 months) of UFH. LMWHs carry a much lower risk.
4. **[[Hyperkalemia]]:** Occurs due to the suppression of [[aldosterone]] synthesis by heparin.
5. **Alopecia** and hypersensitivity reactions.

**Mnemonic for Heparin Side Effects:** **HOT**
*   **H**yperkalemia / **H**air loss (Alopecia)
*   **O**steoporosis
*   **T**hrombocytopenia (HIT)

### Reversal Agent (Antidote)
In the event of severe bleeding or an overdose, the specific antidote used is **protamine sulfate**.
*   **Mechanism:** It is a highly basic, positively charged peptide (derived from salmon sperm) that binds directly to the strongly acidic, negatively charged heparin to form an inactive stable salt complex.
*   **Efficacy:** 
    *   Provides full reversal for UFH.
    *   Provides only partial reversal for LMWHs.
    *   It is completely ineffective against fondaparinux.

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
