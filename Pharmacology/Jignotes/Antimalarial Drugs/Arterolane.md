---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1179
---

# Arterolane

**Arterolane** is a synthetic antimalarial agent that is functionally grouped with the artemisinins and utilized exclusively as part of an Artemisinin-based combination therapy ([[ACT regimens for Uncomplicated Falciparum Malaria|ACT]]) for the treatment of [[malaria]]. 

#### Classification and Pharmacology
*   **Class:** Antimalarial drugs (Grouped functionally under artemisinins / ACT components) [i].
*   **Route of Administration:** Available for **oral use only** [i]. 
*   **Therapeutic Strategy:** It is never used as a monotherapy to prevent the development of parasite resistance. It is always co-formulated with a longer-acting partner drug to ensure complete eradication of the malarial parasites [i].

#### Clinical Use and Combination Therapy
Arterolane is specifically co-formulated with [[piperaquine]] to treat acute, uncomplicated falciparum malaria. 

*   **Fixed-Dose Combination (FDC):** Arterolane-piperaquine
*   **Approval Status:** This specific combination is currently **approved only for adults** [i].
*   **Trade Name:** Synriam [i].

**Dosage Regimen:**
| Drug Component | Dose per capsule | Frequency | Duration |
| :--- | :--- | :--- | :--- |
| **Arterolane** (as maleate) | 150 mg | Once daily (OD) | 3 days |
| **Piperaquine** | 750 mg | Once daily (OD) | 3 days |

*Note: The standard adult regimen is 1 capsule of Synriam taken once daily for exactly 3 consecutive days [i].*

> [!warning] Diagram Alert
> flowchart showing the role of arterolane-piperaquine fixed dose combination in the treatment algorithm of uncomplicated plasmodium falciparum malaria

#### Adverse Effects
Because arterolane is utilized as part of an ACT regimen, its adverse effect profile aligns with the general tolerability of artemisinin-based therapies. It is generally well-tolerated, but patients may experience:
*   **Gastrointestinal:** Nausea, vomiting, and abdominal pain [i].
*   **General/Systemic:** Dizziness, headache, itching, and drug fever [i].
*   **Precautions (Interactions):** Concurrent administration of ACTs with drugs that prolong the Q-T interval (like certain antiarrhythmics, Antidepressant Drugs, and phenothiazines) should be done with extreme caution due to an increased risk of cardiac conduction defects [i].

#### Mnemonic for Arterolane 
To remember the specific combination, brand, and target group:
**"Adults Prefer Pills Once Daily: S-A-P"**
*   **A**dults only (Approval)
*   **P**ills **O**nce **D**aily (1 pill OD for 3 days)
*   **S**ynriam = **A**rterolane + **P**iperaquine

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
