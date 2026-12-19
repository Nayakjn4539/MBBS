---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1146
---
# Enfuvirtide

### **Enfuvirtide (T-20)**

**Enfuvirtide** is a synthetic 36-amino-acid polypeptide that belongs to the class of antiretroviral drugs known as entry inhibitors or fusion inhibitors. It is utilized in the management of [[Human Immunodeficiency Virus]] (HIV-1) infections, specifically as a salvage therapy for patients who have developed resistance to multiple other antiretroviral agents. 

> [!warning] Diagram Alert
> Schematic representation of the HIV life cycle highlighting the viral envelope fusing with the host CD4 cell membrane, showing the exact site where Enfuvirtide binds to the viral transmembrane glycoprotein gp41 to block the six-helix bundle formation

#### **Mechanism of Action**
To successfully infect a cell, the HIV-1 virion must fuse its outer lipid membrane with the host cell membrane of CD4+ T cells. 
*   This fusion is mediated by a conformational change in the viral transmembrane glycoprotein gp41.
*   **Enfuvirtide** binds directly to a hydrophobic groove in the **N36 coil** of gp41.
*   By binding to this region, it prevents the interaction between the **N36** and **C34** sequences of gp41.
*   This blockade prevents the formation of the **six-helix bundle** that is absolutely critical for viral membrane fusion and subsequent entry of the viral RNA into the host cell.
*   *Note:* It is broadly effective against HIV-1 isolates but is **not active against HIV-2**.

#### **Indications and Clinical Use**
*   **Target Population:** FDA-approved strictly for treatment-experienced patients (adults and children weighing ≥ 11 kg) who demonstrate ongoing [[Hepatitis B#Viral Replication|viral replication]] despite current antiretroviral therapy.
*   **Combination Therapy:** Always used in combination with other antiretroviral agents to suppress HIV replication and delay resistance.
*   **Limitations:** Its clinical utility is highly restricted by its high cost and the inconvenience of its route of administration (subcutaneous injection twice daily), making it a drug of last resort.

#### **Pharmacokinetics (ADME)**
| Parameter | Description |
| :--- | :--- |
| **Administration** | Given via subcutaneous injection (as a peptide, it would be degraded in the GI tract if given orally). It must be reconstituted prior to administration. |
| **Absorption & Bioavailability** | Readily absorbed with a high systemic bioavailability of 84%. Injection site location does not significantly alter pharmacokinetics. |
| **Half-life (t1/2)** | Mean elimination half-life is **3.8 hours**, which necessitates a burdensome **twice-daily dosing** schedule, often leading to medication adherence issues. |
| **Drug Interactions** | Unlike many other ARVs (especially [[protease inhibitors]] and NNRTIs), Enfuvirtide is **not** known to significantly alter or inhibit cytochrome P450 enzymes, meaning it lacks major pharmacokinetic drug interactions. |

#### **Adverse Effects**
*   **Injection-site reactions:** This is the most prominent and dose-limiting toxicity. Occurs in almost **98% of patients**.
    *   Symptoms include intense pain, erythema, and induration.
    *   About 80% of patients develop palpable subcutaneous nodules or cysts at the injection sites.
*   **Infections:** Associated with an increased incidence of bacterial pneumonia and lymphadenopathy.
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** Rare but can occur, presenting as rash, fever, or chills. 

#### **Viral Resistance**
*   HIV-1 can develop resistance to Enfuvirtide through specific point mutations in the enfuvirtide-binding domain of gp41 (amino acids 36-45).
*   Because its mechanism is entirely distinct from reverse transcriptase inhibitors, protease inhibitors, and [[integrase inhibitors]], it retains full activity against mutant viral strains that are highly resistant to those classical drug classes.

---

### **Mnemonics**

**1. Mechanism and Target:**
**"En-FU-virtide"** = **En**try **Fu**sion inhibitor. 
To remember the target: **"En-FU-virtide prevents the virus from getting to FUrty-one (gp41)"**.

**2. Key characteristics of Enfuvirtide (T-20):**
Think **T-20**:
*   **T**argets gp41.
*   **2** times a day dosing.
*   **0** oral bioavailability (Must be given S/C).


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
