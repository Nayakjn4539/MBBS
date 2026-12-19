---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacotherapeutics
up: 45
---

# Fixed dose Combinations of Drugs

### **Fixed Dose Combinations (FDCs)**

A fixed dose combination (FDC) is a pharmaceutical formulation containing two or more active medicinal ingredients combined in a single dosage form, available in a specific, fixed ratio. While the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) generally recommends that most essential medicines be formulated as single compounds, specific clinical scenarios heavily rely on FDCs for effective management.

> [!warning] Diagram Alert
> flowchart showing the decision making process for prescribing a fixed dose combination versus single drug therapy based on patient compliance, pharmacokinetic matching, and risk of overlapping toxicity

#### **Rationale for Using FDCs**
When selecting a combination of drugs, specific therapeutic objectives must be met. The primary goals and advantages of using an FDC include:
*   **Synergism and Enhanced Efficacy:** Combining drugs with different mechanisms of action can yield a superior therapeutic response compared to monotherapy.
*   **Neutralization of [[Oral Contraceptive Pills#Adverse Effects|Adverse Effects]]:** The adverse effect of one drug may be neutralized or minimized by the other in a well-designed combination.
*   **Improved Patient Compliance:** Reduces the daily pill burden, which is highly beneficial in chronic conditions requiring long-term therapy.
*   **Prevention of [[Drug Resistance]]:** Crucial in antimicrobial therapy where multidrug regimens prevent the survival of mutated strains.
*   **Cost-Effectiveness:** Manufacturing, packaging, and purchasing a single pill is often cheaper than multiple separate pills.

#### **Disadvantages and Risks of FDCs**
Despite their benefits, the flourishing pharmaceutical industry often produces and vigorously promotes irrational combinations for commercial rather than therapeutic reasons. Disadvantages include:
*   *Inflexible Dosing:* The dose of one drug cannot be altered independently without changing the dose of the other.
*   *Differing [[Nicotine#Pharmacokinetics|Pharmacokinetics]]:* If the combined drugs have drastically different half-lives or absorption rates, a fixed schedule may lead to toxicity or subtherapeutic levels for one of the components.
*   *Overlapping Toxicity:* If not carefully selected, combined drugs might possess overlapping adverse effects, multiplying patient harm.
*   *Difficulty in Identifying [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|Adverse Drug Reactions]]:* If an adverse event occurs, it is difficult to ascribe the toxicity to a single specific drug component.

#### **Rational vs. Irrational FDCs**
Rational prescribing dictates that only scientifically justified combinations should be used. The latest WHO Essential Medicines List incorporates only 25 FDCs, and the National List of Essential Medicines (NLEM) of India has only 20 FDCs. In contrast, hundreds of absurd or hazardous formulations exist in the market, prompting regulatory bodies to ban them (e.g., 344 irrational FDCs were recently banned in India). 

**Table: Clinical Examples of Rational vs. Irrational FDCs**

| Category | Example of Combination | Indication / Reason |
| :--- | :--- | :--- |
| **Rational FDC** | [[Isoniazid]] + [[Rifampin]] + [[Pyrazinamide]] + [[Ethambutol]] (HRZE) | [[Tuberculosis]] treatment; prevents resistance, improves compliance. |
| **Rational FDC** | [[Tenofovir]] + [[Lamivudine]] + [[Dolutegravir]] (or [[Efavirenz]]) | Antiretroviral therapy for [[HIV  AIDS\|HIV]]; synergistic action, single daily pill. |
| **Rational FDC** | Hydralazine + Isosorbide dinitrate | [[Heart Failure]] management; complementary vasodilation. |
| **Rational FDC** | [[Artesunate]] + [[Pyonaridine#Pyronaridine\|Pyronaridine]] | Artemisinin-based combination therapy (ACT) for [[Malaria]]. |
| **Irrational FDC** | [[Amoxicillin]] + [[Cloxacillin]] | Overlapping spectrums, no proven therapeutic advantage, increases toxicity risk. |

#### **Principles for Prescribing Combination Therapy**
When a physician prescribes a combination drug therapy, the following rules of rational drug use must be applied:
1.  *Define the specific therapeutic objective.*
2.  *Avoid drugs with overlapping adverse effects.*
3.  *Ensure pharmacokinetic compatibility (e.g., matching half-lives).*
4.  *Weigh the clinical benefits against the overall cost and risk of the formulation.*

*Mnemonic for Ideal FDC Characteristics:*
Remember the acronym **MATCH**:
*   **M**utually enhancing (Synergism)
*   **A**dverse effects neutralized
*   **T**herapeutic benefit proven
*   **C**ompliance improved
*   **H**alf-lives are similar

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
