---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1045
---
# BPaL regimen

### Overview of the BPaL Regimen
The **BPaL regimen** is a novel, short-course, three-drug combination therapy approved by the FDA for the treatment of highly resistant forms of **[[tuberculosis]]** (TB). It represents a significant advancement in the pharmacotherapy of **[[Mycobacterium tuberculosis]]** by shortening the treatment duration of highly resistant strains from the traditional 18–20 months to just 6 months.

### Indications
*   **[[Extensively drug-resistant TB]] (XDR-TB)**
*   Treatment-intolerant or non-responsive **multidrug-resistant TB (MDR-TB)**

> [!warning] Diagram Alert
> Flowchart illustrating the synergistic mechanisms of action of Bedaquiline, Pretomanid, and Linezolid on the Mycobacterium tuberculosis cell structure and metabolism

### Components and Mechanisms of Action
The regimen consists of three potent antitubercular drugs, each with a distinct mechanism of action designed to provide both bactericidal and sterilizing activity against actively dividing and dormant bacilli.

#### 1. Bedaquiline (B)
*   **Class:** Diarylquinoline
*   **Mechanism of Action:** Targets and inhibits **subunit c of ATP synthase** in *M. tuberculosis*. This disrupts the proton pump activity, thereby depriving the bacillus of cellular energy (ATP depletion).
*   **Spectrum:** Potent against both replicating and non-replicating (dormant) persister bacilli.

#### 2. [[Pretomanid]] (Pa)
*   **Class:** Nitroimidazole (Prodrug)
*   **Mechanism of Action:** 
    *   *Under aerobic conditions:* Inhibits **mycolic acid** biosynthesis by blocking cell wall production.
    *   *Under anaerobic/dormant conditions:* Generates reactive nitrogen species (NO release) that poison and kill dormant bacilli. 

#### 3. [[Linezolid]] (L)
*   **Class:** Oxazolidinone
*   **Mechanism of Action:** Inhibits bacterial **protein synthesis** by binding to the 23S ribosomal RNA of the 50S subunit, preventing the formation of the 70S initiation complex.
*   **Role in BPaL:** Highly efficacious sterilizing agent against resistant strains; designated as a WHO Group A drug for MDR-TB.

### Clinical Pharmacology & Adverse Effects 

| Drug | Key Pharmacokinetic Features | Major Adverse Effects / Toxicities |
| :--- | :--- | :--- |
| **Bedaquiline** | Metabolized by **CYP3A4**; very large volume of distribution; extremely long terminal half-life (~5.5 months). Food increases absorption. | **QT prolongation** (requires serial ECG monitoring), nausea, diarrhea, and [[Alcohol Toxicity\|hepatotoxicity]]. |
| **Pretomanid** | Metabolized partially by **CYP3A4**; systemic exposure increases with food. | **Hepatotoxicity**, headaches, insomnia, and potential male fertility issues (under investigation). |
| **Linezolid** | 100% oral bioavailability; does not require dose reduction in renal dysfunction. | Mitochondrial toxicities with prolonged use: **bone marrow suppression** (requires complete blood count monitoring), **[[Inherited Peripheral Neuropathy\|peripheral neuropathy]]**, **optic neuropathy**, and [[Metabolic Acidosis\|lactic acidosis]]. |

### Important Clinical Considerations
*   **Duration:** The entire regimen is administered orally for exactly **6 months** (26 weeks), dramatically improving patient compliance.
*   **Drug-Drug Interactions:** Because **Bedaquiline** and **Pretomanid** are substrates for **CYP3A4**, co-administration with strong CYP3A4 inducers (e.g., [[Rifampin]], [[Efavirenz]]) must be avoided as they significantly reduce drug exposure and efficacy.
*   **Toxicity Monitoring:** Patients on this regimen must undergo strict monitoring for:
    1.  **ECG** for QT prolongation (due to Bedaquiline).
    2.  **Complete blood count** (CBC) for myelosuppression (due to Linezolid).
    3.  **[[Liver function tests]]** (LFTs) for hepatotoxicity (due to Bedaquiline and Pretomanid).
    4.  Visual acuity and neurological exams for optic neuropathy and peripheral neuropathy (due to Linezolid).

> **Mnemonic:** **BPaL** Toxicities
> **B** - **B**eats skipped (**QT prolongation** from Bedaquiline)
> **P** - **P**rolonged Liver enzymes (**Hepatotoxicity** from Pretomanid & Bedaquiline)
> **a**
> **L** - **L**ow blood counts & **L**ong nerve damage (**Myelosuppression** & **Peripheral neuropathy** from Linezolid)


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
