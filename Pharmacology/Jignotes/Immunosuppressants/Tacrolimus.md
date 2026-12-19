---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1321
---

# Tacrolimus

### Overview of Tacrolimus
Tacrolimus is a highly potent macrolide antibiotic produced by the bacterium *Streptomyces tsukubaensis*. It functions as a calcineurin inhibitor and has largely become the preferred agent over [[cyclosporine]] in most transplant centers due to its perceived slightly greater efficacy and the relative ease of blood level monitoring. 

### Mechanism of Action
The primary mechanism of tacrolimus involves the suppression of cell-mediated immunity by inhibiting the activation of T-lymphocytes.

1. **Intracellular Binding:** Tacrolimus enters the T-cell and binds to a specific intracellular protein called FKBP-12, which is an immunophilin structurally related to cyclophilin.
2. **Complex Formation:** The resulting tacrolimus-FKBP-12 structure forms a larger complex with [[calcium]] ($Ca^{2+}$), [[calmodulin]], and the phosphatase enzyme calcineurin.
3. **Enzyme Inhibition:** This complex physically inhibits calcineurin phosphatase activity.
4. **Target Suppression:** Because calcineurin is blocked, it cannot dephosphorylate the Nuclear Factor of Activated T-cells (NFAT).
5. **Final Effect:** NFAT remains phosphorylated and is prevented from translocating to the nucleus, thereby halting the transcription of interleukin-2 (IL-2) and ultimately inhibiting T-cell activation and proliferation.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of Tacrolimus, starting from its binding to FKBP-12, the formation of the calcineurin inhibitory complex, and the subsequent blockade of NFAT nuclear translocation and T-cell activation

### Pharmacokinetics (ADME)
The pharmacokinetic profile of tacrolimus is characterized by high intersubject variability, making frequent clinical adjustments necessary for optimal therapy. 

*   **Absorption:** Gastrointestinal absorption is incomplete and highly variable; the oral bioavailability is approximately 25% ± 10%. Taking the drug with food significantly decreases both the rate and extent of absorption.
*   **Distribution:** Tacrolimus is highly bound to [[plasma proteins]] (75% to 99%), primarily associating with [[albumin]] and alpha1-acid glycoprotein. It also concentrates heavily in blood cells.
*   **Metabolism:** It undergoes extensive hepatic metabolism mediated primarily by the [[cytochrome P450]] enzymes CYP3A4 and CYP3A5. It is also a known substrate for the efflux transporter P-glycoprotein. Some of its metabolites retain pharmacological activity.
*   **Excretion:** The bulk of the parent drug and its metabolites are excreted in the feces, with less than 1% excreted unchanged in the urine.
*   **Half-Life:** The elimination half-life ($t_{1/2}$) is roughly 12 ± 5 hours.

### Therapeutic Drug Monitoring (TDM)
Because of its narrow therapeutic index and variable pharmacokinetics, therapeutic drug monitoring is strictly required to maximize efficacy (prevent [[Keratoplasty#Graft Rejection|graft rejection]]) and minimize toxicity.
*   **Sampling Compartment:** Whole blood is the preferred sampling compartment, as trough levels in whole blood correlate more accurately with clinical events than plasma levels.
*   **Target Trough Concentrations:** 
    *   *Early preoperative/post-transplant period:* 10 to 15 ng/mL.
    *   *Maintenance (e.g., 3 months post-transplantation):* 6 to 8 ng/mL. (General target range is often considered 5 to 20 ng/mL depending on the clinical scenario).

### Therapeutic Uses
Tacrolimus is central to modern immunosuppression regimens:
*   **First-line Prophylaxis:** Used for the prevention of solid-organ allograft rejection (including kidney, liver, and heart transplants). 
*   **Rescue Therapy:** Frequently used off-label as a rescue agent for patients experiencing acute rejection episodes despite having "therapeutic" levels of cyclosporine.

*Available forms include oral capsules, extended-release capsules and tablets, and intravenous solutions. Sublingual administration is occasionally used off-label for short-term needs.*

### Adverse Effects and Toxicity
Tacrolimus shares a similar toxicity profile with cyclosporine, though there are distinct clinical differences.

| System/Category | Associated Adverse Effects |
| :--- | :--- |
| **Renal** | Nephrotoxicity (a major dose-limiting side effect) |
| **Cardiovascular** | [[Cardiovascular Diseases\|Hypertension]] |
| **Neurological** | Neurotoxicity (tremors, headaches, motor disturbances) |
| **Metabolic** | [[Diabetes Mellitus\|Hyperglycemia]] (can precipitate new-onset diabetes after transplantation), [[hyperkalemia]] |
| **Hepatic** | Hepatotoxicity |
| **Infectious** | Increased susceptibility to infections. When used with [[mycophenolate mofetil]], it is notably associated with the activation of polyoma viruses (such as the BK virus), leading to [[Glomerulonephritis#Interstitial Nephritis\|interstitial nephritis]]. |

*Note: Unlike cyclosporine, tacrolimus does NOT typically cause [[hirsutism]], gingival hyperplasia, or severe [[hyperlipidemia]].*

### Pharmacogenomics & Drug Interactions
*   **Enzyme Induction/Inhibition:** Because it is extensively metabolized by CYP3A4 and CYP3A5, co-administration with strong inhibitors (e.g., [[ketoconazole]], macrolides) or inducers (e.g., [[rifampin]], [[phenytoin]]) will profoundly affect tacrolimus blood levels.
*   **Genetic Variability:** The patient's CYP3A5 genotype plays a massive role in drug clearance, and clinical guidelines recommend utilizing this genetic information to adjust starting doses.

### Mnemonic for Tacrolimus
To remember the core characteristics and side effects, use **TACRO**:
*   **T** - **T**argets FKBP-12 to inhibit calcineurin.
*   **A** - **A**llograft rejection prophylaxis.
*   **C** - **C**YP3A4/5 metabolism (watch for interactions!).
*   **R** - **R**enal toxicity (Nephrotoxicity).
*   **O** - **O**bserve whole blood trough levels.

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
