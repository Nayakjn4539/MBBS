---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1312
---

# Bortezomib

**Bortezomib** is a first-generation member of the proteasome inhibitors class of anticancer drugs. It is utilized primarily as a backbone therapy in the treatment of specific hematologic malignancies. Other drugs in this class include the oral agent ixazomib and the intravenous agent carfilzomib. 

#### Mechanism of Action
Malignant cells are highly dependent on the suppression of normal apoptotic pathways to survive and proliferate. Bortezomib targets this dependency through the following mechanisms:
*   **Direct Proteasome Inhibition:** It binds reversibly to the β5 subunit of the 20S core of the 26S [[proteasome]]. This directly inhibits its chymotrypsin-like activity.
*   **Promotion of Apoptosis:** By inhibiting the proteasome, the drug prevents the degradation of pro-apoptotic factors, which then accumulate and promote programmed cell death ([[apoptosis]]).
*   **Blockade of NF-κB Pathway:** 
    *   Under normal conditions, NF-κB (a transcription factor that promotes cell survival) is kept inactive in the cytosol by binding to its inhibitor, IκB.
    *   In response to cellular stress (like [[hypoxia]] or [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]]), IκB is ubiquitinated and degraded by the proteasome. This releases NF-κB, which translocates to the nucleus to activate anti-apoptotic and survival genes (e.g., cyclin D1, BCL-2).
    *   **Bortezomib** blocks the proteasomal degradation of IκB, trapping NF-κB in the cytosol and effectively downregulating tumor survival responses.

> [!warning] Diagram Alert
> mechanism of action of bortezomib showing 26s proteasome inhibition and nf-kb pathway blockade

#### Therapeutic Indications
*   **[[Multiple Myeloma]]:** It is widely used as a cornerstone or backbone therapy. It is frequently combined with [[dexamethasone]] (a glucocorticoid) to induce remission. 

#### Pharmacokinetics and Administration
*   **Routes of Administration:** It can be administered via intravenous administration (IV) or subcutaneous administration (SC). 
*   **Clinical Pearl for Route Selection:** The subcutaneous route is strongly preferred in clinical practice because it is associated with a significantly lower incidence of [[Inherited Peripheral Neuropathy|peripheral neuropathy]] compared to the IV route.

#### Adverse Effects and Toxicity Management
Treatment with bortezomib is associated with several distinct adverse effects that require monitoring and prophylactic management. 

| Adverse Effect | Clinical Features & Management |
| :--- | :--- |
| **Peripheral Neuropathy** | A major dose-limiting toxicity. Changing administration from IV to the subcutaneous route minimizes this risk. |
| **Myelosuppression** | Includes [[Drug Induced Thrombocytopenia\|thrombocytopenia]], [[Definition and Classification of Anemia\|anemia]], and [[neutropenia]]. Requires regular monitoring of the complete blood count. |
| **Herpes Zoster Reactivation** | The drug significantly increases the risk of shingles. **Mandatory Management:** All patients receiving bortezomib must be placed on antiviral prophylaxis (e.g., acyclovir). |
| **Gastrointestinal Disturbances**| Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease\|diarrhea]] are common. |
| **General Symptoms** | Fatigue and [[fever]] can occur frequently during cycles of therapy. |

*Note: Visual learning tools like the "Chemo Man" diagram are highly useful for recalling these classic toxicities across different anticancer drugs.*

#### 🧠 Mnemonic for Bortezomib Toxicities
Remember **"BORT"** for **Bortezomib**:
*   **B** - **B**one marrow suppression (myelosuppression)
*   **O** - **O**utbreaks of Zoster (Requires antiviral prophylaxis)
*   **R** - **R**oute matters (SC preferred over IV)
*   **T** - **T**ingling and numbness (peripheral neuropathy)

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
