---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1116
---
# Pibrentasvir

*Note: While the core mechanism and drug classification of pibrentasvir are derived from the provided sources, detailed clinical pharmacology, pan-genotypic indications, and adverse effect profiles of pibrentasvir included below are not from the given sources. You may want to independently verify that information.*

### Overview of Pibrentasvir
Pibrentasvir is a highly potent Direct-Acting Antiviral (DAA) medication utilized specifically in the treatment of Hepatic Viral Infections, predominately the [[Hepatitis C|Hepatitis C virus]] (HCV). It is almost exclusively co-formulated with another antiviral agent, [[Glecaprevir]], to ensure high efficacy and prevent the development of viral resistance.

### Mechanism of Action
Pibrentasvir belongs to a specific class of DAAs known as [[NS5A inhibitors]].
*   **Target:** It directly targets the NS5A protein, a non-structural zinc-binding and proline-rich phosphoprotein essential for both viral RNA replication and virion assembly.
*   **Action:** NS5A inhibitors specifically work to inhibit the formation of host-derived proteins that create a membranous web inside the hepatocyte. This membranous web normally serves as a crucial structural platform for [[Hepatitis B#Viral Replication|viral replication]].
*   *Outside Information*: By binding to domain 1 of the NS5A protein, pibrentasvir causes massive distortions in the replication complex, effectively shutting down the ability of the Hepatitis C virus to multiply and assemble new viral particles. 

> [!warning] Diagram Alert
> Flowchart illustrating the HCV life cycle within a hepatocyte and the specific intracellular targets of Direct-Acting Antivirals including NS5A (Pibrentasvir), NS3/4A (Glecaprevir), and NS5B inhibitors.

### Clinical Formulation and Uses
*   **Combination Therapy:** Pibrentasvir is administered as a fixed-dose combination therapy: Glecaprevir/pibrentasvir.
*   **Therapeutic Indication:** It is indicated for the curative treatment of Hepatitis C.
*   *Outside Information (Clinical Utility)*: The Glecaprevir/pibrentasvir combination is a pan-genotypic regimen, meaning it is highly effective against all 6 major HCV genotypes (Genotypes 1-6). It is notably one of the few regimens uniquely safe and recommended for patients with severe renal impairment, including those with [[Chronic renal failure|end-stage renal disease]] (ESRD) requiring dialysis.

### Pharmacological Context: Hepatitis C Drug Targets
To fully understand how Pibrentasvir fits into HCV management, it must be compared to its companion drugs. Modern HCV therapy utilizes combinations of DAAs attacking different stages of the virus life cycle to prevent resistance.

| Drug Class | Target | Mechanism of Action |
| :--- | :--- | :--- |
| **NS5A inhibitors** *(e.g., Pibrentasvir)* | NS5A protein | Inhibits the formation of the membranous web which serves as a platform for viral replication. |
| **NS3/NS4A protease inhibitors** *(e.g., Glecaprevir)* | NS3/NS4A protease | Prevents processing of the single polyprotein encoded by HCV RNA into individually active functional proteins. |
| **NS5B polymerase inhibitors** *(e.g., Sofosbuvir)* | [[NS5B polymerase and its inhibitors#NS5B Polymerase\|NS5B polymerase]] | Acts directly on the [[Inhibitors of RNA Synthesis\|RNA polymerase]] responsible for driving HCV replication. |

### Adverse Effects and Drug Interactions *(Outside Information)*
While DAAs are revolutionary for their safety profile compared to older interferon-based regimens, some considerations remain:
1.  **Common Adverse Effects:** Generally mild and self-limiting. The most frequent include headache, fatigue, and nausea.
2.  **Drug Interactions:** Pibrentasvir is a substrate of P-glycoprotein (P-gp) and the CYP3A4 enzyme pathway. 
    *   **Contraindications:** Co-administration with strong CYP3A4 inducers (like rifampin, carbamazepine, or St. John's wort) can significantly decrease the plasma concentrations of pibrentasvir, leading to virologic failure.
    *   **Statins:** Caution is required when using certain cholesterol-lowering statins, as Glecaprevir/pibrentasvir can increase statin plasma levels, raising the risk of [[Muscular Dystrophy|myopathy]].

### Memory Aids & Mnemonics

**1. DAA Suffix Rule (The "Vowel" Rule)**
*   "-**A**svir" = NS5**A** inhibitor (e.g., Pibrent**asvir**)
*   "-B**u**vir" = NS5**B** polymerase inhibitor (e.g., Sofosb**u**vir)
*   "-P**re**vir" = **PR**otease inhibitor (NS3/4A) (e.g., Glecap**re**vir)

**2. Visualizing Pibrentasvir's Mechanism**
*   "**Pib**rentasvir prevents the **spider** (HCV) from building its **web** (membranous web for replication)."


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
