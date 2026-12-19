---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1120
---

# NS5B polymerase and its inhibitors

### NS5B Polymerase 

NS5B polymerase is an essential viral enzyme encoded by the [[Hepatitis C|hepatitis C virus]] (HCV). 
*   **Classification:** It is an RNA-dependent RNA polymerase (RdRp).
*   **Function:** It serves as the catalytic enzyme required for the transcription and replication of the HCV RNA genome. It synthesizes the complementary negative-strand RNA using the positive-strand viral genome as a template, which is then used to produce multiple new positive-strand viral RNA genomes.

> [!warning] Diagram Alert
> mechanism of action of NS5B polymerase inhibitors in terminating HCV RNA synthesis

---

### NS5B Polymerase Inhibitors

NS5B polymerase inhibitors belong to a broader class of direct-acting antivirals (DAAs) used to treat hepatitis C infection. By targeting this specific enzyme, these drugs halt viral replication. 

**Mnemonic:**
> To remember the drug suffix for this class, remember: **"B is for Buvir and Building RNA."**
> Drugs targeting NS5**B** almost always end in the suffix **"-buvir"** (e.g., [[sofosbuvir]], dasabuvir).

#### 1. Nucleotide/Nucleoside Analog Inhibitors (NIs)
*   **Mechanism of Action:** These agents mimic the natural building blocks of RNA. They are incorporated into the growing viral RNA chain by the NS5B polymerase, resulting in premature chain termination and halting HCV replication.
*   **Resistance:** Because the active site of the NS5B polymerase is highly conserved across all HCV genotypes, NIs typically have a very high barrier to [[Abacavir#Viral Resistance|viral resistance]] and pan-genotypic activity.

#### 2. Non-Nucleoside Inhibitors (NNIs)
*   **Mechanism of Action:** These agents bind to various allosteric surface pockets on the NS5B polymerase rather than the active catalytic site. This binding induces a conformational change that prevents the enzyme from effectively synthesizing RNA.
*   **Resistance:** They generally have a lower barrier to resistance compared to NIs and possess a narrower spectrum of genotypic activity.

---

### Key Pharmacological Agents

#### Sofosbuvir
Sofosbuvir is the prototypical and most widely used NS5B polymerase inhibitor. It is a nucleotide analog prodrug.

*   **Activation:** It is sequentially metabolized by host cellular enzymes to a pharmacologically active nucleoside analogue triphosphate. The intermediate metabolite is GS-566500, which can be fully activated by kinases or inactivated by phosphatases to GS-331007. The active triphosphate metabolite remains undetected in the plasma.
*   **Pharmacokinetics:**
    *   *Bioavailability:* The absolute oral bioavailability is unknown but absorption is rapid. Administration with a high-fat meal increases systemic exposure (AUC) by 67%–91%, though this is not clinically meaningful.
    *   *Excretion:* Primarily cleared via [[Excretion of Drugs#Renal Excretion|renal excretion]]. Approximately 82% of the dose is recovered in the urine (largely as the inactive metabolite).
*   **Special Considerations in Renal Impairment:** Systemic exposure (AUC) of sofosbuvir and its intermediate metabolite increases significantly (by 171% and 244%, respectively) in patients with severe renal impairment. 
*   **Adverse Effects:** Generally well tolerated; common side effects in combination regimens include headache, fatigue, diarrhea, and nausea.

#### Dasabuvir
*   A non-nucleoside NS5B polymerase inhibitor. 
*   It is exclusively utilized as part of a fixed-dose multi-drug regimen (e.g., paritaprevir/[[ritonavir]]/ombitasvir + dasabuvir) to treat specific HCV genotypes.

---

### Combination Therapies and Clinical Application

To prevent the development of drug-resistant mutants and achieve a sustained virologic response (SVR), NS5B polymerase inhibitors are always used in combination with other direct-acting antivirals (DAAs), such as NS5A replication complex inhibitors and NS3/NS4A protease inhibitors.

| Fixed-Dose Combination | Drug Classes Included | Clinical Notes |
| :--- | :--- | :--- |
| **Ledipasvir/Sofosbuvir** | NS5A Inhibitor + NS5B Inhibitor | Highly effective, well-tolerated once-daily pill for HCV. |
| **Sofosbuvir/Velpatasvir** | NS5B Inhibitor + NS5A Inhibitor | Pan-genotypic regimen. |
| **Sofosbuvir/Velpatasvir/Voxilaprevir** | NS5B Inhibitor + NS5A Inhibitor + NS3/NS4A Protease Inhibitor | Second-line treatment for patients who have previously failed a DAA regimen. High efficacy even if resistance-associated substitutions (RASs) to NS3, NS5A, or NS5B are present prior to treatment. |
| **Paritaprevir/Ritonavir/Ombitasvir + Dasabuvir** | Protease Inhibitor + Pharmacokinetic Enhancer + NS5A Inhibitor + NS5B Inhibitor | Used for targeted HCV genotypes; ritonavir is used solely to boost the levels of paritaprevir. |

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
