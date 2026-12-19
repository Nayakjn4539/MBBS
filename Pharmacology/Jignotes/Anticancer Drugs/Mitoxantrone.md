---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1289
---

# Mitoxantrone

**Mitoxantrone** is a synthetic anthracenedione derivative (closely related to the anthracyclines like [[doxorubicin]]) that functions as a potent anticancer agent and immunosuppressant. 

#### Mechanism of Action
* **Topoisomerase II Inhibition:** It binds to [[DNA]] and inhibits topoisomerase II, leading to the induction of DNA strand breaks.
* **Inhibition of Synthesis:** By interacting directly with DNA, it disrupts both [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]], effectively halting DNA replication in rapidly dividing cells.

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of action of Mitoxantrone entering the nucleus, binding to DNA, inhibiting topoisomerase II, and ultimately leading to apoptosis of the cancer cell

#### Pharmacological Profile & Advantages
* **Reduced Cardiotoxicity:** Unlike doxorubicin, mitoxantrone lacks the ability to efficiently produce quinone-type free radicals. Consequently, it exhibits a significantly lower risk of cardiotoxicity compared to traditional anthracyclines.
* **Route of Administration:** It is administered strictly via intravenous infusion.

#### Therapeutic Uses
Mitoxantrone is utilized in both oncological and non-oncological settings:

| Indication | Clinical Details & Dosage |
| :--- | :--- |
| **[[Acute Myeloid Leukemia]] (AML)** | Used to induce remission in adults (often combined with [[cytarabine]]). Typical dose: $12 mg/m^2$/day for 3 days. |
| **Advanced Prostate Cancer** | Indicated for hormone-refractory prostate cancer. Typical dose: $12$ to $14 mg/m^2$ every 21 days. |
| **[[Multiple Sclerosis]] (MS)** | Used in late-stage, secondary progressive multiple sclerosis to reduce relapse rates and slow disease progression. Typically given as a short intravenous infusion every 3 months. |
| **Other Malignancies** | Occasionally utilized in the treatment of [[breast carcinoma]], hepatic carcinoma, and [[non-Hodgkin lymphoma]]. |

#### Adverse Effects
While it has a safer cardiac profile than some peers, its toxicity remains dose-limiting:
* **Hematologic:** Acute myelosuppression and severe bone marrow depression are primary dose-limiting toxicities.
* **Gastrointestinal:** Mucositis (mucosal inflammation), nausea, and vomiting (though generally less severe than with doxorubicin).
* **Cardiac:** Cumulative cardiotoxicity and cardiomyopathy can still occur with long-term use, requiring careful monitoring.
* **Dermatologic/Ocular:** Reversible [[Alopecia Areata|alopecia]]. Notably, it can cause a harmless blue-green discoloration of the [[Nail#Nails|nails]] and eyes (and urine). 
* **Secondary Malignancies:** Long-term cumulative risks include the development of secondary [[chronic myeloid leukemia]].

#### Fun Mnemonic to Remember Mitoxantrone
Think of **MITOX**:
* **M** - **M**yelosuppression / **M**ultiple Sclerosis indication
* **I** - **I**ntravenous administration only
* **T** - **T**opoisomerase II inhibitor
* **O** - **O**cular and nail discoloration (blue-green)
* **X** - **X**-tra low cardiotoxicity (compared to Doxorubicin)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
