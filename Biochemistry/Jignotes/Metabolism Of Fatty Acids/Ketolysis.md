---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 377
---

# Ketolysis

### Ketolysis (Utilization of Ketone Bodies)

**Overview**
*   Ketolysis is the metabolic pathway by which [[ketone bodies]] (acetoacetate and Î²-hydroxybutyrate) are broken down into [[Acetyl-CoA carboxylase|acetyl-CoA]] to yield energy.
*   **Site of occurrence:** Occurs exclusively within the [[mitochondria]] of [[Ketolysis|extrahepatic tissues]] (such as skeletal muscle, [[cardiac muscle]], renal cortex, and the brain).
*   **Exceptions (Tissues that CANNOT utilize ketone bodies):**
    1.  **Liver:** Specifically lacks the activation enzyme thiophorase (also known as succinyl-CoA acetoacetate CoA transferase). As a result, the liver acts solely as the producer of ketone bodies but cannot consume them.
    2.  **[[Red Cells|Erythrocytes]] (RBCs):** Lack mitochondria, which are strictly required for all ketolytic enzymatic reactions.

**Steps of Ketolysis**
The utilization pathway effectively reverses parts of ketogenesis to convert circulating ketone bodies back into acetyl-CoA, which subsequently enters the [[citric acid cycle]] (TCA cycle) for ATP production.

1.  **Oxidation of Î²-hydroxybutyrate:**
    *   Î²-hydroxybutyrate is first oxidized to acetoacetate by the enzyme Î²-hydroxybutyrate dehydrogenase.
    *   This reaction generates one molecule of **NADH**, which later yields ATP via the [[electron transport chain]].
2.  **Activation of Acetoacetate:**
    *   Acetoacetate must be activated into acetoacetyl-CoA before it can be cleaved.
    *   **Enzyme:** Thiophorase (or succinyl-CoA acetoacetate CoA transferase).
    *   This step requires a [[Co-enzymes|coenzyme A]] donor. Succinyl-CoA (an intermediate from the TCA cycle) donates its CoA to acetoacetate, turning into succinate in the process.
3.  **Thiolytic Cleavage:**
    *   Acetoacetyl-CoA is cleaved into two molecules of acetyl-CoA.
    *   **Enzyme:** Thiolase.
    *   The resulting acetyl-CoA molecules enter the citric acid cycle for complete oxidation and energy generation.

> [!warning] Diagram Alert
> flowchart showing the enzymatic steps of ketolysis from beta-hydroxybutyrate to acetyl-CoA via thiophorase and thiolase

**Significance of Ketolysis**
*   **Alternative Fuel Source:** Serves as an indispensable energy source for peripheral tissues when [[glucose]] is in short supply, such as during fasting, starvation, or untreated [[diabetes mellitus]].
*   **Glucose Sparing Effect:** By utilizing ketone bodies in preference to glucose and free fatty acids, the body spares blood glucose for tissues that absolutely rely on it, like erythrocytes.
*   **Brain Adaptation:** Normally, the brain depends almost entirely on glucose. However, during prolonged starvation, the brain adapts to utilize ketone bodies for fuel. Ketone bodies can meet 20% of cerebral energy needs after an overnight fast, 60% after an eight-day fast, and up to 70-80% after a forty-day fast. This drastically reduces the need for [[gluconeogenesis]] from muscle proteins, thereby preventing massive muscle wasting.

**Clinical and Physiologic Correlates**
*   **Rate of Utilization:** Extrahepatic tissues utilize ketone bodies in direct proportion to their concentration in the blood.
*   **Ketosis and Ketoacidosis:** When the blood concentration of ketone bodies exceeds the oxidative machinery limits of extrahepatic tissues (usually ~70 mg/100 ml), unutilized ketone bodies accumulate. This causes ketonemia and ketonuria. Because acetoacetate and Î²-hydroxybutyrate are strong acids, this can severely lower blood pH, resulting in life-threatening [[Metabolic Acidosis|ketoacidosis]] (as seen in uncontrolled [[type 1 diabetes mellitus]]).
*   **Metabolic Dead End (Acetone):** The third ketone body, acetone, is formed by the spontaneous, non-enzymatic decarboxylation of acetoacetate. It cannot be utilized for energy (it is a metabolic dead-end) and is exhaled through the lungs, imparting a characteristic "fruity" odor to the breath in severe ketosis.

### Comparison Table: Ketogenesis vs. Ketolysis

| Feature | [[Ketogenesis]] | Ketolysis |
| :--- | :--- | :--- |
| **Primary Location** | Liver (Hepatic mitochondria) | Extrahepatic tissues (Cardiac/skeletal muscle, brain) |
| **Starting Material** | Acetyl-CoA | Î²-hydroxybutyrate, Acetoacetate |
| **End Product** | Ketone bodies | Acetyl-CoA |
| **Rate-Limiting Enzyme**| HMG-CoA synthase | Dependent on substrate availability and oxidative capacity |
| **Unique Enzyme** | HMG-CoA lyase | Thiophorase |
| **Metabolic Purpose** | Overflow pathway for excess acetyl-CoA | Energy generation during glucose scarcity |

**Mnemonic for Tissues that CANNOT use Ketone Bodies:**
Remember the "**L**ose**R**s" of the Ketone Game: **L**iver and **R**ed blood cells.
*   **L**iver = **L**acks thiophorase.
*   **R**ed blood cells = **R**uptured/missing mitochondria.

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
