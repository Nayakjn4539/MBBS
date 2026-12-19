---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1266
---

# Doxyfluridine

### Overview of Doxyfluridine

Doxyfluridine is a second-generation oral prodrug of [[5-Fluorouracil]] (5-FU). While it is widely approved for use in India and several Asian countries, it has not yet received approval from the US-FDA. 

### Mechanism of Action and Pharmacokinetics

The pharmacological design of Doxyfluridine allows it to overcome the pharmacokinetic limitations of traditional 5-Fluorouracil therapy.
* **Bypassing Gut Metabolism:** Orally administered 5-Fluorouracil is typically destroyed rapidly by dihydropyrimidine dehydrogenase in the gut wall. Doxyfluridine successfully circumvents this degradation, making it highly effective via the oral route. 
* **Targeted Intracellular Activation:** Once Doxyfluridine is absorbed and enters the target cells, it is enzymatically converted into active 5-Fluorouracil by pyrimidine phosphorylase. 
* **Tumor Selectivity:** High levels of pyrimidine phosphorylase are expressed specifically in esophageal carcinoma, [[breast carcinoma]], hepatic carcinoma, and [[pancreatic carcinoma]] cells. This targeted enzymatic conversion results in higher drug concentrations directly within the tumor cells compared to normal tissues.

> [!warning] Diagram Alert
> Flowchart illustrating the oral absorption of Doxyfluridine, its evasion of gut dihydropyrimidine dehydrogenase, systemic distribution, cellular uptake, and specific enzymatic conversion to 5-FU by pyrimidine phosphorylase inside tumor cells

### Therapeutic Indications

Doxyfluridine is utilized either as a standalone therapy or in combination with other antineoplastic agents for the treatment of various malignancies.
* Gastrointestinal cancers that are metastatic to the liver.
* Hepatic carcinoma.
* Breast carcinoma.

### Dosage and Administration

| Parameter | Details |
| :--- | :--- |
| **Standard Dose** | 800 mg taken 3 times a day |
| **Route of Administration** | Oral |
| **Common Brand Name** | CORCIDOX (available as 200 mg capsules) |

### Adverse Effects

Despite its targeted mechanism of action, the conversion to 5-Fluorouracil can still lead to notable systemic and localized toxicities. The prominent adverse effects include:
* [[Diarrhoea]].
* Stomatitis.
* Bone marrow depression.
* [[Hearing loss]].
* Neuritis.

### Mnemonic

To easily remember the distinct adverse effects of **D**oxyfluridine, use the mnemonic **"D-BONE"**:
* **D**iarrhoea
* **B**one marrow depression
* **O**totoxicity (Hearing loss)
* **N**euritis
* **E**ating hurts (Stomatitis)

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
