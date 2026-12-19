---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1379
---

# d-Penicillamine

### Overview of d-Penicillamine

**d-Penicillamine** is a highly effective chelating agent utilized primarily in the management of `heavy metal toxicity. It exerts its pharmacological effect by physically trapping metal ions to form stable, water-soluble complexes. Once formed, these complexes are rapidly eliminated from the body via renal excretion.

- **Primary Indication:** It is the primary chelator used in the management of copper poisoning.
- **Secondary Chelation:** It is also known to chelate `zinc, which plays a role in some of its adverse effect profile.

> [!warning] Diagram Alert
> mechanism of action of chelating agents trapping heavy metals into water soluble complexes for urinary excretion

### Pharmacokinetics and Administration

The clinical administration of `d-penicillamine requires careful titration because of a high incidence of adverse effects (occurring in approximately 40% of patients).

- **Route of Administration:** Oral
- **Absorption:** Incomplete; only about 50% of the administered oral dose is absorbed into the systemic circulation.
- **Peak Plasma Concentration:** Reached relatively quickly, within 1 to 2 hours post-ingestion.
- **Excretion:** Excreted primarily through the `urine.
- **Dosing Strategy:** Treatment must always be initiated with _low doses_ and increased very gradually. This step-wise titration is crucial to minimize the high risk of unwanted toxicities.

### Adverse Effects

The toxicity profile of `d-penicillamine` is extensive and necessitates strict clinical and laboratory monitoring (including skin, blood, kidney, lung, and liver evaluations). If mild effects like rashes or `stomatitis occur, they may resolve simply by lowering the dosage. However, severe reactions necessitate immediate cessation of therapy.

| System / Category             | Specific Adverse Effects                                         | Pathological Notes / Mechanisms                                                                                     |
| :---------------------------- | :--------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------ |
| **Dermatological & Mucosal**  | `Rashes, `stomatitis`                                            | Most common unwanted effects.                                                                                       |
| **Gastrointestinal**          | `Anorexia, `nausea, `vomiting                                    | Common systemic complaints during early therapy.                                                                    |
| **Sensory**                   | [[Dysgeusia]] (Disturbances of taste)                            | Directly related to the inadvertent chelation and depletion of `zinc`.                                              |
| **Renal**                     | [[Proteinuria]], [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]                          | `Proteinuria` occurs in ~20% of patients. Manifests specifically as `membranous glomerulopathy.                     |
| **Hematological**             | `Thrombocytopenia, [[leukopenia]], `aplastic anaemia             | Requires strict hematological monitoring. Dose reduction or cessation is mandatory if cytopenias develop.           |
| **Autoimmune / Neurological** | [[Myasthenia gravis]], [[Goodpasture syndrome]], [[thyroiditis]] | Long-term therapy can induce severe `autoimmune conditions. `Goodpasture syndrome` has resulted in rare fatalities. |
| **Pulmonary**                 | `Bronchoalveolitis                                               | Uncommon, but causes severe [[Common Respiratory symptoms#Dyspnea\|dyspnea]].                                       |

### Contraindications & Drug Interactions

| Category                       | Clinical details                                                                                                                     |
| :----------------------------- | :----------------------------------------------------------------------------------------------------------------------------------- |
| **Absolute Contraindications** | Active `leukopenia` or `aplastic anaemia`.                                                                                           |
| **Co-morbidities**             | Pre-existing `autoimmune conditions` (e.g., `thyroiditis`, `myasthenia gravis`).                                                     |
| **Drug Interactions**          | Concomitant use with gold compounds is strictly avoided (as `d-penicillamine` is a metal chelator and will interact negatively). |

### Memory Aid: Mnemonic for d-Penicillamine Toxicity

To remember the extensive adverse effects of d-Penicillamine, use the mnemonic **"MR. PT BAG"**:

- **M** – `Myasthenia gravis` (induced by long term use)
- **R** – `Rashes` (and stomatitis)
- **P** – `Proteinuria` (Membranous glomerulopathy)
- **T** – **T**aste disturbances (due to `zinc` loss)
- **B** – `Bronchoalveolitis`
- **A** – `Aplastic anaemia` (and other cytopenias)
- **G** – `Goodpasture syndrome`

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
