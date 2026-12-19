---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 864
Date: 2026-09-18
Time: 19:13
video link:
---

# Absorbants as Antidiarrhoeal Drugs

### Mechanism of Action

Absorbants (frequently referred to as adsorbents) are a pharmacological class of antidiarrhoeal agents that exert their effects locally within the lumen of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

*   **Toxin Sequestration:** They primarily act by binding to or adsorbing bacterial toxins present in the gut, thereby preventing them from interacting with the intestinal lining and promoting their physical evacuation in the feces.
*   **Mucosal Protection:** These agents physically coat and protect the inflamed [[intestinal mucosa]].
*   **Fluid Recovery:** By effectively sequestering and removing these toxins, absorbants halt toxin-induced fluid secretion and facilitate the physiological reabsorption of salt and water by the [[Absorption of Carbohydrates|enterocytes]], ultimately reducing stool liquidity and volume.

> [!warning] Diagram Alert
> Flowchart showing the sequence of: Ingestion of Absorbant -> Coating of intestinal mucosa -> Adsorption of bacterial toxins -> Elimination of toxins in feces -> Restoration of salt and water reabsorption

### Commonly Used Agents

| Agent | Pharmacological Description |
|---|---|
| **Kaolin** | A naturally occurring hydrated aluminum silicate historically utilized for its highly adsorbent physical properties. |
| **Pectin** | A complex [[Carbohydrates\|carbohydrate]] extracted from citrus fruits or apples; it was frequently formulated in combination with Kaolin. |
| **Attapulgite** | A magnesium aluminum phyllosilicate clay traditionally used to bind toxins and reduce stool frequency. |
| **[[Bismuth subsalicylate]]** | An agent containing clay in some generic formulations. Beyond acting as an adsorbent, it possesses intrinsic antisecretory effects, anti-inflammatory effects, and antimicrobial effects. |

**Mnemonic to remember classic simple adsorbents:**
**PAK** your bags to stop the runs!
*   **P** - Pectin
*   **A** - Attapulgite
*   **K** - Kaolin

### Clinical Status & Efficacy

*   **Historical Popularity:** These agents were once extremely popular and common ingredients in over-the-counter diarrhoea remedies worldwide.
*   **Lack of Evidence:** Despite their long history of widespread use, there is currently no objective proof of their clinical efficacy in effectively altering the course of [[diarrhoea]].
*   **Regulatory Actions:** Due to the notable lack of proven clinical benefit, simple absorbants such as kaolin, pectin, and attapulgite are now explicitly banned in certain jurisdictions, including India.

### Special Focus: Bismuth Subsalicylate

While the simple clay-based adsorbents have fallen out of favor due to lack of efficacy, **Bismuth subsalicylate** remains a highly useful and clinically validated agent.

*   **Indications:** It is highly effective for the prevention and treatment of traveler's diarrhea, acute gastroenteritis, and episodic diarrhoea. It also provides relief from nausea and abdominal cramps.
*   **Unique Adverse Effects:** It frequently causes harmless dark or black-stained stools (which can be mistakenly identified as melena) and black staining of the [[tongue]]. This occurs due to the formation of bismuth sulfide when the drug reacts with bacterial sulfides in the gastrointestinal tract.
*   **Toxicity Warnings:** Approximately 99% of the bismuth remains unabsorbed in the feces, but the salicylate component is absorbed systemically in the stomach and small intestine. 
    *   This carries a critical risk of triggering Reye's syndrome in children recovering from viral infections. 
    *   High doses can lead to salicylate intoxication, presenting with central nervous system side effects, [[hearing loss]], and [[tinnitus]].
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
