---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 748
---

# Inclisiran

### Classification and Overview
Inclisiran is a novel, first-in-class lipid-lowering agent belonging to the category of small interfering RNA ([[siRNA]]) drugs. It targets the production of the proprotein convertase subtilisin/kexin type 9 (PCSK9) enzyme and is utilized as a highly potent hypolipidemic drug to reduce circulating low-density lipoprotein cholesterol ([[Low Density Lipoprotein|LDL-C]]).

### Mechanism of Action
To understand the action of Inclisiran, it is essential to first understand the normal physiological role of the PCSK9 protein:
*   **Normal Physiology**: PCSK9 is synthesized by [[Bilirubin Metabolism\|hepatocytes]] and released into the [[Blood|blood plasma]]. It binds to LDL receptors on the surface of hepatocytes and targets them for lysosomal degradation. This prevents the recycling of LDL receptors, leading to higher levels of circulating LDL-C.
*   **Action of Inclisiran**: 
    *   Inclisiran enters the hepatocytes and acts intracellularly by binding to and cleaving the PCSK9 mRNA.
    *   By breaking down the PCSK9 mRNA, it halts the translation and synthesis of the PCSK9 protein at the genetic level.
    *   **Net Effect**: Without the PCSK9 protein to degrade them, the recycling and density of LDL receptors on the hepatocyte cell membrane drastically increase. This leads to enhanced hepatic uptake and clearance of circulating LDL-C, thereby lowering plasma lipid levels.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of Inclisiran: siRNA entry into hepatocyte -> degradation of PCSK9 mRNA -> inhibition of PCSK9 protein synthesis -> upregulation of LDL receptors on hepatocyte surface -> decreased plasma LDL-C

### Comparison with other PCSK9 Inhibitors
While standard PCSK9 inhibitors like Evolocumab and Alirocumab are [[monoclonal antibodies]] that bind to and neutralize the already synthesized, circulating PCSK9 protein in the bloodstream, Inclisiran works upstream. As an siRNA, it completely prevents the liver from synthesizing the PCSK9 protein in the first place.

### Clinical Indications
According to contemporary lipid management guidelines, Inclisiran is primarily used for:
*   **Add-on Therapy**: Administered when patients have an inadequate response to maximum tolerated statin therapy (often evaluated alongside [[Ezetimibe]] or bile acid binding resins).
*   **High-Risk Patients**: Indicated for individuals with severe [[hypercholesterolemia]], including [[familial hypercholesterolemia]].
*   **Cardiovascular Protection**: Used in patients with clinical atherosclerotic cardiovascular disease (ASCVD) who require further lowering of LDL-C to prevent secondary events like [[Myocardial Infarction)|myocardial infarction]] or [[Stroke and Rheumatic Heart Disease|stroke]].

### Advantages
*   **Long Duration of Action**: Because it works at the mRNA level to silence protein synthesis, a single dose has a prolonged effect. 
*   **High Potency**: It induces a massive reduction in LDL-C levels, similar to PCSK9 monoclonal antibodies.

### Mnemonic
**INC**lisiran:
**I**nterferes with **N**ucleic acid (**mRNA**) to **C**ut down **PCSK9**.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
