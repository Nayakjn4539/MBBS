---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 735
---

# Ketogenesis

Ketogenesis is the metabolic pathway through which [[ketone bodies]] are produced from the breakdown of fatty acids and amino acids. This process predominantly occurs within the [[mitochondria]] of [[Bilirubin Metabolism|hepatocytes]] in the liver. 

#### Substrates and Products
*   **Primary Substrates:** The process is primarily driven by the availability of [[free fatty acids]] mobilized from fat stores, as well as ketogenic amino acids.
*   **End Products:** The primary ketone bodies synthesized are acetoacetate and beta-hydroxybutyrate. 

#### Steps of Ketogenesis
1. **Lipolysis and Mobilization:** During states of fasting or metabolic stress, [[glucagon]] and [[epinephrine]] activate [[hormone-sensitive lipase]] and adipose triglyceride lipase in adipose tissue. This enzymatic activation breaks down stored triglycerides, releasing a massive amount of free fatty acids into the bloodstream.
2. **Beta-Oxidation:** The free fatty acids travel to the liver and enter the mitochondria, where they undergo rapid $\beta$-oxidation to produce high quantities of [[Acetyl-CoA carboxylase|acetyl-CoA]].
3. **Ketone Body Formation:** When the accumulation of intramitochondrial acetyl-CoA exceeds the oxidative capacity of the tricarboxylic acid cycle, the excess acetyl-CoA molecules are diverted into the ketogenic pathway to form ketone bodies.

> [!warning] Diagram Alert
> flowchart showing the mobilization of free fatty acids from adipocytes to hepatocytes leading to the synthesis of beta-hydroxybutyrate and acetoacetate

#### Hormonal Regulation of Ketogenesis
The balance of ketone body production is tightly regulated by the ratio of opposing hormones:

| Hormone | Origin | Effect on Ketogenesis | Mechanism |
| :--- | :--- | :--- | :--- |
| **[[Insulin]]** | [[Beta cells]] of the pancreas | Antiketogenic | Directly inhibits hormone-sensitive lipase in adipose tissue, restricting the release of free fatty acids and preventing excess acetyl-CoA accumulation. |
| **Glucagon** | [[Alpha cells]] of the pancreas | Ketogenic | Stimulates lipolysis in adipocytes and promotes the hepatic conversion of excess free fatty acids into ketone bodies. |
| **Epinephrine** | [[Adrenal medulla]] | Ketogenic | Acts on adipose tissue to activate lipolytic enzymes, increasing substrate delivery to the liver. |

#### Physiological Utilization of Ketone Bodies
Ketone bodies serve as a crucial alternative energy source during prolonged fasting or nutrient deprivation:
*   **Central Nervous System (CNS):** The [[central nervous system]] normally relies strictly on [[glucose]]; however, after several days of fasting, it adapts to effectively utilize ketone bodies for energy. This adaptation is highly protective, as it spares circulating glucose exclusively for cells that strictly require it, such as [[Red Cells|erythrocytes]].
*   **Peripheral Tissues:** Many other cell types containing mitochondria, particularly skeletal muscle and cardiac tissues, readily use ketone bodies alongside free fatty acids to generate [[adenosine triphosphate]].

#### Clinical Application: Diabetic Ketoacidosis
In conditions such as severe [[diabetes mellitus]], an absolute or relative lack of insulin paired with a high concentration of glucagon results in uncontrolled lipolysis. The plasma levels of free fatty acids double or increase even further. The liver rapidly catabolizes these fatty acids, leading to an overproduction of acetyl-CoA that drastically exceeds tissue catabolic capacity. The unchecked conversion of this excess into ketone bodies leads to [[diabetic ketoacidosis]], a medical emergency characterized by profound acidosis, dehydration, and potentially coma.

> **Mnemonic for the primary Ketone Bodies:**
> **A**lways **B**e **K**etogenic 
> **A**cetoacetate and **B**eta-hydroxybutyrate are the main **K**etone bodies produced by the liver.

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
