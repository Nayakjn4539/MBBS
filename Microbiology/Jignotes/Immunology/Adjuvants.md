---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 337
---


# Adjuvants in Immunology

### Definition
Adjuvants are specialized substances that, when injected or administered together with an [[antigen]], function to enhance the overall immunogenicity of that specific antigen. 

### Key Functions and Clinical Relevance
*   **Immune Enhancement:** They boost the host's immune response to a vaccine, ensuring a more robust and effective defense mechanism.
*   **Vaccine Formulation:** Many vaccines, especially those utilizing extracted cellular fractions, non-infectious sterile filtrates, or toxoids, require adjuvants because the purified antigens alone may not elicit a sufficient and lasting immune response.

> [!warning] Diagram Alert
> flowchart showing how an adjuvant interacts with an antigen and immune cells to stimulate a stronger humoral and cell-mediated immune response compared to an antigen alone

### Types and Examples of Adjuvants

| Category of Adjuvant | Specific Example | Associated Vaccine / Application |
| :--- | :--- | :--- |
| **Mineral Salts** | Aluminum hydroxide | Used in the anthrax vaccine to adsorb the non-infectious sterile filtrate of an attenuated strain of *[[Bacillus anthracis]]*. |
| **Bacterial Components** | Pertussis component | Acts as an adjuvant in the [[DPT vaccine]]; it significantly increases the immunogenicity of both the co-administered diphtheria toxoid and tetanus toxoid. |
| **Emulsions** | Freund's adjuvant | Exists in two classical forms: Complete Freund's adjuvant and Incomplete Freund's adjuvant (frequently utilized in experimental and laboratory settings). |

### Mnemonic to Remember Key Adjuvants
**"A-B-F"** for Adjuvants:
*   **A** - **A**luminum hydroxide
*   **B** - **B**acterial components (e.g., the pertussis component)
*   **F** - **F**reund's adjuvant (Complete and Incomplete)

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
