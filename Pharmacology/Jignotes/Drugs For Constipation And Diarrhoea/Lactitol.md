---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 854
---

# Lactitol

*Please note: Detailed pharmacological data for Lactitol relies on external medical knowledge for completeness and should be independently verified. The provided sources index Lactitol as a gastrointestinal drug, and its pharmacological profile is clinically identical to its direct analogue, [[Lactulose]], which is detailed in the sources.*

#### Overview and Classification
*   **Class:** Osmotic laxative.
*   **Chemical Nature:** Synthetic sugar alcohol (disaccharide derivative) that is functionally analogous to Lactulose.
*   **Primary Indications:** [[Constipation]] and Hepatic encephalopathy.

#### Mechanism of Action
Lactitol works via the same principles as other non-absorbable sugars:
*   **Lack of Absorption:** Upon oral administration, it resists digestion and is not absorbed through the gastrointestinal mucosa.
*   **Bacterial Degradation:** Once it reaches the colon, resident colonic bacteria metabolize the drug into short-chain organic acids (acidic products).
*   **Osmotic Shift:** These acidic products exert a strong osmotic effect, drawing water into the intestinal lumen. The increased fluid volume distends the bowel, stimulating [[peristalsis]] and producing soft to loose stools.
*   **Ammonia Trapping:** The acidic environment created in the colon by bacterial fermentation converts absorbable [[ammonia]] ($NH_3$) into non-absorbable ammonium ions ($NH_4^+$). This "ion trapping" prevents ammonia from entering the systemic circulation and reduces blood ammonia levels.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of osmotic laxatives in the colon, depicting bacterial degradation, osmotic fluid shift, and ammonia trapping

#### Therapeutic Uses
1.  **Constipation:**
    *   Particularly useful for atonic constipation (sluggish bowel), often utilized when conservative, non-drug measures (e.g., high-fiber diet, fluids, exercise) are insufficient.
    *   Considered safe for treating constipation in specific vulnerable groups, including children and pregnant women.
2.  **Hepatic Encephalopathy (Hepatic Coma):**
    *   Used aggressively to lower systemic blood ammonia levels and improve neurological symptoms in patients suffering from end-stage [[Chronic Liver Disease|liver disease]] or cirrhosis. By lowering the stool pH, it exerts a suppressant effect on $NH_3$ producing gut bacteria.

#### Adverse Effects
Because of its mechanism of action within the colon, the side effect profile is largely restricted to the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]:
*   **Abdominal discomfort** and cramping.
*   **Flatulence** (due to the gas produced during bacterial fermentation of the sugar).
*   **[[Diarrhoea]]** (which can occur at high doses and may lead to excessive loss of water and [[Normal maintenance fluid and electrolyte requirements|electrolytes]] if abused).

#### Pharmacological Comparison Table: Osmotic Laxatives

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Osmotic laxatives / Nondigestible sugars |
| **Site of Action** | Colon |
| **Key Mechanism** | Bacterial conversion to organic acids $\rightarrow$ Osmotic fluid retention |
| **Onset of Action** | Gradual (typically 1-3 days for constipation relief) |
| **Systemic Toxicity** | Rare (since the drug is not systemically absorbed) |

#### Mnemonic
To remember the core features of Lactitol, use the mnemonic **LACTITOL**:
*   **L** - **L**owers ammonia (treats hepatic encephalopathy)
*   **A** - **A**bsorption is zero (acts locally in the gut)
*   **C** - **C**olonic bacteria break it down
*   **T** - **T**reats atonic constipation
*   **I** - **I**ntestinal distension (via osmotic draw)
*   **T** - **T**hick stools become soft
*   **O** - **O**smotic mechanism
*   **L** - **L**ots of flatulence (common side effect)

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
