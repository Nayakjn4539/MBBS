---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1235
---

# Chlorambucil

**Chlorambucil** is a classical, widely utilized antineoplastic drug belonging to the class of [[alkylating agents]]. Specifically, it is categorized as a nitrogen mustard derivative. Due to its mechanism of action, it is classified as a **cell cycle-nonspecific drug** (CCNS), meaning it exerts its cytotoxic effects on malignant cells regardless of their phase in the cell cycle (both resting and actively dividing cells).

### Mechanism of Action
Like other [[nitrogen mustards]], chlorambucil is a **bifunctional alkylating agent**. The core pharmacodynamic steps include:
1. **Intracellular Transformation:** Once inside the target cell, the drug undergoes a chemical reaction to form a highly reactive intermediate alkylating species.
2. **DNA Binding:** This reactive intermediate attacks electron-rich nucleophilic sites on [[DNA|Deoxyribonucleic acid]] (DNA).
3. **Cross-linking:** It creates covalent bonds, leading primarily to **intrastrand cross-linking of DNA** as well as interstrand cross-linking. 
4. **Cellular Death:** The cross-linked DNA cannot be properly replicated or transcribed. This catastrophic damage to the DNA double helix triggers the arrest of tumor growth and ultimately forces the cell into [[apoptosis]] (programmed cell death).

> [!warning] Diagram Alert
> flowchart showing the intracellular activation of nitrogen mustards leading to dna cross linking and subsequent apoptosis in a cancer cell

### Clinical Indications
The therapeutic use of chlorambucil is generally highly targeted toward specific haematological malignancies:
* **Primary Indication:** It is primarily indicated for the treatment of **[[chronic lymphocytic leukemia]]** (CLL).
* It may also be utilized in select combinations for various lymphatic cancers. 

### Pharmacokinetics and Dosing
Chlorambucil is distinct from some other alkylating agents because it is effective via the oral route, allowing for convenient outpatient therapy.
* **Route of Administration:** Oral.
* **Bioavailability and Absorption:** Intestinal absorption and metabolism can vary significantly from patient to patient, causing variations in the achieved plasma concentration.
* **Dosage Guidelines:** 
  * *Induction/Initial Dose:* 4–10 mg/day orally.
  * *Maintenance Dose:* 2 mg/day orally. 
* **Monitoring:** The dose must be carefully adjusted and guided by regular monitoring of the complete blood count (CBC), particularly the platelet count and white blood cell count.

### Adverse Effects and Toxicity 
Because chlorambucil does not strictly differentiate between malignant and rapidly dividing normal cells, its adverse effect profile spans multiple organ systems. 

| System / Category | Description of Adverse Effects |
| :--- | :--- |
| **Haematological** | Severe **myelosuppression** (bone marrow depression) is the dose-limiting toxicity. It causes reductions in [[Functions of Blood\|white blood cells]] (leukopenia) and [[platelets]] (thrombocytopenia). It also leads to marked **[[immunosuppression]]**. |
| **Oncological** | Like all alkylating agents, it is highly **leukemogenic** and mutagenic. Long-term use carries a high risk of inducing secondary malignancies, such as acute leukemia. |
| **Mucocutaneous** | Toxicity to rapidly dividing mucosal cells and hair follicles can lead to oral mucosal ulceration, intestinal denudation, and [[Alopecia Areata\|alopecia]]. |
| **Reproductive** | **Reproductive system toxicity** is prominent, potentially leading to [[premature menopause]] and permanent sterility. |
| **Respiratory** | May cause delayed **pulmonary fibrosis**. |

### Easy to Remember Mnemonic 
To remember the core pharmacological properties of this drug, use the mnemonic **CHLOR**:

* **C** – **Chronic lymphocytic leukemia** (primary clinical use)
* **H** – **Haematological toxicity** (dose-limiting myelosuppression)
* **L** – **Leukemogenic** (can cause secondary acute leukemia)
* **O** – **Oral administration** (unlike many other IV chemotherapeutics)
* **R** – **Resting** and dividing cells are killed (it is a cell cycle-nonspecific drug)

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
