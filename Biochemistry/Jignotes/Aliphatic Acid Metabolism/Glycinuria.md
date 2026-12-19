---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 487
---
# Glycinuria

**Overview & Genetics**
* A rare [[Inborn errors of metabolism|inborn error of metabolism]] involving the transport of the aliphatic amino acid [[glycine]].
* **Inheritance pattern:** Usually described as an [[autosomal dominant]] condition, although some variants may present as an X-linked trait.

**Biochemical Defect & Pathophysiology**
* **Primary Defect:** Unlike most amino acid metabolic disorders, there is **no enzyme deficiency** in glycinuria. 
* The underlying pathology is a localized defect in the renal tubular reabsorption of glycine.
* Because the specific renal transporter fails to reabsorb glycine from the glomerular filtrate, the amino acid is spilled into the urine.

**Clinical & Laboratory Findings**

| Parameter | Finding in Glycinuria | Clinical Significance |
| :--- | :--- | :--- |
| **Plasma glycine / Serum glycine** | **Normal** | Proves the defect is strictly renal in origin rather than an "overflow" from a metabolic enzyme block. |
| **Urinary glycine** | **Markedly Elevated** | Ranges from 600 to 1000 mg/dL (Normal adult excretion is around 0.5 - 1 g/day). |
| **Urinary oxalate** | **Normal** | A highly tested point: despite the formation of stones, the actual total oxalate excretion levels remain within normal physiological limits. |
| **Renal complications** | **Oxalate renal stones** | Patients have a significantly increased tendency to form these stones due to the altered urinary environment. |

> [!warning] Diagram Alert
> Flowchart comparing normal renal reabsorption of glycine versus defective tubular transporter mechanism in glycinuria leading to oxalate stone formation

**Key Diagnostic Differentiators**
* **Glycinuria vs. Primary Hyperoxaluria:** It is critical to differentiate the two. In primary hyperoxaluria, there is a definitive enzyme defect (e.g., glycine transaminase or alanine-glyoxylate aminotransferase) causing massive overproduction and elevated urinary excretion of oxalate. In glycinuria, the urinary oxalate level is completely normal, but oxalate renal stones still form.
* **Glycinuria vs. Iminoglycinuria:** While both involve defective renal transport, iminoglycinuria is caused by a defect in the shared proton amino acid transporter (SLC36A2), leading to the simultaneous malabsorption and excretion of [[proline]], hydroxyproline, and glycine.

*Mnemonic for Glycinuria:*
**"GROSS"**
* **G**lycine is massive in the urine.
* **R**enal tubular reabsorption defect (Not an enzyme defect!).
* **O**xalate stones tend to form.
* **S**erum glycine levels are completely normal.
* **S**ecreted oxalate in urine is normal (don't get tricked!).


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
