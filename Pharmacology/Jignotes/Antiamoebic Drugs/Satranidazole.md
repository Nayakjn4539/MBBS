---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1193
---

# Satranidazole

### Classification and Overview
**Satranidazole** belongs to the nitroimidazole class of antiprotozoal agents. In the treatment of [[amebiasis]], it is functionally classified as a mixed amebicide, meaning it is effective against both systemic forms (e.g., in the intestinal wall and liver) and luminal forms of *[[Entamoeba histolytica]]*. It shares its primary pharmacological class with other well-known agents such as [[metronidazole]], [[tinidazole]], [[ornidazole]], and [[secnidazole]].

### Mechanism of Action
The mechanism of action of **satranidazole** is identical to that of other [[nitroimidazoles]]. 
*   It acts as a prodrug that enters the microorganism via diffusion.
*   Within susceptible protozoa and anaerobic bacteria, the nitro group of the drug accepts electrons from electron-transport proteins like ferredoxins.
*   This electron transfer leads to the generation of highly reactive nitro radicals.
*   These radicals bind to and induce strand breaks in microbial DNA, resulting in the death of the organism (a cidal effect).
*   Because oxygen strongly competes for these electrons, the highly reactive radicals cannot be generated in the presence of oxygen, rendering the drug ineffective against aerobic organisms.

> [!warning] Diagram Alert
> Flowchart demonstrating the reductive activation of nitroimidazoles by ferredoxin and subsequent microbial DNA damage within the protozoal cell

### Therapeutic Indications
Based on its classification, **satranidazole** is utilized in the chemotherapy of:
*   **Amebiasis**: Treatment of both acute amebic dysentery and amebic liver abscess.
*   *Note: The following indications and specific clinical advantages of satranidazole are derived from outside medical knowledge and are not explicitly detailed in the provided sources. Please verify independently.*
    *   **[[Giardiasis]]** and **[[Trichomoniasis]]** (similar to other broad-spectrum nitroimidazoles).
    *   Infections caused by susceptible anaerobic bacteria.

### Pharmacokinetics and Adverse Effects
While standard nitroimidazoles like metronidazole distribute well into body tissues and fluids (including [[cerebrospinal fluid]], saliva, and bile) and undergo hepatic metabolism, they are historically associated with significant side effects such as nausea, a distinct metallic taste, neurological disturbances, and a severe disulfiram-like reaction when taken with alcohol. 

*The following specific profile of satranidazole is outside the provided sources and should be independently verified:*
**Satranidazole** was structurally modified to overcome several drawbacks of older agents. Its key pharmacokinetic and safety advantages include:
1.  **Longer Half-Life**: Allows for convenient twice-daily dosing compared to the thrice-daily dosing often required for metronidazole.
2.  **No Disulfiram-like Reaction**: Unlike metronidazole, it does not typically inhibit aldehyde dehydrogenase, meaning patients do not experience severe adverse reactions if alcohol is consumed.
3.  **Better Tolerability**: Exhibits a significantly lower incidence of gastrointestinal side effects (such as the bothersome metallic taste) and neurotoxicity.

### Comparative Table: Satranidazole vs. Metronidazole
| Feature | Metronidazole | Satranidazole *(Outside Knowledge)* |
| :--- | :--- | :--- |
| **Class** | Nitroimidazole | Nitroimidazole |
| **Mechanism** | DNA damage via nitro radicals | DNA damage via nitro radicals |
| **Disulfiram-like reaction** | Present | Absent |
| **Metallic taste** | Very common | Rare |
| **Dosing Frequency** | Typically TDS (Three times a day) | Typically BD (Twice a day) |

### Mnemonic
To easily recall the unique high-yield points of **SATRA**nidazole:
*   **S**uperior tolerability (less nausea and metallic taste)
*   **A**mebiasis (primary indication)
*   **T**argets DNA (via reactive nitro radicals)
*   **R**educed neurological side effects
*   **A**lcohol allowed (no disulfiram-like reaction)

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
