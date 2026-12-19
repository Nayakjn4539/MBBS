---
status: pending
tags: []
subject: Biochemistry
topic: Heavy Metal Poisoning
up: 707
---

# Dichlorodiphenyltrichloroethane

### Dichlorodiphenyltrichloroethane (DDT) Toxicity

**Overview and Environmental Impact**
*   **Chemical Class:** DDT belongs to the class of chlorinated hydrocarbons, which are widely used in agricultural practice as [[pesticides]] and [[insecticides]].
*   **Environmental Persistence:** It is notorious for its extremely long half-life, maintaining a persistent stay in the environment for up to 20 years.
*   **Related Compounds:** Other chlorinated hydrocarbons such as aldrin and dieldrin share a similar biochemical profile and exert comparable toxic effects on humans.

**Toxicokinetics and Pathophysiology**
*   **Solubility:** DDT is highly fat soluble.
*   **Accumulation:** Because of its high lipid solubility, it preferentially deposits and accumulates in adipose tissue rather than being metabolized or eliminated.
*   **Excretion:** It is not effectively excreted from the human body. Consequently, repeated environmental or occupational exposure leads to a continuous, progressive increase in its concentration within the body's tissues.

> [!warning] Diagram Alert
> flowchart showing the ingestion or exposure to DDT its accumulation in adipose tissue due to high fat solubility and its subsequent neurotoxic effects on the nervous system

**Clinical Manifestations of Toxicity**
The toxic accumulation of DDT primarily targets the nervous system, leading to severe hyper-excitability. Key clinical features include:
*   Nervous irritability
*   Muscle twitching
*   [[Seizures|Convulsions]]

**Mnemonic to remember DDT Toxicity:**
Think of **DDT**:
*   **D**eposits in fat (adipose tissue).
*   **D**rives nerves crazy (nervous irritability).
*   **T**witching and Tremors (muscle twitching and convulsions).

**Contextual Note: Chlorinated Hydrocarbons vs. Heavy Metal Poisoning**
Although frequently studied together under environmental and industrial hazards, DDT is a synthetic organic pesticide, completely distinct from inorganic pollutants like heavy metals. For clarity in toxicological classification:

| Toxin Category | Examples | Key Toxicity Mechanism / Manifestation |
| :--- | :--- | :--- |
| **Chlorinated Hydrocarbons** | Dichlorodiphenyltrichloroethane (DDT), aldrin, dieldrin | Highly fat soluble; accumulates in adipose tissue; causes convulsions and muscle twitching. |
| **Heavy Metals** | [[Lead]], [[Mercury]], [[Cadmium]], [[Arsenic]] | Binds to sulfhydryl groups (Arsenic); causes [[Urea Cycle\|encephalopathy]] and [[Definition and Classification of Anemia\|anemia]] (Lead); causes specific syndromes like Minamata disease (Mercury) or Itai-itai disease (Cadmium). |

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
