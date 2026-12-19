---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1293
---

# L-Asparaginase

**L-Asparaginase** (also available as the preparation **Crisantaspase**) is a unique chemotherapeutic agent classified as an enzyme. It is commercially obtained from **[[E. coli]]** cultures and is used primarily in the treatment of specific haematological malignancies.

#### Mechanism of Action
The mechanism of L-Asparaginase exploits a distinct biochemical difference between normal healthy cells and certain tumour cells:

1. **Enzymatic Action:** It catalyzes the hydrolysis of the circulating amino acid **L-asparagine** into **L-aspartic acid** and **[[ammonia]]**. 
2. **Tumour Cell Starvation:** Specific tumour cells (especially in [[acute lymphoblastic leukemia]]) lack the enzyme asparagine synthetase and thus have lost the capacity to synthesize their own L-asparagine. They completely rely on an exogenous supply of this amino acid from the blood. 
3. **Inhibition of Protein Synthesis:** By depleting the circulating pool of L-asparagine, the drug deprives the [[Molecualr Basis of Cancer|cancer cells]] of this essential nutrient, leading to a profound inhibition of **protein synthesis** and subsequent cell death.
4. **Selective Toxicity:** Normal healthy cells are unaffected because they possess the ability to synthesize their own L-asparagine intracellularly.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of L-Asparaginase, showing the hydrolysis of L-asparagine to L-aspartic acid and ammonia, comparing the survival of normal cells (which synthesize their own asparagine) versus the death of leukemic cells (which rely on external asparagine)

#### Cellular Target Comparison

| Feature | Normal Cells | Leukemic Cells (e.g., ALL) |
| :--- | :--- | :--- |
| **Asparagine Synthetase Activity** | Present | Absent / Deficient |
| **Source of L-Asparagine** | Synthesized internally | Exogenous (from blood) |
| **Effect of L-Asparaginase** | Unaffected (survive) | Deprived of nutrient (die) |

#### Therapeutic Uses
* **Acute Lymphoblastic Leukemia (ALL):** It is a highly effective, cornerstone drug used primarily in remission induction regimens for childhood ALL.

#### Route of Administration
* It is administered via parenteral routes, usually by **intravenous (IV)** or **intramuscular (IM)** injection. 

#### Adverse Effects
Because its mechanism does not directly target DNA synthesis or cell division like classical cytotoxic drugs, its side effect profile is distinct:

* **What it DOES NOT cause:** It has very little to no suppressive effect on the **bone marrow** (no significant myelosuppression), the **gastrointestinal mucosa**, or **hair follicles** (no [[Alopecia Areata|alopecia]]).
* **What it DOES cause:**
  * **Anaphylactic reactions** and [[hypersensitivity]] (since it is a foreign protein derived from bacteria).
  * **Liver damage** ([[Alcohol Toxicity|hepatotoxicity]]).
  * **Central nervous system depression** (which can manifest as lethargy or confusion).
  * **Nausea** and **vomiting**.

#### Mnemonic for L-Asparaginase Side Effects
**"A L L"** (since it treats **ALL**)
* **A**llergic reactions / **A**naphylaxis (foreign protein)
* **L**iver damage
* **L**ethargy (CNS depression) 
* *(Bonus: Leaves marrow alone! No bone marrow suppression)*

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
