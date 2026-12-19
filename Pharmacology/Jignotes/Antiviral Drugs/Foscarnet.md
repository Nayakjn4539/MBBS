---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1093
---

# Foscarnet
Foscarnet is a broad-spectrum antiviral drug utilized primarily for the management of severe viral infections in immunocompromised patients. It specifically targets herpesviruses and [[cytomegalovirus]] ([[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]).

> [!warning] Diagram Alert
> flowchart depicting the mechanism of action of foscarnet on viral DNA polymerase and its clinical indications for resistant viral strains

### Clinical Indications
Foscarnet is a critical therapeutic option when standard first-line therapies fail. Its primary clinical uses include:
*   **Resistant Herpes Infections:** It is highly effective and widely indicated for [[Herpes Simplex Virus]] ([[HSV Infection|HSV]]) and [[Varicella-Zoster Virus]] (VZV) infections that are non-responsive or resistant to standard therapies like [[acyclovir]].
*   **[[Cytomegalovirus Infections]]:** Used for the treatment of CMV retinitis and other systemic CMV manifestations in immunocompromised hosts. 

### Mechanism of Action
*(Note: The specific biochemical mechanism of foscarnet is not detailed in the provided sources and should be independently verified.)*
Unlike nucleoside analogs (e.g., acyclovir, [[Valganciclovir|ganciclovir]]), foscarnet is a pyrophosphate analog. It exerts its antiviral activity by directly and reversibly binding to the pyrophosphate-binding site of the viral DNA polymerase, preventing the cleavage of pyrophosphate from deoxynucleotide triphosphates. This halts viral DNA chain elongation. Notably, it does not require activation (phosphorylation) by viral kinases, which makes it highly effective against mutant virus strains that lack these enzymes (which is the primary mechanism of acyclovir resistance).

### Pharmacokinetics
The pharmacokinetic profile of foscarnet heavily dictates its clinical administration protocol and monitoring requirements:

| Pharmacokinetic Parameter | Value/Characteristics |
| :--- | :--- |
| **Oral Bioavailability** | Poor (9 ± 2%); necessitates parenteral administration |
| **Protein Binding** | Low (14–17%) |
| **[[Volume of Distribution]]** | 0.35 L/kg |
| **[[Clearance]]** | 1.6 ± 0.2 mL/min/kg |
| **Elimination Half-life** | 5.7 ± 0.2 hours |
| **Urinary Excretion** | High (95 ± 5% excreted unchanged in urine) |

*   **Renal Impairment:** Because the drug is overwhelmingly cleared by the kidneys as unchanged drug, its clearance is significantly decreased in patients with moderate to severe renal disease. Strict dosage adjustments based on creatinine clearance are absolutely required to prevent toxicity.

### Dosage and Administration
*   **Route:** Almost exclusively administered via intravenous (IV) infusion due to poor oral absorption.
*   **Standard Regimen:** The typical IV dose ranges from **40 to 90 mg/kg**, given every **8 to 12 hours**.
*   **Duration:** A standard treatment course typically lasts for **2 to 3 weeks**, depending on the severity of the infection and the patient's clinical response.

### Adverse Effects and Toxicity
The clinical utility of foscarnet is often limited by its significant toxicity profile:
*   **Electrolyte Imbalance:** This is a hallmark adverse effect of the drug. *(Note: The exact specific ions depleted are supplemented from outside medical knowledge for completeness and should be verified independently: Foscarnet acts as a chelator and significantly alters serum electrolytes, leading to profound [[hypocalcemia]], [[hypomagnesemia]], [[hypokalemia]], and [[hypophosphatemia]]).*
*   **Nephrotoxicity:** *(Note: Information outside of provided sources) * It is highly nephrotoxic. Aggressive pre-hydration with intravenous saline is routinely required to prevent [[Acute renal failure|renal failure]].
*   **[[Seizures]]:** *(Note: Information outside of provided sources)* Central nervous system toxicity, including seizures, is often secondary to the severe electrolyte shifts induced by the drug.

### Mnemonic for Foscarnet
To remember the most important high-yield points for exams:
**FOSCARNET**
*   **F** for **F**ailed herpes (used as a salvage drug in acyclovir-resistant HSV/VZV)
*   **OS** for **OS**teoporosis/bOne ions (causes severe electrolyte imbalance by chelating calcium and phosphate)
*   **CAR** for **CAR**t (Needs an IV cart - poor oral bioavailability of 9% mandates IV use)
*   **NET** for **NE**phro**T**oxicity (major dose-limiting side effect) *(Verify independently)*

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
