---
status: pending
tags: []
subject: Pharmacology
topic: General Pharmacology Principles
up: 2
---

# Prescription and non Prescription Drugs

### Prescription Drugs (Legend Drugs)

Prescription drugs are pharmaceutical preparations that can only be legally dispensed and sold in retail against a valid prescription issued by a registered medical practitioner. 
*   They are also referred to as legend drugs.
*   These medications generally possess a higher potential for [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]], narrow therapeutic margins, or a risk of [[drug dependence]], thereby necessitating strict medical supervision. 
*   **Examples:** Antibiotics, antipsychotics, antidepressants, and cardiovascular drugs.

#### Regulatory Schedules and Labeling
Under the Drugs and Cosmetics Act 1940 and Drugs and Cosmetic Rules 1945, prescription medications are categorized into specific schedules to govern their sale and distribution:

*   **Schedule H Drugs**: These constitute the standard prescription drugs.
    *   **Labeling requirement:** The product label must display a prominent vertical red line, indicating it is a "prescription only" medicine.
    *   **Symbol:** The symbol **Rx** is printed prominently on the top left or right corner of the label.
    *   *Examples*: [[Acyclovir]], [[Barbiturates and Benzodiazepines|Alprazolam]], Atenolol, and most antibiotics.
*   **Schedule X Drugs**: This category includes psychotropic drugs and related agents that carry a high potential for abuse. Manufacturers and retailers require a special license for these.
    *   **Labeling requirement:** The symbol **XRx** is printed in red letters on the top left corner.
    *   *Examples*: Amphetamine, Ketamine, Pentobarbital.
*   **Narcotic Drugs**: Covered under the Narcotic Drugs and Psychotropic Substances Act.
    *   **Labeling requirement:** The symbol **NRx** is explicitly written on the label.
*   **Schedule G Drugs**: A list of substances that are required to be used exclusively under medical supervision and carry a specific cautionary label to that effect.

> [!warning] Diagram Alert
> flowchart showing the legal classification of pharmaceutical agents into various regulatory schedules and non-prescription categories based on their safety profile

### Non-Prescription Drugs (Over-The-Counter Drugs / OTC Drugs)

Non-prescription drugs are medications considered relatively safe and harmless for use by the general public without requiring a physician's prescription. 
*   They are legally permitted to be sold by general pharmacies or even grocery stores.
*   These drugs fall outside the strict regulatory schedules (such as Schedule G, H, and X).
*   **Examples:**
    *   Simple [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] (e.g., [[Paracetamol]], [[Aspirin#Aspirin|Aspirin]]).
    *   Antacids.
    *   [[Laxatives]] (e.g., [[Senna]], [[Lactulose]]).
    *   [[Vitamins]] and Ferrous salts.

### Comparison of Drug Categories

| Feature | Prescription Drugs | Non-Prescription Drugs |
| :--- | :--- | :--- |
| **Synonym** | Legend drugs | Over-the-counter drugs (OTC drugs) |
| **Dispensing requirement** | Requires a prescription from a registered medical practitioner | Can be purchased freely without a prescription |
| **Safety Profile** | Higher risk of [[Folate#Toxicity\|toxicity]], requires strict clinical monitoring | Relatively safe, wider therapeutic index |
| **Labeling Symbols** | **Rx**, **NRx**, or **XRx** (along with a red vertical line) | No specific prescription warning symbols |
| **Examples** | [[Ciprofloxacin]], Haloperidol, [[Anticonvulsants\|Diazepam]] | Paracetamol, [[Calcium carbonate]], Ascorbic acid |

### Related Pharmacological Classifications

**1. Essential Medicines**
*   These are drugs that satisfy the priority healthcare needs of the majority of the population.
*   They are intended to be universally available within functioning health systems at all times, in adequate amounts, in appropriate dosage forms, with assured quality, and at an affordable price.
*   Most essential medicines are formulated as single compounds rather than fixed-dose combinations.
*   *Examples*: [[Isoniazid]] and [[Rifampicin]] for [[tuberculosis]], Iron preparations for [[Definition and Classification of Anemia|anemia]] of pregnancy.

**2. [[Orphan Drugs]]**
*   Drugs or biological products designated for the diagnosis, prevention, or treatment of rare diseases or conditions.
*   They also encompass treatments for common diseases that are endemic only in resource-poor areas, where there is no reasonable expectation of recovering the development and marketing costs.
*   *Examples*: Colchicine, Rifaximin, [[Rituximab]], [[Busulfan]], Somatropin.

**3. Counterfeit Drugs / Spurious Drugs**
*   Fake medicines that are illegally manufactured, misbranded, or falsified.
*   They may contain the wrong active ingredient, no active ingredient, hazardous adulterants, or the correct ingredient but in an incorrect dose.

### Mnemonic

To remember the labeling symbols for prescription drugs:
**R**eally **N**eed e**X**tra care
*   **R**x: **R**egular prescription drugs (Schedule H)
*   **N**Rx: **N**arcotic drugs 
*   **X**Rx: e**X**tremely restricted / Psychotropic drugs (Schedule X)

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
