---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1099
---

# Peramivir

**Overview**
Peramivir is a relatively new, single-dose intravenous antiviral agent approved by the US-FDA for the treatment of acute uncomplicated [[influenza]]. It is particularly beneficial for patients who are unable to tolerate oral or inhaled medications, or those presenting with [[oseltamivir]]-resistant strains.

**Mechanism of Action**
* Like other drugs in its class, Peramivir acts as a selective and competitive inhibitor of the influenza viral neuraminidase enzyme.
* By inhibiting this enzyme, the drug prevents the cleavage of cellular receptors (sialic acid residues), which checks the release and limits the spread of newly formed virions from the infected host cell to adjacent healthy cells.

> [!warning] Diagram Alert
> flowchart showing the viral replication cycle of influenza highlighting the specific blockade of progeny release by neuraminidase inhibitors at the host cell membrane

**Antimicrobial Spectrum**
Peramivir possesses a broad-spectrum activity covering multiple strains of the [[influenza virus]]:
* **[[Influenza\|Influenza A]]**: Strongly active against seasonal strains, as well as emerging pandemic strains like **swine flu** (H1N1) and **bird flu** (H5N1).
* **Influenza B**: Exhibits more potent *in vitro* activity against Influenza B compared to other neuraminidase inhibitors (such as oseltamivir and [[zanamivir]]), which are intrinsically less susceptible.
* **Resistant Strains**: Effective against several emerging strains of the Influenza A virus that exhibit resistance to oseltamivir.

**Pharmacokinetics**

| Parameter | Pharmacokinetic Profile |
| :--- | :--- |
| **Route of Administration** | Intravenous (IV) |
| **Oral Bioavailability** | Not applicable (formulated for IV use only) |
| **Plasma Protein Binding** | Low (< 30%) |
| **Metabolism** | Negligible |
| **Elimination Half-life (tÂ½)** | ~ 20 hours |
| **Primary Excretion** | 90% excreted unchanged via the kidneys |
| **Effect of Meals on AUC** | Not applicable |

**Clinical Indications & Efficacy**
* Indicated for the treatment of **acute uncomplicated influenza** in adults.
* Time sensitivity: Must be administered **within 48 hours of symptom onset**, as viral replication is maximal during the first 2 days of infection.
* In multicentric controlled studies, a single IV dose of Peramivir administered early was found to be as effective as a standard 5-day course of oral oseltamivir in reducing the severity and duration of the influenza illness. 

**Dosage and Administration**
* **Standard Dose:** 600 mg administered as a single dose.
* **Administration Method:** The drug must be diluted and injected via an IV infusion slowly over 15-20 minutes.
* **Dose Adjustments:** Mandatory in patients with renal insufficiency. The dose must be reduced if the creatinine clearance (Clcr) is $\le$ 50 mL/min.
* **Commercial Preparation:** Internationally marketed as RAPIVAB (600 mg injection).

**Mnemonic to Remember Peramivir Facts**
**"PERA"**
* **P** - **P**otent against Influenza B and Oseltamivir-resistant strains
* **E** - **E**xcreted via kidneys (90% unchanged $\rightarrow$ requires dose adjustment in [[Acute renal failure|renal failure]])
* **R** - **R**apid single IV dose (600 mg infused over 15-20 mins)
* **A** - **A**dminister strictly within 48 hours of symptom onset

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
