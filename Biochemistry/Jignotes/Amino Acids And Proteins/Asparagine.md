---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 79
---

# Asparagine

### **Chemistry and Classification of Asparagine**

Asparagine (abbreviated as **Asn** or **N**) is a standard, proteinogenic α-amino acid with vital structural and metabolic functions in the human body.

| Feature                 | Classification/Characteristics                                                          |
| :---------------------- | :-------------------------------------------------------------------------------------- |
| **Nutritional Class**   | **Non-essential** (can be synthesized endogenously by the human body)                   |
| **Metabolic Fate**      | **Glucogenic** (catabolized into [[oxaloacetate]], a precursor for [[gluconeogenesis]]) |
| **Side Chain Polarity** | **Polar, uncharged** at physiological pH                                                |
| **Chemical Group**      | Contains an **amide group** (-CONH2) on its side chain                                  |

- **Charge properties:** The amide side chain of asparagine cannot be protonated and remains **uncharged** at physiological pH.

---

### **Biosynthesis of Asparagine**

Asparagine is synthesized in a one-step, ATP-dependent reaction originating from aspartate.

- **Enzyme:** `Asparagine synthetase
- **Amine Donor:** Unlike glutamine synthetase (which uses free [[ammonia]]), human `asparagine synthetase` predominantly utilizes the amide nitrogen of [[glutamine]] as its nitrogen donor.
- **Reaction Details:**
  - Aspartate + Glutamine + ATP → Asparagine + [[Glutamic acid|Glutamate]] + AMP + PPi
  - This reaction utilizes two high-energy phosphate bonds (ATP is cleaved to AMP and pyrophosphate).

> [!warning] Diagram Alert
> biochemical pathway of asparagine synthesis from aspartate via asparagine synthetase and its degradation back to aspartate via asparaginase

---

### **Catabolism and Metabolic Fate**

The degradation of asparagine involves its conversion back into aspartate, which then enters the [[Citric Acid Cycle|TCA cycle]] or the gluconeogenesis pathway.

1.  **Deamidation:**
    - **Enzyme:** `Asparaginase
    - **Process:** Catalyzes the hydrolytic release of the amide nitrogen from asparagine, producing aspartate and free `ammonia` (NH3).
2.  **Transamination:**
    - **Enzyme:** [[Aspartate transaminase|Aspartate aminotransferase]] (AST)
    - **Process:** Aspartate transfers its amino group to alpha-ketoglutarate, yielding `oxaloacetate` and `glutamate`.
    - **Ultimate Fate:** `Oxaloacetate` serves as a key intermediate in the `TCA cycle` or is diverted to form glucose, making asparagine a purely glucogenic amino acid.

### **Comparison of Synthesis and Degradation**

| Parameter              | Synthesis                       | Degradation                  |
| :--------------------- | :------------------------------ | :--------------------------- |
| **Enzyme**             | `Asparagine synthetase`         | `Asparaginase`               |
| **Substrates**         | Aspartate, Glutamine, ATP       | Asparagine, H2O              |
| **Products**           | Asparagine, Glutamate, AMP, PPi | Aspartate, Ammonia           |
| **Energy Requirement** | Requires ATP                    | ATP independent (Hydrolysis) |

---

### **Biological and Structural Significance**

#### **1. Role in N-Linked Glycosylation**

- Asparagine is the critical attachment site for carbohydrates during `N-linked glycosylation.
- The oligosaccharide chain is attached to the amide nitrogen of the asparagine residue via an **N-glycosidic bond**.
- **Consensus Sequence:** This modification specifically occurs at the sequence **Asn-X-Ser/Thr** (where X can be any amino acid except [[proline]]).
- **Organelle:** This process occurs cotranslationally within the [[endoplasmic reticulum]].

#### **2. Clinical Significance in Oncology (Asparaginase Therapy)**

- Normal human cells synthesize their own asparagine using `asparagine synthetase`.
- **Pathology:** Certain tumor cells—most notably in [[acute lymphoblastic leukemia]] (ALL)—lack sufficient `asparagine synthetase` activity and absolutely depend on exogenous asparagine from the bloodstream for survival and growth.
- **Pharmacology:** Exogenous bacterial [[L-asparaginase]] is administered intravenously as an antineoplastic agent.
- **Mechanism:** It rapidly hydrolyzes circulating asparagine into aspartate and ammonia, thereby starving the leukemic cells of this essential nutrient and leading to tumor cell death.

> **Mnemonic for Clinical Application:**
> **ALL ASP**araginase leaves cancer cells **ASP**ing for breath!
> (_In **A**cute **L**ymphoblastic **L**eukemia, **ASP**araginase depletes the blood of asparagine, leaving the cancer cells without nutrients._)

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
