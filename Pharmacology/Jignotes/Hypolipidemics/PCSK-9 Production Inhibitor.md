---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 747
---
# PCSK-9 Production Inhibitor

### PCSK-9 Production Inhibitor: [[Inclisiran]]

**Overview**
*   **Drug Name:** Inclisiran
*   **Drug Class:** Small interfering RNA ([[siRNA]]) / Hypolipidemic agent
*   **Molecular Target:** PCSK-9 mRNA (Messenger RNA for Proprotein Convertase Subtilisin/Kexin type 9)

**Mechanism of Action**
*   **Normal Physiology:** The PCSK-9 protein is synthesized by various tissues, primarily the liver, and is secreted into the bloodstream. It binds to LDL receptors on the surface of [[Bilirubin Metabolism\|hepatocytes]] and promotes their lysosomal degradation once the [[Low Density Lipoprotein|LDL]]-receptor complex is internalized. This prevents the recycling of LDL receptors to the cell membrane, limiting the liver's ability to clear [[Low-Density Lipoproteins\|low-density lipoprotein]] (LDL) from the blood.
*   **Pharmacological Action:** Inclisiran is a synthetically engineered small interfering RNA (siRNA). Once taken up by hepatocytes, it specifically binds to and degrades PCSK-9 mRNA.
*   **Resultant Effect:** The breakdown of the mRNA halts the translation and synthesis (production) of the PCSK-9 protein. The subsequent long-lasting reduction in PCSK-9 levels allows more LDL receptors to escape destruction and recycle back to the hepatocyte cell surface. This drastically enhances the clearance of LDL from the plasma, leading to a profound decrease in circulating [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] (LDL-C).

> [!warning] Diagram Alert
> flowchart showing the normal pathway of ldl receptor degradation by pcsk-9 compared to the intracellular site of action of inclisiran breaking down pcsk-9 mrna inside the hepatocyte

**Clinical Indications**
*   Used as an adjunct therapy in the management of Primary hypercholesterolemia and [[Familial hypercholesterolemia]].
*   Prescribed for patients who have an inadequate reduction in LDL-C despite being on a maximally tolerated dose of [[HMG-CoA Reductase Inhibitors|Statins]] (with or without [[Ezetimibe]]).

**Comparison: PCSK-9 Production Inhibitors vs. PCSK-9 Antibodies**
While both classes ultimately achieve the same therapeutic goal (lowering LDL-C via [[High Density Lipoprotein|LDL receptor]] up-regulation), their molecular approach and targets are distinct:

| Feature | PCSK-9 Production Inhibitor | PCSK-9 Monoclonal Antibodies |
| :--- | :--- | :--- |
| **Examples** | Inclisiran | Evolocumab, Alirocumab |
| **Molecule Type** | Small interfering RNA (siRNA) | [[Monoclonal antibodies]] |
| **Mechanism** | Breaks down PCSK-9 mRNA, preventing protein synthesis | Directly binds to and inactivates circulating PCSK-9 protein |
| **Site of Action** | Intracellular (within hepatocytes) | Extracellular (within [[Blood\|blood plasma]]) |

**Mnemonic to remember PCSK-9 targeting drugs**
**"ALi and EVo INCLude less cholesterol"**
*   **ALi** = Alirocumab (Antibody)
*   **EVo** = Evolocumab (Antibody)
*   **INCLude** = Inclisiran (Production Inhibitor - siRNA)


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
