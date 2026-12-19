---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1151
---

# Bictegravir

Bictegravir is an antiretroviral agent utilized in the management and treatment of [[HIV  AIDS|HIV infection]]. Based on the provided sources, the detailed pharmacological profile (such as mechanism of action, pharmacokinetics, and specific adverse effects) of bictegravir is not extensively described; however, its primary clinical application relies on its inclusion in fixed-dose combination therapies. 

*(Note: The provided sources contain limited information on this specific drug. You may want to independently verify its complete pharmacological profile, including its classification as an integrase strand transfer inhibitor, from outside references).*

#### Clinical Formulations
In the treatment of HIV infection, bictegravir is not typically administered as a standalone agent but is utilized in fixed-dose combination regimens to ensure maximal viral suppression and prevent the emergence of drug resistance. It is co-formulated with the following antiretroviral drugs:

*   **With TAF and Emtricitabine:** Bictegravir is available in a co-formulation with tenofovir alafenamide (TAF) and [[emtricitabine]]. 
*   **With Cobicistat:** It is also noted to be available in co-formulations that include a tenofovir prodrug, emtricitabine, and the pharmacokinetic enhancer cobicistat.

> [!warning] Diagram Alert
> flowchart showing the co-formulations of bictegravir with other antiretroviral agents such as tenofovir alafenamide, emtricitabine, and cobicistat

#### Key Co-formulation Components
To understand the context of the drugs combined with bictegravir:
*   **Tenofovir alafenamide (TAF):** A nucleotide reverse transcriptase inhibitor (NRTI) prodrug that achieves high intracellular levels with lower systemic circulating concentrations, resulting in less renal and bone toxicity compared to tenofovir disoproxil fumarate (TDF).
*   **Emtricitabine:** A cytidine analogue and NRTI that is sequentially phosphorylated to its active triphosphate form to inhibit viral replication.
*   **Cobicistat:** A pharmacokinetic enhancer (booster) used to increase the systemic exposure of co-administered antiretroviral agents.

> **Mnemonic for Bictegravir Co-formulations:**
> **B**ictegravir's **T**eam **E**njoys **C**ombinations 
> **B** = Bictegravir
> **T** = Tenofovir alafenamide (TAF) / Tenofovir prodrug
> **E** = Emtricitabine
> **C** = Cobicistat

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
