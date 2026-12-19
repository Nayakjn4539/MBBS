---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 199
---
# Uric Acid Synthesis Inhibitors

Uric acid synthesis inhibitors are the cornerstone of long-term, urate-lowering therapy in the management of chronic gout. They function by preventing the formation of [[Uric Acid Synthesis Inhibitors|uric acid]] rather than increasing its excretion.

### Mechanism of Action
These agents act by competitively or non-competitively inhibiting xanthine oxidase, the key enzyme responsible for the final steps of purine metabolism. 
*   Normally, xanthine oxidase catalyzes the conversion of hypoxanthine to xanthine, and subsequently xanthine to uric acid. 
*   By inhibiting this enzyme, there is a marked decrease in the synthesis and plasma concentration of uric acid.

> [!warning] Diagram Alert
> Flowchart showing the purine degradation pathway from Hypoxanthine to Xanthine to Uric Acid, highlighting the enzyme Xanthine Oxidase and its inhibition by Allopurinol and Febuxostat

---

### Key Drugs in the Class

#### 1. Allopurinol
Allopurinol is a purine analog and serves as the prototype and first-line drug of choice for chronic gout. 

*   **Pharmacokinetics:** It is metabolized by xanthine oxidase into its active metabolite, alloxanthine (also known as oxypurinol). Alloxanthine is a long-acting, non-competitive inhibitor of the same enzyme, which heavily contributes to the drug's extended duration of action.
*   **Clinical Uses:**
    *   First-line agent for the prevention of gouty attacks in chronic gout.
    *   Prevention and treatment of acute hyperuricaemia (e.g., tumor lysis syndrome) in patients with haematological malignancy undergoing chemotherapy.
*   **Important Precautions:** It is *not* indicated for an acute gouty flare and should never be initiated during an acute attack, as it can worsen or prolong the flare. It must only be started after the resolution of an acute episode.
*   **Adverse Effects:**
    *   Hypersensitivity reactions, presenting as maculopapular rash.
    *   Severe, potentially fatal dermatologic reactions like [[Stevens-Johnson syndrome]] (SJS). The risk of SJS is strongly linked to patients carrying the HLA-B58:01 allele.
    *   Formation of xanthine stones in the urinary tract.

#### 2. Febuxostat
Febuxostat is a newer, highly potent, non-purine inhibitor of xanthine oxidase.

*   **Clinical Uses:** 
    *   Used as an alternative for patients who display intolerance or non-responsiveness to Allopurinol. 
    *   Considered the most effective drug for lowering serum uric acid levels.
    *   *Contraindication:* Unlike Allopurinol, it is *not* indicated for the management of malignancy-associated hyperuricaemia.
*   **Adverse Effects:** Generally well-tolerated, but can cause diarrhoea, nausea, and headache. 

---

### Important Drug Interactions (Class Effect)
Because xanthine oxidase is responsible for the metabolism of several other purine-based compounds, inhibiting this enzyme leads to dangerous drug accumulations:
*   **[[Azathioprine]] and Mercaptopurine (6-MP):** Both of these immunosuppressant/chemotherapy drugs are metabolized by xanthine oxidase. Co-administration with Allopurinol or Febuxostat causes toxic accumulation, leading to severe bone marrow suppression. If co-administration is absolutely necessary, their doses must be drastically reduced.
*   **Theophylline:** Levels of this bronchodilator can also be dangerously elevated. 

> **Mnemonic for Interactions:**
> **"A-M-T"** is blocked by Allopurinol/Febuxostat:
> **A** = Azathioprine
> **M** = Mercaptopurine
> **T** = Theophylline

---

### Initiation of Therapy (Prophylactic Cover)
Initiating any urate-lowering therapy (like Allopurinol or Febuxostat) causes rapid shifts in tissue urate stores, which can paradoxically precipitate an acute attack of gout. 
*   **Management:** Patients must be provided with concurrent prophylactic cover using an NSAID or colchicine for the first 1 to 2 months of initiating xanthine oxidase inhibitor therapy.

---

### Comparison of Uric Acid Synthesis Inhibitors

| Feature | Allopurinol | Febuxostat |
| :--- | :--- | :--- |
| **Chemical Nature** | Purine analog | Non-purine derivative |
| **Status in Therapy** | First-line / Drug of choice | Alternative (for intolerance/failure) |
| **Active Metabolite** | Generates Alloxanthine (Oxypurinol) | None clinically significant |
| **Use in Tumor Lysis Syndrome** | Yes | No |
| **Severe Cutaneous Risks** | High risk of SJS (associated with HLA-B*58:01) | Lower risk, but still present |
| **Interaction with Azathioprine/6-MP** | Yes (Major toxicity) | Yes (Major toxicity) |
| **Requirement for NSAID/Colchicine Cover**| Yes | Yes |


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
