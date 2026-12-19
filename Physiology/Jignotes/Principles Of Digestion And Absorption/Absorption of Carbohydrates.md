---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 696
---

# Absorption of Carbohydrates

The [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] is uniquely designed to assimilate nutrients, but it can *only* absorb carbohydrates in the form of [[monosaccharides]]. Dietary polymers like [[starch]] and disaccharides like [[sucrose]] and [[lactose]] must first undergo luminal digestion by [[pancreatic amylase]] and subsequent brush border digestion by brush border enzymes (such as sucrase, lactase, and isomaltase) before absorption can occur. 

The absorption of these resulting monosaccharides—primarily [[glucose]], [[galactose]], and [[fructose]]—takes place across the intestinal epithelium (specifically the [[Absorption of Carbohydrates|enterocytes]] of the small intestine).

> [!warning] Diagram Alert
> mechanism of monosaccharide absorption across the enterocyte showing apical SGLT1 and GLUT5 transporters, and the basolateral GLUT2 transporter

#### Mechanisms of Monosaccharide Uptake

The absorption process requires specific membrane transport proteins located on the apical (luminal) and basolateral (blood-facing) membranes of the enterocyte. 

| Monosaccharide | Apical Transporter (Into Enterocyte) | Transport Mechanism | Basolateral Transporter (Into Blood) |
| :--- | :--- | :--- | :--- |
| **Glucose** | SGLT1 | [[Secondary active transport]] (Na+-dependent) | [[Glucose Transporters\|GLUT2]] |
| **Galactose** | SGLT1 | Secondary active transport (Na+-dependent) | GLUT2 |
| **Fructose** | GLUT5 | [[Facilitated diffusion]] (Na+-independent) | GLUT2 |

> **Mnemonic for Carbohydrate Transporters:**
> * **F**ructose uses GLUT **F**ive (GLUT**5**).
> * **G**lucose & **G**alactose share **SGLT1** (They are **1** team requiring Sodium).
> * All of them go **TO** the blood via GLUT **TWO** (GLUT**2**).

#### Step-by-Step Absorption Process

**1. Absorption of Glucose and Galactose (Apical Membrane)**
*   **The Driving Force:** The absorption relies heavily on the Na+-K+ ATPase pump located on the basolateral membrane. This pump actively ejects 3 Na+ ions out of the cell and brings 2 K+ ions in, utilizing [[Adenosine Triphosphate|ATP]]. This establishes a steep sodium concentration gradient (low intracellular Na+).
*   **The Cotransporter:** The apical protein sodium-glucose co-transporter 1 (SGLT1) utilizes this gradient. It binds both Na+ and the monosaccharide (either glucose or galactose).
*   **The Mechanism:** As Na+ moves down its electrochemical gradient into the cell, it literally "drags" the glucose or galactose molecule along with it against its own concentration gradient. This is a classic example of secondary active transport.

**2. Absorption of Fructose (Apical Membrane)**
*   Unlike glucose and galactose, fructose transport is *not* coupled to sodium.
*   It enters the apical membrane via GLUT5 through facilitated diffusion.
*   Because it relies purely on a concentration gradient and is not actively pumped, fructose absorption is relatively inefficient compared to glucose and can be easily overwhelmed if large quantities are ingested.

**3. Basolateral Exit (Into the Bloodstream)**
*   Once inside the enterocyte, all three monosaccharides (glucose, galactose, and fructose) accumulate and establish a high intracellular concentration.
*   They exit the cell across the basolateral membrane into the paracellular space and subsequently the portal blood via facilitated diffusion.
*   This exit is mediated by the universal basolateral hexose transporter, GLUT2.

#### Clinical Applications and Pathophysiology

*   **[[Lactose Intolerance]]:** This common condition reflects a developmental decline in the expression of the brush border enzyme lactase. In the absence of lactase, lactose cannot be broken down into absorbable glucose and galactose. The unabsorbed lactose remains in the lumen, acting as an osmotic agent that retains water, leading to osmotic diarrhea, bloating, and gas (due to bacterial fermentation in the colon).
*   **Glucose-Galactose Malabsorption:** A rare genetic defect in the SGLT1 transporter. Infants with this mutation present with severe, life-threatening diarrhea when fed milk or formulas containing glucose or galactose. Symptoms rapidly resolve if these sugars are removed from the diet and replaced with fructose. 
*   **[[Oral Rehydration Therapy]] (ORT):** Formulated utilizing the physiological principle of secondary active transport. By providing a solution containing both sodium and glucose (e.g., Pedialyte), the SGLT1 transporter is fully activated. The rapid cotransport of Na+ and glucose creates an osmotic gradient that drives massive water reabsorption from the lumen, rapidly reversing life-threatening dehydration in enteric infections like cholera.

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
