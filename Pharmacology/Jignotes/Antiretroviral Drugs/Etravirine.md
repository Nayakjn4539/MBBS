---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1134
---

# Etravirine

**Etravirine** is a potent, second-generation diarylpyrimidine **non-nucleoside reverse transcriptase inhibitor** (**NNRTI**) used in the management of **HIV-1 infection**. It was specifically designed to overcome resistance patterns that render first-generation NNRTIs (like efavirenz and nevirapine) ineffective. 

#### Mechanism of Action
*   **Direct Enzyme Inhibition:** Like other NNRTIs, etravirine binds directly to a non-essential allosteric site (the NNRTI-binding pocket) on the **HIV-1 reverse transcriptase** enzyme. 
*   **Conformational Change:** Binding induces a spatial conformational change in the enzyme, resulting in the inhibition of its catalytic function (preventing the transcription of viral RNA into DNA). 
*   **Target Flexibility (Unique Trait):** Unlike first-generation agents, etravirine exhibits unique conformational and positional flexibility within the binding pocket. This allows the drug to successfully inhibit the enzyme even in the presence of common **NNRTI resistance mutations** (such as mutations at codons 103 or 181).
*   *Note:* It does not require intracellular activation (phosphorylation) by cellular enzymes.

> [!warning] Diagram Alert
> Illustration of the HIV reverse transcriptase enzyme comparing the rigid binding of first-generation NNRTIs versus the flexible, multi-conformational binding of etravirine in a mutated binding pocket

#### Clinical Indications and Usage
*   **Target Population:** Approved for **treatment-experienced patients** (adults and children $\ge$ 2 years of age, weighing $\ge$ 10 kg) who possess viral strains resistant to other NNRTIs and have evidence of ongoing viral replication. 
*   **Therapeutic Regimen:** Must *only* be used in combination with other effective **antiretroviral agents** (e.g., an NRTI backbone plus a boosted protease inhibitor). 
*   **Contraindication in Regimen Design:** For NNRTI-experienced patients, etravirine should **never** be administered with NRTIs alone. It should also not be added as the *sole* new agent to a failing regimen to avoid rapid resistance.

#### Pharmacokinetics (ADME)

| Pharmacokinetic Parameter | Characteristics for Etravirine |
| :--- | :--- |
| **Absorption / Bioavailability** | Oral absorption is highly dependent on food. **Must be taken with a meal** (food increases the Area Under the Curve / AUC by ~50%). |
| **Protein Binding** | Extremely high; ~99.9% bound to plasma proteins. |
| **Metabolism** | Extensively metabolized in the liver to methyl- and dimethyl-hydroxylated metabolites via the **cytochrome P450 system** (primarily **CYP3A4**, **CYP2C9**, and **CYP2C19**). |
| **Half-Life ($t_{1/2}$)** | Prolonged; approximately **40-41 hours**. |
| **Excretion** | Primarily eliminated via feces; minimal renal excretion (<1% of the parent drug is excreted in the urine). |

#### Adverse Effects
*   **Dermatologic Toxicity:** **Rash** is the most notable and frequent adverse effect (occurring in ~17% of patients). 
    *   It typically appears within the first few weeks of initiating therapy.
    *   Usually resolves spontaneously within 1 to 3 weeks if the therapy is continued.
    *   *Warning:* Severe, life-threatening skin reactions including **[[Stevens-Johnson syndrome]]** and **[[toxic epidermal necrolysis]]** have been reported. Discontinuation is mandated if severe rash accompanied by systemic symptoms occurs.
*   **Gastrointestinal:** Nausea and mild GI upset.

#### Drug Interactions
Etravirine has a complex profile regarding hepatic enzymes, acting as both an inducer and an inhibitor, leading to significant **drug-drug interactions**:
1.  **Enzyme Induction:** It is an inducer of **CYP3A4**.
2.  **Enzyme Inhibition:** It inhibits **CYP2C9** and **CYP2C19**.
3.  **Protease Inhibitor (PI) Interactions:**
    *   *Permitted:* Can be safely combined with specific boosted PIs like **darunavir/ritonavir**, **lopinavir/ritonavir**, or **saquinavir/ritonavir**.
    *   *Contraindicated:* Should **not** be co-administered with **fosamprenavir/ritonavir**, **atazanavir/ritonavir**, or any unboosted **[[protease inhibitors]]**.
4.  **Integrase Inhibitors:** Avoid co-administration with **[[dolutegravir]]** (unless accompanied by specific boosted PIs that mitigate the interaction) due to altered drug exposures.

#### Mnemonic for Etravirine

**E-T-R-A**
*   **E**xperienced patients only (salvage therapy for resistant HIV).
*   **T**ake with food (increases absorption by 50%).
*   **R**ash is the major side effect (watch for Stevens-Johnson syndrome).
*   **A**lters CYPs (Induces 3A4, inhibits 2C9 & 2C19).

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
