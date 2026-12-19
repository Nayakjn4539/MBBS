---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 201
---

# Uricolytic Enzymes

**Mechanism of Action**
Humans naturally lack the enzyme uricase (also known as urate oxidase). Uricolytic enzymes are exogenous, recombinant preparations of this enzyme used to dramatically lower serum urate levels. 
*   They act by directly oxidizing poorly soluble [[Uric Acid Synthesis Inhibitors|uric acid]] into allantoin.
*   Allantoin is a highly water-soluble, inert metabolite that is easily and rapidly excreted by the [[kidney]].

> [!warning] Diagram Alert
> Biochemical pathway showing the oxidation of Uric Acid to Allantoin by the enzyme Uricase, highlighting the byproduct Hydrogen Peroxide and its relationship to oxidative stress

### Specific Agents

#### 1. Pegloticase
*   **Pharmacology & Structure:** It is a recombinant mammalian uricase covalently coupled with methoxy polyethylene glycol (mPEG). The PEGylation process protects the enzyme from rapid degradation, prolonging its half-life and sojourn in the body.
*   **Administration:** Given via intravenous infusion once every 2 weeks.
*   **Clinical Indication:** Reserved for rare cases of severe, symptomatic refractory gout (i.e., chronic gout that does not respond to standard urate-lowering therapies like allopurinol or [[uricosuric drugs]]). 

#### 2. Rasburicase
*   **Pharmacology & Structure:** A non-PEGylated recombinant urate oxidase.
*   **Clinical Indication:** Primarily indicated for the management and prevention of acute [[Gout and Hyperuricemia|hyperuricemia]] associated with tumor lysis syndrome. This is typically seen in patients with haematological malignancies undergoing rapid cell destruction from cancer chemotherapy.

### Adverse Effects & Contraindications

*   **Immunogenicity and Hypersensitivity:** Because these are foreign proteins, they are highly immunogenic. 
    *   Pegloticase carries a high risk of severe infusion reactions and life-threatening [[anaphylaxis]]. It must only be administered by healthcare professionals in a setting equipped for managing anaphylaxis.
    *   Due to the formation of anti-pegloticase antibodies, the therapeutic response is gradually lost in many patients over time.
*   **Hemolytic Anemia:** Both drugs are strictly contraindicated in patients with [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]].
    *   *Pathophysiology:* The enzymatic breakdown of uric acid into allantoin produces [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$) as a byproduct. In patients lacking the [[glucose-6-phosphate dehydrogenase]] enzyme, red blood cells cannot neutralize this oxidative stress, leading to massive hemolysis.

### Summary Comparison 

| Drug | Enzyme Type | Primary Indication | Administration Route | Key Toxicities & Limitations |
| :--- | :--- | :--- | :--- | :--- |
| **Pegloticase** | PEGylated recombinant uricase | Severe, refractory gout | Intravenous infusion (every 2 weeks) | Anaphylaxis, loss of efficacy due to [[antibodies]] |
| **Rasburicase** | Recombinant urate oxidase | Tumor lysis syndrome | Intravenous infusion | [[Hypersensitivity#Hypersensitivity Reactions\|Hypersensitivity reactions]] |

*Note: Both drugs share an absolute contraindication for use in patients with G6PD deficiency.*

### Mnemonic for Pegloticase

Remember the word **PEG**:
*   **P**roduces highly soluble allantoin
*   **E**xcreted easily by the kidney
*   **G**6PD deficiency is a strict contraindication!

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
