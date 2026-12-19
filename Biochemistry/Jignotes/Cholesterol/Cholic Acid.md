---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 390
---

# Cholic Acid

Cholic acid is the most abundant primary bile acid found in mammals, primarily responsible for the emulsification and absorption of dietary lipids in the gastrointestinal tract. It is a 24-carbon (C24) steroid derivative synthesized directly from cholesterol.

#### **Biochemical Structure and Characteristics**
*   **Structure:** Cholic acid contains three hydroxyl groups (at positions 3, 7, and 12) and a C-5 side chain that terminates in a free carboxyl group.
*   **Amphipathic Nature:** It possesses both polar (hydrophilic) and non-polar (hydrophobic) surfaces. This dual nature allows it to act as a powerful biological detergent, binding to both [[lipids]] and the surrounding aqueous medium.

#### **Biosynthesis of Cholic Acid**
The synthesis of cholic acid occurs exclusively in the liver.
1.  **Hydroxylation:** The initial and *rate-limiting step* is the hydroxylation of cholesterol at the C7 position by the microsomal enzyme 7 alpha-hydroxylase (CYP7A1). 
2.  **Cofactor Requirements:** This classic monooxygenase reaction requires molecular oxygen, [[NADPH]], and [[vitamin C]] (ascorbate).
3.  **Side Chain Cleavage:** A 3-carbon unit is removed from the cholesterol side chain to yield the 24-carbon structure characteristic of [[bile acids]].

> [!warning] Diagram Alert
> flowchart showing the synthesis of cholic acid from cholesterol including the rate limiting step and subsequent conversion into secondary bile acids

#### **Conjugation and Formation of Bile Salts**
Before secretion, cholic acid must be conjugated in the hepatic peroxisomes to increase its solubility.
*   It is linked via an amide bond to either [[glycine]] or taurine.
*   **Conjugated Forms:** Conjugation yields glycocholic acid (the major bile salt) or taurocholic acid.
*   **Ionization:** In the alkaline environment of [[bile]] (pH 7.6 to 8.4), these conjugated acids ionize and exist as sodium or potassium salts, officially termed [[bile salts]].

> **Mnemonic for Primary Bile Acids & Conjugation:** 
> *“**P**rimary **L**iver **C**ooks **C**hicken with **G**reat **T**aste”*
> **P**rimary bile acids in the **L**iver are **C**holic acid & **C**henodeoxycholic acid. They are conjugated with **G**lycine & **T**aurine.

#### **Intestinal Modification (Secondary Bile Acids)**
Once secreted into the small intestine, cholic acid aids in digestion and then undergoes modification by normal [[Intestinal Bacterial Flora|intestinal flora]].
*   **Deconjugation:** Bacterial enzymes remove the glycine or taurine amino acids.
*   **Dehydroxylation:** The 7-alpha hydroxyl group is removed by bacterial action, converting the primary bile acid (cholic acid) into a secondary bile acid called deoxycholic acid.

#### **Enterohepatic Circulation**
*   **Recycling:** Approximately 98-99% of secreted bile salts, including cholic acid and its derivatives, are efficiently reabsorbed in the terminal ileum.
*   **Transport:** They are returned to the liver via the portal vein to be re-secreted—a continuous loop known as [[enterohepatic circulation]].

#### **Clinical and Physiological Significance**
*   **Digestion of Lipids:** By forming micelles, cholic acid and other bile salts drastically increase the surface area of fat droplets, allowing pancreatic lipase to efficiently degrade [[triacylglycerols]] into [[free fatty acids]] and monoglycerides.
*   **Absorption of Vitamins:** Essential for the absorption of [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]] (Vitamins A, D, E, and K).
*   **Cholesterol Excretion:** The conversion of cholesterol to cholic acid and its subsequent loss in feces (about 0.5 g/day) represents the primary physiological mechanism for the elimination of cholesterol from the human body.
*   **Gallstone Disease:** Cholic acid helps keep biliary cholesterol in a soluble state. A decrease in the concentration of bile salts allows cholesterol to precipitate, leading to the formation of [[cholelithiasis]] (cholesterol gallstones). Administration of supplemental bile acids can be used medically to gradually dissolve these stones.

### **Comparison of Bile Acids**

| Feature | Primary Bile Acids | Secondary Bile Acids |
| :--- | :--- | :--- |
| **Examples** | Cholic acid, [[Chenodeoxycholic acid]] | Deoxycholic acid, Lithocholic acid |
| **Site of Synthesis** | Synthesized in the liver | Synthesized in the intestinal lumen |
| **Precursor molecule** | Cholesterol | [[Primary bile acids]] |
| **Mechanism of formation** | Hepatic hydroxylation and side-chain cleavage | Bacterial dehydroxylation and deconjugation |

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
