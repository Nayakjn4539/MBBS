---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1273
---

# Vinorelbine

**Vinorelbine** is a newer, semisynthetic member of the [[vinca alkaloids]] class of anticancer drugs. It is structurally and pharmacologically related to [[vinblastine]] but possesses a distinct spectrum of clinical activity and a slightly different toxicity profile. It functions primarily as a microtubule inhibitor or spindle poison.

#### Mechanism of Action
Like other vinca alkaloids, vinorelbine is a cell-cycle specific agent that acts during the **M phase** (mitosis). 
*   **Binding:** It binds specifically to the structural protein tubulin.
*   **Inhibition:** It prevents the polymerization of tubulin dimers into [[microtubules]].
*   **Disruption:** This failure of microtubule assembly disrupts the formation of the mitotic spindle and interferes with normal cytoskeletal function.
*   **Cell Cycle Arrest:** The chromosomes fail to move apart during mitosis, leading to metaphase arrest and subsequent [[apoptosis]] (cell death).

> [!warning] Diagram Alert
> Flowchart illustrating the normal cell cycle highlighting the M-phase and showing where vinca alkaloids like vinorelbine block microtubule polymerization, leading to metaphase arrest

#### Clinical Indications
Vinorelbine has shown significant efficacy in specific solid tumors, distinguishing it somewhat from older vinca alkaloids that are heavily used in hematological malignancies.

*   **First-line therapy:** 
    *   Non-small cell lung cancer (NSCLC): Used either as a single agent or in combination therapy (commonly with [[cisplatin]]).
*   **Second-line therapy:**
    *   Advanced [[breast carcinoma]]
    *   Advanced ovarian carcinoma

#### Adverse Effects
While it shares the general toxicities of cytotoxic agents, its specific profile is notable for significant myelosuppression but relatively lower neurotoxicity compared to other drugs in its class (like [[vincristine]]).

| System / Category | Adverse Effect | Description / Notes |
| :--- | :--- | :--- |
| **Hematological** | [[Neutropenia]] | This is the **dose-limiting toxicity** of vinorelbine. Regular blood counts must be monitored. |
| **Hematological** | Thrombocytopenia | Less marked compared to the profound drop in neutrophils. |
| **Neurological** | Peripheral neuropathy | Less severe and less frequent than that seen with vincristine. |
| **Gastrointestinal** | Nausea and [[Vomiting]] | Generally mild to moderate. |
| **Dermatological** | [[Alopecia Areata\|Alopecia]] | Reversible hair loss can occur. |
| **Local Tissue** | [[Tissue necrosis]] | It is a vesicant. Extravasation during IV infusion can cause severe local irritation, pain, and tissue destruction. |

#### Dosage and Administration
*   **Route:** Administered strictly via slow intravenous injection (typically over 10 minutes) or IV infusion.
*   **Standard Dose:** Usually 25–30 mg/m² administered weekly.
*   **Brand Names (India):** VINOTEC, RELBOVIN, ONCOBINE (available as 10 mg and 50 mg vials).

#### Easy to Remember Mnemonic
**"VINO-LUNGS"**
*   **V** = Vinca alkaloid (semisynthetic)
*   **I** = Inhibits microtubule assembly
*   **N** = Neutropenia is the main dose-limiting toxicity
*   **O** = Ovarian carcinoma (used as second-line)
*   **LUNGS** = Non-small cell lung cancer (NSCLC) is the primary indication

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
