---
status: pending
tags: []
subject: Microbiology
topic: General Bacteriology
up: 105
---

# Infective Dose for Bacterial Infections

**Definition and Core Concepts**
An **infecting dose** is the adequate number of bacteria required to successfully establish an infection within a susceptible host. The probability that an **infectious disease** will occur is heavily influenced by the interplay between the size of the bacterial inoculum, the inherent **virulence** of the organism, and the strength of the **[[Listeriosis#Host Immune Response|host immune response]]**. 

To quantify and standardize the disease-causing potential of different pathogens, specific pharmacological and microbiological metrics are utilized:

*   **Minimum infective dose (MID):** The absolute minimum number of bacteria required to produce clinical evidence of infection in a susceptible animal under standard conditions.
*   **Minimum lethal dose (MLD):** The minimum number of bacteria required to produce death in a test animal under standard conditions.
*   **ID50 (Median Infectious Dose):** The number of organisms required to cause disease in 50 percent of the hosts exposed to the pathogen. This is the most accurate and commonly used metric to quantify **virulence**.
*   **LD50 (Median Lethal Dose):** The number of organisms required to kill 50 percent of the test animals under standard conditions.

> [!warning] Diagram Alert
> Flowchart illustrating the relationship between bacterial inoculum size, host immune defenses, and the resulting ID50 required to establish an infectious disease

### Factors Influencing the Infective Dose

1.  **Bacterial Virulence**: Highly virulent organisms have advanced **[[Bacillus Anthracis#Virulence Factors|virulence factors]]** (e.g., capsules, toxins, adhesins) that allow them to evade host defenses easily. Thus, they require a significantly lower **infective dose** to cause disease. 
2.  **Host Immunity**: The current state of the **host immune system** plays a crucial role. A patient with a weakened immune system may become infected by an inoculum size far below the standard **ID50**.
3.  **Route of Infection**: The portal of entry dictates whether the inoculum will survive. Certain bacteria are highly infective only when introduced through their optimal route. For example, **[[Vibrio cholerae]]** must be administered via the **oral route** to establish infection, whereas it fails to cause typical lesions if inoculated subcutaneously. Conversely, **[[Staphylococcus aureus]]** can establish lesions regardless of the portal of entry.

### Comparison of Infective Doses Among Pathogens

The required number of organisms to cause disease varies drastically among different **pathogenic bacteria**. 

| **Bacterial Pathogen** | **Estimated Infective Dose** | **Clinical Significance & Pathogenesis** |
| :--- | :--- | :--- |
| ***[[Shigella]]*** | Less than 100 organisms | Highly virulent organism. Easily survives gastric acidity to reach the **[[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]** and cause **[[Epidemiology & control of acute diarrheal disease\|diarrhea]]** and **dysentery**. |
| ***[[Typhoid\|Salmonella]]*** | Approximately 100,000 organisms | Requires a massively larger inoculum compared to *Shigella* to successfully establish an infection in the **gastrointestinal tract**. |

*(Note: If any other specific bacterial infective doses are required for your clinical practice outside of the provided reference materials, it is highly recommended to independently verify them, as exact ID50 values vary strictly by bacterial strain and host susceptibility).*

### Mnemonics for Exam Preparation

To remember the difference in the infectious dose between the major enteric pathogens:
*   **"S-S-S"**: **S**higella is **S**hort on numbers (low dose), **S**almonella needs a **S**warm (high dose).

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
