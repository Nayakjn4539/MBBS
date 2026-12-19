---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1126
---

# Didanosine

### Didanosine (ddI)

Didanosine (also known as ddI) is a synthetic purine nucleoside analogue belonging to the class of [[nucleoside reverse transcriptase inhibitors]] (NRTIs). It was one of the earlier antiretroviral drugs used in the management of [[HIV  AIDS|HIV infection]]. Today, it is rarely used in clinical practice due to its high potential for severe mitochondrial toxicity compared to newer generation NRTIs.

#### Mechanism of Action
Like other NRTIs, didanosine functions as a prodrug and requires intracellular activation.
* **Intracellular Phosphorylation:** Once inside the host cell, it is phosphorylated by cellular kinases into its active form, didanosine triphosphate.
* **Enzyme Inhibition:** This active triphosphate metabolite competes directly with natural ATP for binding to HIV reverse transcriptase.
* **Chain Termination:** Because the didanosine molecule lacks a 3'-hydroxyl group on its sugar ring, its incorporation into the growing proviral DNA prevents the attachment of subsequent nucleotides. This effectively results in chain termination and halts viral replication.

> [!warning] Diagram Alert
> mechanism of action of NRTIs illustrating the lack of a 3'-hydroxyl group leading to premature dna chain termination by hiv reverse transcriptase

#### Pharmacokinetics and Dosing
Proper administration is highly dependent on timing with meals due to specific absorption properties.
* **Absorption:** Didanosine is highly acid-labile. Its oral bioavailability (averaging 38 ± 15%) is significantly decreased by food intake. 
* **Formulations:** To protect the drug from gastric acid, it is typically formulated as enteric-coated beads or buffered tablets.
* **Administration:** Must be taken on an empty stomach, typically 1 hour before or 2 hours after meals, to maximize absorption.
* **Dosing:** The standard adult dose is weight-based: 400 mg/day for patients > 60 kg, and 250 mg/day for patients < 50 kg.

#### Adverse Effects
Didanosine has a notable and severe toxicity profile, largely attributed to its high affinity for inhibiting host mitochondrial DNA polymerase (polymerase gamma). 

| Organ System / Category | Associated Adverse Effects | Clinical Notes |
| :--- | :--- | :--- |
| **Neurological** | Peripheral neuropathy | Presents as a classic "stocking and glove" pattern. It is a major dose-limiting toxicity and may become irreversible. |
| **Gastrointestinal** | [[Acute pancreatitis]] | A rare but highly serious, potentially fatal complication. |
| **Hepatic / Metabolic** | [[Metabolic Acidosis\|Lactic acidosis]], Hepatomegaly with steatosis, Lipoatrophy | Result of severe mitochondrial toxicity. Can be fatal. |
| **General / Mild GI** | [[Acute Diarrhoeal Diseases\|Diarrhea]], [[Chronic abdominal pain\|abdominal pain]], dry mouth, nausea | Common complaints during therapy. |

*Note: Unlike [[Zidovudine]] (AZT), didanosine is not associated with significant myelosuppression (bone marrow suppression).*

#### Resistance and Drug Interactions
* **Viral Resistance:** Clinical resistance to didanosine develops through specific amino acid substitutions in the reverse transcriptase enzyme. The K65R mutation is a key substitution that confers cross-resistance to didanosine, [[lamivudine]], [[abacavir]], and stavudine. Interestingly, only a few Zidovudine-resistant mutants are non-responsive to didanosine.
* **Drug Interactions:** Co-administration with other drugs that cause pancreatitis or peripheral neuropathy (such as stavudine) severely increases the risk of overlapping toxicities and should be strictly avoided.

#### Easy to Remember Mnemonic
To remember the unique features and major toxicities of Didanosine (ddI), remember: **ddI** stands for **D**eadly to **D**igestion & **I**nnervation!
* **D**eadly to **D**igestion: Causes severe acute pancreatitis and diarrhea.
* **D**eadly to **I**nnervation: Causes irreversible peripheral neuropathy.
* **D**oesn't Depress: No myelosuppression!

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
