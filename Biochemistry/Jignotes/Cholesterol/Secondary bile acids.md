---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 392
---

### Secondary Bile Acids

Secondary bile acids are derivatives of [[primary bile acids]] that are formed within the intestinal lumen through the enzymatic action of normal [[Intestinal Bacterial Flora|intestinal flora]] (bacteria). They play a crucial role in lipid digestion, cholesterol excretion, and the [[enterohepatic circulation]].

#### Formation of Secondary Bile Acids
The synthesis of secondary bile acids does not occur in the liver. Instead, it takes place in the lower part of the small intestine and the colon. The process involves two major chemical modifications carried out by bacterial enzymes:

1.  **Deconjugation:** Intestinal bacteria remove the conjugated [[glycine]] or taurine groups from the primary [[bile salts]] (e.g., glycocholic acid and taurocholic acid) that were originally added in the liver. 
2.  **7-$\alpha$-Dehydroxylation:** The unconjugated primary bile acids undergo the removal of an alpha-oriented hydroxyl (-OH) group at the carbon-7 position of the steroid nucleus.

> [!warning] Diagram Alert
> Flowchart showing Cholesterol converted in the liver to Primary Bile Acids (Cholic & Chenodeoxycholic acid), their conjugation, secretion into the intestine, and subsequent bacterial conversion into Secondary Bile Acids (Deoxycholic & Lithocholic acid)

#### Primary vs. Secondary Bile Acids Conversion

| Primary Bile Acid (Synthesized in Liver) | Secondary Bile Acid (Formed in Intestine) | Structural Change |
| :--- | :--- | :--- |
| **[[Cholic acid]]** | **Deoxycholic acid** | Loss of -OH at Carbon-7 |
| **[[Chenodeoxycholic acid]]** | **Lithocholic acid** | Loss of -OH at Carbon-7 |

**Mnemonic to remember the conversions:**
*   ***C***holic acid becomes ***D***eoxycholic acid (**C** $\rightarrow$ **D**)
*   ***C***henodeoxycholic acid becomes ***L***ithocholic acid (**C**he $\rightarrow$ **L**i)
*   *"**C**holic **D**rops, **C**heno **L**eaves!"*

#### Enterohepatic Circulation and Fate
Once formed in the intestinal lumen, secondary bile acids face one of two primary fates:

*   **Reabsorption (Enterohepatic Circulation):** The majority (95-98%) of bile acids, including deoxycholic acid, are actively reabsorbed in the terminal ileum via a sodium-bile salt cotransporter. They are returned to the liver via the portal circulation, where they are reconjugated and re-secreted into the bile.
*   **Fecal Excretion:** A small portion escapes reabsorption and is excreted in the feces (about 0.5 g/day). This is the *only* significant route for cholesterol elimination from the body. 
    *   *Note:* **Lithocholic acid** is highly insoluble and therefore undergoes the least amount of enterohepatic circulation; it is mostly excreted directly in the feces.

#### Clinical and Biochemical Significance

*   **Cholesterol Homeostasis:** Since the human body cannot degrade the cyclopentanoperhydrophenanthrene ring of cholesterol, the conversion of cholesterol into bile acids (and their subsequent fecal excretion as secondary bile acids) is the major excretory pathway for maintaining total body cholesterol balance.
*   **[[Cholelithiasis]] (Gallstone Disease):** Bile salts (both primary and secondary) are powerful [[Water#Amphipathic Molecules|amphipathic molecules]] (detergents) that keep cholesterol soluble in the gallbladder. A decrease in bile acids disrupts the cholesterol-to-bile salt ratio, leading to the precipitation of cholesterol crystals and the formation of cholesterol gallstones. 
*   **Lipid Digestion:** Secondary bile salts, when recycled back into bile, assist in the emulsification of dietary [[triacylglycerols]] and the formation of mixed micelles. This vastly increases the surface area for pancreatic lipase and facilitates the absorption of [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]] (A, D, E, and K).
*   **Intestinal Pathology:** Conditions like [[Crohn's disease]] or surgical resection of the terminal ileum prevent the reabsorption of bile acids. This leads to a loss of bile acids in the stool, decreasing the bile acid pool, which causes fat malabsorption, steatorrhea (fatty stools), and deficiencies in fat-soluble vitamins.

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
