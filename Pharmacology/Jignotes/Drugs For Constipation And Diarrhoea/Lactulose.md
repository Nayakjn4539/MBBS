---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 853
---

# Lactulose

#### Overview and Chemistry
*   **Classification:** Lactulose is classified as an osmotic laxative belonging to the group of nondigestible sugars and alcohols.
*   **Chemical Structure:** It is a synthetic disaccharide composed of [[fructose]] and [[galactose]].
*   **Availability:** Formulated as a liquid syrup or dry powder for oral administration.

#### Mechanism of Action
Lactulose has two primary mechanisms depending on its therapeutic target:

**1. Laxative Action (For [[Constipation]]):**
*   Because humans lack the enzymes to digest it, lactulose is not absorbed through the gastrointestinal mucosa of the small intestine.
*   Upon reaching the large intestine, colonic bacteria ferment it into acidic products (such as lactic, formic, and acetic acids).
*   These localized acids exert a strong osmotic effect, drawing water into the intestinal lumen.
*   The resulting fluid accumulation distends the bowel, softens the stool, and stimulates [[peristalsis]], leading to soft or loose stools.

**2. Anti-ammonemic Action (For Hepatic Encephalopathy):**
*   The acidic breakdown products of lactulose significantly lower the pH of the colon.
*   This acidic environment converts diffusible, toxic [[ammonia]] (NH3) produced by bacteria into ionized ammonium salts (NH4+). 
*   Ionized ammonium ions cannot cross the colonic mucosa to be absorbed into the blood and are instead excreted in the faeces.
*   Additionally, the lowered pH creates an unfavourable environment for NH3-producing gut bacteria, further suppressing ammonia generation.
*   This dual mechanism reduces blood ammonia concentrations by 25–50%.

> [!warning] Diagram Alert
> Flowchart illustrating the fermentation of lactulose by colonic bacteria leading to decreased colonic pH and the subsequent conversion and trapping of NH3 as NH4+ for excretion

#### Clinical Indications
| Indication | Details and Guidelines |
| :--- | :--- |
| **Constipation** | Used for idiopathic chronic constipation, atonic constipation (sluggish bowel), and opioid-induced constipation. Also widely used to prevent constipation in bedridden patients (e.g., post-myocardial infarction or stroke). |
| **Special Populations** | It is highly safe and often the preferred laxative for treating constipation in children and pregnant women. |
| **Hepatic Encephalopathy (Hepatic Coma)** | High doses (e.g., 20 g TDS or more) are administered to lower blood ammonia levels and improve mental status. Doses are titrated until the patient produces soft/loose motions. |

#### Adverse Effects
Because of its local osmotic and fermentative effects, systemic toxicity is rare, but gastrointestinal side effects are common:
*   **Flatulence** and excessive gas.
*   **Abdominal discomfort** and cramps.
*   **[[Diarrhoea]]** (loose motions are an expected consequence, especially at the high doses required for hepatic encephalopathy).

#### Mnemonic for Lactulose
To easily remember the key pharmacological profiles of Lactulose, use the mnemonic **LACTULOSE**:
*   **L** - Laxative (Osmotic)
*   **A** - Ammonia reduction (traps NH3 as NH4+)
*   **C** - Colonic bacteria ferment it
*   **T** - Tolerated well in pregnant women and children
*   **U** - Unabsorbed in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]
*   **L** - Lowers pH of the colon
*   **O** - Opioid-induced constipation treatment
*   **S** - Side effects include flatulence and cramps
*   **E** - Encephalopathy (Hepatic) management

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
