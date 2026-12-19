---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1080
---

# Tolnaftate

Tolnaftate is a synthetic topical antifungal agent that is primarily utilized in the clinical management of superficial fungal infections. 

#### Clinical Indications
It is a highly effective drug specifically indicated for the treatment of **dermatophytosis** (fungal infections of the skin caused by dermatophytes). Key therapeutic applications include:
*   **[[Tinea cruris]]** (commonly known as jock itch).
*   **[[Tinea corporis]]** (commonly known as ringworm of the body).

#### Therapeutic Response and Limitations
*   **Onset of Action:** Patients undergoing therapy with topical Tolnaftate typically see a clinical response and resolution of symptoms within **1 to 3 weeks** of consistent application.
*   **Pharmacokinetic Limitation:** A major clinical drawback of Tolnaftate is its **poor penetrability**. Because it does not penetrate deeply into the skin or highly keratinized tissues (such as the nail bed), it is strictly limited to superficial surface infections and lacks efficacy for deeper cutaneous fungal disease.

#### Summary Table: Clinical Profile of Tolnaftate

| Pharmacological Feature | Description |
| :--- | :--- |
| **Drug Class** | Topical Antifungal |
| **Target Pathogens** | Dermatophytes |
| **Major Indications** | Tinea cruris, Tinea corporis |
| **Time to Clinical Response** | 1 to 3 weeks |
| **Primary Pharmacokinetic Limitation** | Poor tissue penetrability |

> [!warning] Diagram Alert
> Cross-section of the epidermis showing topical application of tolnaftate effectively targeting superficial dermatophytes in the stratum corneum but failing to reach deeper dermal layers due to poor penetrability

#### Mnemonic for Tolnaftate
To remember the key exam points regarding this drug, use the mnemonic **TOLNA**:
*   **T**opical use only
*   **O**nly for dermatophytes (Tinea)
*   **L**imited penetrability into tissues
*   **N**ot for deep cutaneous or systemic infections
*   **A**ction/response seen in 1–3 weeks

*(Note: The provided sources contain very brief information regarding this specific agent, abruptly cutting off at its pharmacokinetic limitations. The above notes synthesize the entirety of the available source text on this drug).*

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
