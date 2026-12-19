---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1268
---

# Gemcitabine

Gemcitabine is a widely used antineoplastic agent belonging to the class of [[antimetabolites]]. Specifically, it is a difluoro pyrimidine nucleoside analog of deoxycytidine. 

#### Mechanism of Action (Pharmacodynamics)
Gemcitabine acts as a prodrug and requires intracellular activation. Its cytotoxicity is unique compared to other antimetabolites like [[cytarabine]] because its effects are not exclusively confined to the [[Cell Cycle|S phase]] of the cell cycle, but rather it affects multiple phases.

1. **Cellular Entry:** Gemcitabine enters the target cells primarily via distinct nucleoside transporters, the major route being ENT1 (SLC29A1), along with CNT1 (SLC28A1) and a nucleobase transporter.
2. **Phosphorylation:** Once inside, it is phosphorylated by the enzyme deoxycytidine kinase (dCK) into its initial monophosphate form, dFdCMP. 
3. **Active Metabolites:** It is subsequently converted into its active di- and triphosphate forms (dFdCDP and dFdCTP). 

| Active Metabolite | Mechanism of Cytotoxicity |
| :--- | :--- |
| **dFdCDP** | Acts as a stoichiometric inhibitor of ribonucleoside diphosphate reductase (RNR). This critically depletes the deoxyribonucleotide pools required for [[DNA Replication\|DNA synthesis]]. |
| **dFdCTP** | Competes directly with endogenous dCTP as a weak inhibitor of [[DNA polymerase]]. It incorporates into the growing DNA strand, which causes DNA strand termination that is highly resistant to cellular DNA repair mechanisms. This process triggers [[apoptosis]]. |

> [!warning] Diagram Alert
> Flowchart illustrating the cellular uptake of gemcitabine via ENT1, its stepwise phosphorylation by deoxycytidine kinase, and the dual inhibitory actions of dFdCDP and dFdCTP on DNA synthesis and repair

#### Pharmacokinetics (ADME)

* **Administration:** Administered via intravenous infusion.
* **Metabolism:** It is rapidly inactivated via deamination by cytidine deaminase (an enzyme present in both tumor cells and systemic circulation) into difluorodeoxyuridine (dFdU), which is not cytotoxic.
* **Excretion:** Both the parent drug and its inactive metabolite (dFdU) are predominantly excreted in the urine. 
* **Half-life:** It exhibits a very short plasma half-life of approximately 15 minutes. 
* **Special Populations:** Women and elderly patients tend to clear the drug more slowly. In patients with significant renal dysfunction, the dFdU metabolite and its triphosphates can accumulate to potentially toxic levels.
* **Infusion Rate Considerations:** The conversion of gemcitabine to dFdCMP by deoxycytidine kinase becomes saturated at infusion rates of roughly $10 \text{ mg/m}^2/\text{min}$. Prolonging the infusion (e.g., 150 minutes at a fixed rate) increases the intracellular formation of active dFdCTP but simultaneously increases the risk and severity of myelosuppression.

#### Clinical Uses
Gemcitabine is highly effective in treating various solid tumors. It is notably recognized as a first-line or core therapy in several oncology regimens:
* **Pancreatic cancer** (often used as single-agent therapy or in combination).
* **Non-small cell lung cancer (NSCLC)** (frequently administered with [[cisplatin]]).
* **[[Ovarian cancer]]**.
* **[[Breast cancer]]**.
* **Bladder cancer** (often combined with cisplatin).

*Note:* Its ability to inhibit DNA repair makes it highly synergistic with other cytotoxic modalities, particularly platinum compounds and [[radiation therapy]].

#### Adverse Effects & Toxicity
The adverse effect profile is prominent and requires careful monitoring:

* **Myelosuppression:** This is the most common and dose-limiting toxicity.
* **Gastrointestinal:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
* **Organ Toxicity:** Hepatic toxicity (hepatic impairment) and renal impairment. 
* **Neurological:** Paresthesias and rare occurrences of posterior leukoencephalopathy syndrome.
* **Other:** [[Hemolytic uremic syndrome]] (rare but severe), and [[fever]].

#### Mnemonic
To easily recall the core features of Gemcitabine, remember the acronym **GEM**:
* **G** - **Gastrointestinal cancers** (Mainly Pancreatic cancer, where it is a cornerstone drug).
* **E** - **Enzyme inhibitor** (It inhibits both DNA polymerase and ribonucleoside diphosphate reductase).
* **M** - **Myelosuppression** (The major dose-limiting toxicity) and **Multiple phases** (Unlike cytarabine, it acts on multiple phases of the cell cycle).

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
