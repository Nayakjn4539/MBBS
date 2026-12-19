---
status: pending
tags: []
subject: Biochemistry
topic: Hyperlipidemia
up: 431
---

# Corneal Arcus

### Definition and Overview
Corneal arcus (also known as *arcus senilis* when occurring in older adults) is a visible, opaque, grayish-white or yellowish ring situated at the periphery of the [[cornea]]. It is caused by the deposition of [[lipids]], primarily [[cholesterol]], into the corneal stroma. In the context of a younger patient, the presence of corneal arcus is a strong clinical indicator of underlying [[hypercholesterolemia]] and severe lipid metabolism disorders.

> [!warning] Diagram Alert
> an illustration of a human eye showing the classic grayish white opaque ring of corneal arcus surrounding the periphery of the cornea

### Biochemical and Pathophysiological Associations
The development of corneal arcus represents the extravasation and accumulation of circulating lipids in tissue. 

*   **Cholesterol vs. Triglycerides:** The presence of corneal arcus correlates strongly with elevated serum cholesterol levels (specifically [[Low-Density Lipoproteins|low-density lipoprotein]] or [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]]). It correlates *poorly* with elevated [[triglycerides]].
*   **Atherogenic Risk:** The same lipid deposition process occurring in the cornea also takes place within the intimal lining of blood vessels, driving [[atherosclerosis]]. Therefore, recognizing this sign is critical for identifying patients at high risk for coronary artery disease and premature myocardial infarction.

### Associated Hyperlipidemias
Corneal arcus is primarily associated with **Type II hyperlipoproteinemias** (according to the Fredrickson classification), which are characterized by significantly elevated levels of low-density lipoprotein.

| Hyperlipoproteinemia Type | Defect / Mechanism | Lipid Elevated | Associated Lipoprotein | Clinical Significance |
| :--- | :--- | :--- | :--- | :--- |
| **Type IIa** ([[Familial hypercholesterolemia]]) | Defective [[High Density Lipoprotein\|LDL receptor]] or mutation in [[Apolipoproteins\|Apo B-100]] | Cholesterol | Low-density lipoprotein (LDL) | Very high risk of premature atherosclerosis; severe corneal arcus, tendon xanthomas. |
| **Type IIb** (Familial combined hyperlipidemia) | Overproduction of Apo B-100 | Cholesterol and [[Triacylglycerols]] | Low-density lipoprotein (LDL) and Very low-density lipoprotein (VLDL) | Associated with corneal arcus and increased risk of coronary heart disease. |

### Co-existing Clinical Signs
When examining a patient with corneal arcus due to severe hyperlipidemia, a physician must actively look for other manifestations of lipid deposition in peripheral tissues:
*   **Tendon xanthomas:** Lipid nodules commonly found on the Achilles tendon and the extensor tendons of the hands.
*   **Tuberous xanthomas:** Yellowish plaques or nodules often located over the elbows and knees.
*   **[[High Density Lipoprotein|Xanthelasma]]:** Yellowish, cholesterol-rich deposits found just underneath the skin around the eyelids (periorbital skin).
*   **Valvular abnormalities:** Secondary to cholesterol deposition within the cardiac valves (e.g., aortic stenosis), frequently seen in homozygous Familial hypercholesterolemia.

### Mnemonic
To easily remember the clinical associations of this condition, use the mnemonic **ARCUS**:

*   **A** – **A**therosclerosis risk is high (coronary artery disease).
*   **R** – **R**ing of lipids at the corneal periphery.
*   **C** – **C**holesterol is the primary culprit (elevated LDL cholesterol, *not* triglycerides).
*   **U** – **U**sually seen in Type IIa and IIb [[hyperlipoproteinemia]].
*   **S** – **S**ign of Familial hypercholesterolemia (look for [[xanthomas]]).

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
