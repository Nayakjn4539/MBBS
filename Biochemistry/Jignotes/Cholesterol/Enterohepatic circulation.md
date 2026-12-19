---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 393
---

# Enterohepatic circulation

### Enterohepatic Circulation of Bile Salts

The enterohepatic circulation is the continuous, highly efficient recycling loop of [[bile salts]] and [[bile acids]] between the liver and the small intestine. It plays a critical physiological role in lipid digestion, absorption, and overall cholesterol homeostasis. 

#### Pathway and Physiological Steps

1. **Hepatic Synthesis:** The liver synthesizes **primary bile acids** ([[cholic acid]] and [[chenodeoxycholic acid]]) from cholesterol. The rate-limiting enzyme for this conversion is cholesterol 7-alpha-hydroxylase.
2. **Conjugation:** Before leaving the [[Bilirubin Metabolism|hepatocytes]], primary bile acids are conjugated with [[amino acids]] (either [[glycine]] or taurine) to form **conjugated bile salts** (e.g., glycocholic acid, taurochenodeoxycholic acid). This makes them more amphipathic and lowers their pKa, enhancing their action as biological detergents.
3. **Storage and Secretion:** The conjugated bile salts are secreted into the bile and stored in the gallbladder. Following a lipid-rich meal, [[cholecystokinin]] (CCK) stimulates the gallbladder to contract, releasing bile into the [[Parts of GI System|duodenum]].
4. **Intestinal Action:** In the small intestine, bile salts act as emulsifiers, forming micelles that facilitate the digestion and absorption of dietary lipids, [[triacylglycerols]], and [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]].
5. **Bacterial Modification:** Upon reaching the distal intestine, the normal [[Intestinal Bacterial Flora|intestinal flora]] (bacteria) remove the glycine and taurine groups (deconjugation) and remove a hydroxyl group (dehydroxylation) to produce **secondary bile acids** (deoxycholic acid and lithocholic acid).
6. **Active Reabsorption:** Greater than 95% of the bile salts are actively reabsorbed in the terminal ileum via the apical sodium-dependent bile acid transporter (ASBT). *Note: Lithocholic acid is poorly absorbed and is mostly excreted.*
7. **Return via Portal Circulation:** The reabsorbed bile salts enter the portal vein bound to [[albumin]] and are carried directly back to the liver.
8. **Hepatic Uptake:** Hepatocytes efficiently extract the returning bile salts from the portal blood via the Na+ taurocholate co-transporting polypeptide (NTCP) and re-secrete them into the biliary system, completing the cycle.

> [!warning] Diagram Alert
> flowchart showing the synthesis of bile acids from cholesterol in the liver their secretion into the duodenum their role in micelle formation their active reabsorption in the terminal ileum and their return to the liver via the portal vein

#### Quantitative Aspects & Kinetics

| Parameter | Approximate Value | Physiological Significance |
| :--- | :--- | :--- |
| **Total Bile Acid Pool** | 3 – 5 grams | Recirculates 4 to 10 times daily to meet digestive demands. |
| **Intestinal Secretion** | 15 – 30 grams/day | Demonstrates the massive workload handled by a relatively small pool of bile salts. |
| **Reabsorption Rate** | > 95% (up to 98-99%) | Highlights the extreme efficiency of the terminal ileum salvage mechanism. |
| **Fecal Excretion** | ~ 0.5 grams/day (< 3%) | Represents the **major excretory route** for cholesterol clearance from the body. |
| **Hepatic Synthesis** | ~ 0.5 grams/day | The liver synthesizes just enough new bile salts from cholesterol to replace fecal loss, keeping the pool constant. |

#### Clinical and Biochemical Significance

* **Cholesterol Elimination:** Humans lack the enzymes to degrade the steroid nucleus of cholesterol into CO2 and water. Therefore, the conversion of cholesterol into bile acids and their subsequent loss in feces is the *only* significant mechanism for cholesterol excretion.
* **Pharmacological Intervention (Dyslipidemia):** Drugs known as [[bile acid sequestrants]] or resins (e.g., [[cholestyramine]], [[colestipol]]) bind to bile salts in the gut, forming an insoluble complex that cannot be reabsorbed. This intentionally interrupts the enterohepatic circulation, increasing fecal excretion. To replenish the bile acid pool, the liver upregulates LDL receptors to pull more [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] out of the blood, effectively lowering serum cholesterol levels. 
* **Ileal Disease or Resection:** Conditions that damage the terminal ileum (e.g., [[Crohn's disease]], surgical resections) prevent bile salt reabsorption. The loss of bile salts exceeds the liver's synthetic capacity, leading to a depleted bile acid pool, fat malabsorption, and steatorrhea (fatty stools).
* **Gallstone Formation:** A decrease in the circulating bile acid pool can lead to the formation of bile that is supersaturated with cholesterol. This promotes the precipitation of cholesterol crystals, leading to [[cholelithiasis]] (cholesterol gallstones).

#### Mnemonics

To remember the anatomical sequence of the Enterohepatic Circulation:
**"Liver Gives Digestion Its Power!"**
* **L**iver (Synthesis & conjugation)
* **G**allbladder (Storage)
* **D**uodenum (Action/Emulsification)
* **I**leum (Active Reabsorption)
* **P**ortal Vein (Return to Liver)

To remember Primary vs. Secondary Bile Acids:
**"Cholesterol Creates Primary; Digestion Leaves Secondary"**
* **P**rimary = **C**holic acid & **C**henodeoxycholic acid
* **S**econdary = **D**eoxycholic acid & **L**ithocholic acid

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
