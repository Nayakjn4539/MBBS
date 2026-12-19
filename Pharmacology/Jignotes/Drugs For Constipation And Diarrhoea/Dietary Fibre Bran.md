---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 827
---

# Dietary Fibre Bran

## Overview
*   [[Bulk Forming Agents|Dietary fibre]] consists of the unabsorbable cell walls and other constituents of vegetable food, including [[cellulose]], lignins, gums, pectins, [[glycoproteins]], and other polysaccharides.
*   Bran is the residual product of the flour industry and serves as a highly effective natural bulk laxative.
*   It contains approximately 40% dietary fibre. 
*   Wheat bran, due to its high lignin content, is particularly effective at increasing stool weight.

## Mechanism of Action
Bran and other bulk-forming agents relieve both [[constipation]] and [[diarrhoea]] (such as in IBS) through a combination of physical and microbial mechanisms:
1.  **Water Absorption:** The fibre absorbs water within the intestines, swells, and increases the water content of the faeces. This action softens the stool and facilitates smooth colonic transit.
2.  **Bulk Formation:** The indigestible vegetable fibre and hydrophilic colloids increase the overall volume and lower the viscosity of the intestinal contents, forming a large, soft, and solid stool.
3.  **Bacterial Fermentation:** Colonic bacteria degrade highly fermentable components like pectins and gums to form osmotically active products that further help to retain water.
4.  **Increase in Faecal Mass:** Dietary fibre supports extensive bacterial growth in the colon, and this increased bacterial mass significantly contributes to the overall faecal mass.
5.  **Intraluminal Pressure Reduction:** By adding bulk to the intestinal contents, fibre reduces pressure development within the intestines, which normalizes bowel function.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of dietary fibre and bran from ingestion to faecal excretion, highlighting water absorption, bacterial fermentation, and bulk formation

## Secondary Systemic Effects 
*   **Cholesterol Reduction:** Certain dietary fibres (specifically gums, lignins, and pectins) bind to [[bile acids]] in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   This binding promotes the excretion of bile acids in the faeces.
*   To compensate for the loss, the liver enhances the degradation of [[cholesterol]] to synthesize new bile acids, which ultimately leads to a moderate lowering of plasma LDL-cholesterol levels.

## Clinical Indications
*   **Constipation**: Safe and natural primary treatment approach, particularly in individuals consuming a low-fibre diet.
*   **[[Irritable Bowel Syndrome]] (IBS)**: Long-term administration of a high-fibre diet or bulk laxatives can overcome the prominent alternating symptoms of both constipation and diarrhoea by normalizing colonic pressure.

## Dosage and Administration
*   **Standard Dose:** 1 to 3 g up to three times a day (specifically for wheat bran).
*   **Crucial Precaution:** Adequate water intake must be strictly emphasized and maintained throughout therapy to ensure efficacy and prevent potential bowel obstruction.

## Adverse Effects and Limitations

| Adverse Effect / Disadvantage | Description |
| :--- | :--- |
| **Poor Palatability** | Bran is generally unpalatable, and patients are required to consume large quantities to achieve the desired therapeutic effect. |
| **Gastrointestinal Distress** | Flatulence and bloating are the most common side effects, primarily arising from colonic fermentation of the fibres. These symptoms usually decrease with continued use over time. |
| **Drug Interactions** | As bulk laxatives, these fibres may physically interfere with and reduce the absorption of other concurrently administered drugs. |

## Mnemonic for Bran/Dietary Fibre
**FIBRE**
*   **F** - Forms bulk (creates a soft, solid stool)
*   **I** - Intestinal transit is facilitated
*   **B** - Binds bile acids (helps lower LDL-cholesterol)
*   **R** - Retains water (via osmotically active products)
*   **E** - Excess gas (flatulence/bloating) is a major side effect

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
