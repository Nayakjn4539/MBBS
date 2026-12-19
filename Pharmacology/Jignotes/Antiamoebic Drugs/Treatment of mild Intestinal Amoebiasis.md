---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1205
---

### Treatment of Mild Intestinal Amoebiasis

Mild intestinal amoebiasis (often presenting as mild dysentery or [[diarrhoea]]) is caused by the protozoan [[Entamoeba histolytica]]. The therapeutic objective is to eliminate the invading trophozoites from the intestinal wall and eradicate the cyst-forming trophozoites from the gut lumen to prevent transmission, carrier states, and relapses. 

#### Core Treatment Strategy
The standard of care mandates a two-step pharmacological approach:
1.  **Step 1:** Administration of a mixed amebicide (or tissue amebicide) to eradicate the invasive trophozoites in the [[intestinal mucosa]].
2.  **Step 2:** Follow-up with a luminal amebicide to eradicate surviving organisms and cysts within the colon.

> [!warning] Diagram Alert
> Flowchart depicting the life cycle of Entamoeba histolytica in the gastrointestinal tract and the specific anatomical sites of action for luminal amebicides versus mixed/systemic amebicides

#### 1. Mixed Amebicides (Tissue Amebicides)
These agents distribute well into body tissues and fluids, targeting the invasive forms of the parasite. Because their absorption in the gut is highly efficient, luminal concentrations may drop too low to eradicate cysts, necessitating combination therapy.

*   **[[Metronidazole]]**: The [[Drugs for Threadworm#Drug of Choice|drug of choice]] for symptomatic [[intestinal amoebiasis]]. 
    *   *Dose:* 400 mg taken orally three times a day (TDS) for 7 to 10 days.
    *   *Mechanism:* It is a nitroimidazole prodrug. Its nitro group is reduced by anaerobic organisms, forming reactive cytotoxic intermediates that damage parasitic DNA.
    *   *Adverse Effects:* Nausea, anorexia, metallic taste, and [[Chronic abdominal pain|abdominal pain]]. It can cause a disulfiram-like reaction if consumed with alcohol.
*   **[[Tinidazole]]**: An analogue of metronidazole with a similar mechanism of action but a longer half-life, allowing for shorter treatment courses and generally better tolerability. 

#### 2. Luminal Amebicides
These drugs act directly in the bowel lumen to eliminate cyst passers and asymptomatic colonization. They are administered after or concurrently with tissue amebicides. 

*   **Antiamoebic Drugs**: A highly effective luminal agent for mild intestinal amoebiasis and asymptomatic carriers. 
    *   *Dose:* 500 mg orally TDS for 5 to 10 days.
    *   *Tolerability:* Extremely well tolerated; the most common side effect is flatulence.
*   **[[Paromomycin]]**: A nonabsorbed aminoglycoside antibiotic that is highly concentrated in the intestinal lumen. It is often preferred due to the potential toxicities associated with other luminal agents.
*   **Iodoquinol (Diiodohydroxyquin)**: An 8-hydroxyquinoline derivative active against both trophozoite and cyst forms in the lumen. Prolonged use is avoided due to the risk of iodism and [[optic neuritis]].

#### 3. Alternative/Adjunct Agents
*   **[[Nitazoxanide]]**: A broad-spectrum antiparasitic agent approved for treating [[giardiasis]] and cryptosporidiosis, but which also exhibits significant activity against *Entamoeba histolytica*. It interferes with the PFOR enzyme-dependent electron transfer reaction.

### Drug Class Summary for Mild Intestinal Amoebiasis

| Drug Class | Examples | Site of Action | Clinical Utility in Mild Disease |
| :--- | :--- | :--- | :--- |
| **Mixed Amebicides** | Metronidazole, Tinidazole, [[Ornidazole]] | Intestinal wall and systemic tissues | Primary treatment to eliminate mucosal invasion and relieve symptoms. |
| **Luminal Amebicides** | Diloxanide furoate, Paromomycin, Iodoquinol | Bowel lumen | Eradication of cysts; prevention of asymptomatic carrier state; given post-metronidazole. |

***

**Mnemonic to remember Luminal Amebicides:**
Just remember you need to **DIP** into the lumen to clear the cysts!
*   **D** = **Diloxanide furoate**
*   **I** = **Iodoquinol**
*   **P** = **Paromomycin**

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
