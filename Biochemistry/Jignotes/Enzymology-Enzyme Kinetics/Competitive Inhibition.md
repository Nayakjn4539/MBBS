---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 119
---

# Competitive Inhibition

Competitive inhibition is a form of reversible enzyme regulation where an inhibitor molecule structurally resembles the normal substrate and competes with it for binding at the [[active site]] of the [[Enzyme|enzyme]]. 

#### Core Mechanism of Action
*   **Structural Analogue:** The competitive inhibitor acts as a structural and chemical analogue of the target substrate, allowing it to perfectly fit into the enzyme's active site.
*   **Binding Site:** It binds *only* to the free enzyme to form an Enzyme-Inhibitor (EI) complex ($E + I \rightleftharpoons EI$). It cannot bind to the enzyme-substrate complex (ES complex).
*   **Reversibility:** The binding is strictly non-covalent and fully reversible.
*   **Overcoming Inhibition:** Because the substrate and the competitive inhibitor compete for the exact same active site, the inhibition can be completely overcome by significantly increasing the concentration of the substrate. High substrate levels successfully outcompete the inhibitor for active site access.

#### Enzyme Kinetics
In the presence of a competitive inhibitor, the fundamental kinetic parameters of the enzyme change in specific ways:
*   **Vmax (Maximum Velocity):** Remains **unchanged**. If enough substrate is added, it will displace the inhibitor entirely, allowing the enzyme to reach its normal maximum catalytic rate. 
*   **[[Michaelis-Menten theory|Michaelis constant]] ($K_m$):** Appears **increased**. The apparent affinity of the enzyme for its substrate is decreased. A higher concentration of substrate is required to achieve half-maximal velocity ($V_{max}/2$).

#### Graphical Representation
When plotted on a double-reciprocal graph, competitive inhibition shows a very distinct pattern:

*   **Lineweaver-Burk plot:**
    *   **Y-intercept ($1/V_{max}$):** Remains unchanged. The lines for the uninhibited and inhibited enzyme will cross exactly at the Y-axis.
    *   **X-intercept ($-1/K_m$):** Moves closer to zero (shifts to the right), reflecting the increased $K_m$.
    *   **Slope ($K_m/V_{max}$):** Increases as the concentration of the inhibitor increases.

> [!warning] Diagram Alert
> Lineweaver-Burk plot showing competitive inhibition. Graph should display multiple lines intersecting exactly at the same point on the Y-axis, but with varying X-intercepts shifting closer to zero as inhibitor concentration increases.

#### Clinical and Pharmacological Examples
Many vital pharmacological drugs function as competitive inhibitors. By mimicking the natural substrate, these drugs block essential metabolic pathways in human diseases or microbial pathogens.

| Drug / Inhibitor | Target Enzyme | Competing Substrate | Clinical Application / Significance |
| :--- | :--- | :--- | :--- |
| **[[HMG-CoA Reductase Inhibitors\|Statins]] (e.g., Lovastatin)** | [[HMG-CoA reductase\|HMG CoA reductase]] | HMG-CoA | Antihyperlipidemic (lowers blood cholesterol levels) |
| **[[Methotrexate]]** | Dihydrofolate reductase | [[Folic Acid\|Folic acid]] / Dihydrofolate | Anticancer agent and immunosuppressant |
| **[[Sulfonamides]]** | Dihydropteroate synthase | Para-aminobenzoic acid (PABA) | Antibiotic (prevents bacterial folate synthesis) |
| **Dicoumarol / Warfarin** | Vitamin K epoxide reductase | [[Vitamin K]] | Anticoagulant |
| **Ethanol** | Alcohol dehydrogenase | Methanol / Ethylene glycol | Antidote for methanol or ethylene glycol poisoning |
| **Allopurinol** | Xanthine oxidase | Hypoxanthine | Treatment for [[Gout and Hyperuricemia\|Gout]] (decreases [[Uric Acid Synthesis Inhibitors\|uric acid]] production) |
| **Malonate** | Succinate dehydrogenase | Succinate | Experimental enzyme poison (halts the [[Citric Acid Cycle\|TCA cycle]]) |
| **Physostigmine / Neostigmine** | Acetylcholinesterase | [[Acetylcholine]] | Treatment for [[Myasthenia gravis]] |

#### Helpful Mnemonics
To easily remember the kinetic changes in competitive inhibition:
**"Competitive matches make you Climb, but the Victor stays the same."**
*   **C**limb = **$K_m$** increases (climbs).
*   **V**ictor stays the same = **$V_{max}$** is unchanged.

To remember the Lineweaver-Burk plot lines:
**"Competitive Crosses at the Y."**
*   The lines on the graph intersect exclusively on the **Y-axis**.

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
