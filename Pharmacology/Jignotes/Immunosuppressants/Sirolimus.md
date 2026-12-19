---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1323
---

# Sirolimus

### Overview of Sirolimus (Rapamycin)
Sirolimus, also known as rapamycin, is a potent macrolide immunosuppressant primarily utilized to prevent [[organ transplant rejection]], particularly in renal transplantation. It belongs to the class of mTOR inhibitors and is characterized by its lack of inherent nephrotoxicity, making it a valuable alternative or adjunct to calcineurin inhibitors. 

### Mechanism of Action
Unlike calcineurin inhibitors that inhibit the early stages of T-cell activation, sirolimus targets the later stages of the immune response. 
* **Target Protein:** It binds to an intracellular immunophilin (FKBP12) to form a complex that inhibits the protein mTOR (mammalian target of rapamycin). 
* **Signal Transduction Blockade:** Inhibition of mTOR blocks the signal transduction pathway activated by "Signal 3" (driven by interleukin-2 or IL-2).
* **Cell Cycle Arrest:** This blockade halts the progression of the cell cycle from the G1 to the S phase, effectively preventing T-cell proliferation and clonal expansion.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of Sirolimus: binding to FKBP12 -> inhibiting mTOR -> blocking IL-2 mediated signal 3 -> preventing T-cell progression from G1 to S phase

### Pharmacokinetics
The pharmacokinetic profile of sirolimus necessitates careful clinical management and therapeutic drug monitoring. 

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Absorbed rapidly with a peak blood concentration reached in 1–2 hours. Oral bioavailability is approximately 15%. |
| **Food Effect** | A high-fat meal decreases the peak blood concentration by 34%; therefore, it should be taken consistently either with or without food. |
| **Distribution** | Highly partitions into formed elements of the blood (blood-to-plasma ratio is roughly 38). About 40% is bound to [[plasma proteins]], especially [[albumin]]. |
| **Metabolism** | Extensively metabolized in the liver by the cytochrome P450 3A4 (CYP3A4) isoenzyme. It is also a substrate for the efflux pump P-glycoprotein (P-gp). |
| **Excretion** | The bulk of total excretion is via the feces. The elimination half-life is long (approximately 60–62 hours), allowing for once-daily dosing. |
| **Monitoring** | Requires strict therapeutic drug monitoring of trough concentrations (target typically between 5 and 15 ng/mL) to optimize efficacy and minimize toxicity. |

### Clinical Indications
* **Organ Transplantation:** Used for the prophylaxis of [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]], primarily in [[kidney transplantation]]. It is frequently combined with [[glucocorticoids]] and [[mycophenolate mofetil]] to permit the reduction or avoidance of calcineurin inhibitors, thereby sparing the patient from severe nephrotoxicity.
* **Cardiovascular Stents:** Used as a coating in sirolimus-eluting stents for patients with coronary artery disease. Its antiproliferative action prevents the proliferation of endothelial cells, significantly inhibiting restenosis of the blood vessels.

### Adverse Effects
Although it spares the kidneys, sirolimus possesses a unique side-effect profile that requires vigilant monitoring:

* **Metabolic:** Profound [[hyperlipidemia]] (dose-dependent increases in serum [[cholesterol]] and [[triglycerides]]), which often requires pharmacological treatment with statins or other lipid-lowering agents.
* **Hematological:** Myelosuppression, most notably [[Drug Induced Thrombocytopenia\|thrombocytopenia]], along with [[leukopenia]] and [[Definition and Classification of Anemia|anemia]].
* **Surgical Complications:** Markedly impairs [[Wound Healing and Tissue repair|wound healing]]. It should be avoided or used with extreme caution in patients with fresh or unhealed surgical incision sites. It also dose-dependently increases the risk of forming a lymphocele (a fluid collection) post-renal transplantation.
* **Renal:** While not intrinsically nephrotoxic, it can worsen [[proteinuria]] and should be used with caution if the glomerular filtration rate (GFR) is below 30%. When co-administered with [[cyclosporine]], it can exacerbate cyclosporine-induced renal impairment.
* **Other Effects:** [[Acute Diarrhoeal Diseases|Diarrhea]], hepatotoxicity, and pneumonitis.

### Drug Interactions
Because it is a substrate for both CYP3A4 and P-glycoprotein, sirolimus is highly susceptible to drug-drug interactions:
* **CYP3A4/P-gp Inhibitors:** Drugs such as [[ketoconazole]], [[erythromycin]], diltiazem, and grapefruit juice will increase sirolimus blood levels, raising the risk of toxicity.
* **CYP3A4/P-gp Inducers:** Drugs such as [[rifampin]], [[phenytoin]], and [[carbamazepine]] will decrease sirolimus levels, raising the risk of [[transplant rejection]].

---
**Mnemonic to remember Sirolimus facts:**
Think of the knight **"SIR LIPID"** guarding the transplanted kidney:
* **SIR**olimus
* **L**ipids increased (hyperlipidemia)
* **I**L-2 signal 3 blocked (mTOR inhibitor)
* **P**roliferation of T-cells halted (G1 to S phase)
* **I**mpaired wound healing (and increased lymphocele)
* **D**ecreased platelets (thrombocytopenia)
*(And remember: the knight is kind to the kidney—NO primary nephrotoxicity!)*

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
