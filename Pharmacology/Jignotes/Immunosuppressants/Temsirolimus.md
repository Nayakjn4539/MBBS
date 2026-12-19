---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1325
---
# Temsirolimus

### Classification and Chemistry
Temsirolimus is a water-soluble ester analogue of [[sirolimus]] (also known as rapamycin). It belongs to the class of antineoplastic and immunosuppressive drugs known as mTOR inhibitors (mammalian target of rapamycin inhibitors). 

### Mechanism of Action
Temsirolimus acts as a prodrug and exerts its effects through the following sequence:
1. **Conversion:** Following intravenous administration, temsirolimus is extensively converted in the body to its major active metabolite, sirolimus. 
2. **Target Inhibition:** Both the parent drug (temsirolimus) and the active metabolite (sirolimus) bind to intracellular proteins and potently inhibit mTOR kinase activity.
3. **Effect:** By inhibiting the mTOR pathway, the drug blocks downstream signaling necessary for cell cycle progression, thereby suppressing cellular proliferation, angiogenesis, and tumor growth.

> [!warning] Diagram Alert
> Flowchart illustrating the administration of Temsirolimus, its enzymatic conversion in the liver to Sirolimus, and the subsequent binding to and inhibition of the mTOR kinase complex leading to cell cycle arrest.

### Therapeutic Indications
Temsirolimus is primarily approved and utilized in the field of oncology for the treatment of specific malignancies:
*   **Advanced renal cell carcinoma** (Primary indication).
*   **Refractory mantle cell lymphoma**.
*   **Advanced hormone receptor positive breast cancer** (specifically HER2 negative; an indication shared among mTOR inhibitors).

### Pharmacokinetics
The pharmacokinetic profile of temsirolimus involves significant protein binding and hepatic metabolism.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Administration Route** | Intravenous (IV) only. |
| **Distribution & Binding** | Partitions extensively into blood cells; a major fraction of both temsirolimus and sirolimus in plasma is heavily bound to [[plasma proteins]]. |
| **Metabolism** | Undergoes oxidative metabolism in the liver, primarily mediated by the CYP3A4 isoenzyme. |
| **Active Metabolite** | Rapidly converted to sirolimus, which drives the majority of the therapeutic effect. The blood area under the curve (AUC) of sirolimus is approximately 3-fold higher than that of the parent drug. |
| **Half-Life (t½)** | The t½ of temsirolimus is approximately 13 to 30 hours, while its active metabolite sirolimus has a significantly longer t½ of roughly 60 hours. |

### Dosage and Administration
*   **Standard Dosage:** The recommended dose is **25 mg** administered weekly via slow intravenous infusion.
*   **Commercial Preparation:** Available under the brand name **TORISEL** (25 mg/vial injection). 

### Drug Interactions
Because temsirolimus relies on CYP3A4 for oxidative metabolism, it has significant drug-interaction potential:
*   **CYP3A4 Inducers:** Can accelerate the metabolism of the drug, leading to subtherapeutic plasma levels.
*   **CYP3A4 Inhibitors:** Can decrease clearance, potentially elevating plasma concentrations of temsirolimus and sirolimus, leading to increased toxicity.

---
**Mnemonic to remember key features of Temsirolimus:**
**T E M S**
*   **T**argets mTOR (inhibits mTOR kinase activity)
*   **E**ster analogue of Sirolimus (water-soluble prodrug)
*   **M**antle cell lymphoma & Malignant kidneys (Advanced renal cell carcinoma)
*   **S**irolimus is the major active metabolite 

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
