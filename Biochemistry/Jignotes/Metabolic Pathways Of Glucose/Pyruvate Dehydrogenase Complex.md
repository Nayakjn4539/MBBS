---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 305
---

# Pyruvate Dehydrogenase Complex

### Pyruvate Dehydrogenase Complex (PDH Complex)

The Pyruvate Dehydrogenase Complex is a highly organized multienzyme cluster that catalyzes the oxidative decarboxylation of [[pyruvate]] into [[Acetyl-CoA carboxylase|acetyl CoA]]. This process serves as the crucial biochemical bridge connecting [[glycolysis]] (which occurs in the cytosol) to the [[citric acid cycle]] (which occurs in the mitochondria). 

*   **Site of Reaction:** The reaction takes place strictly within the mitochondrial matrix of eukaryotes and the cytosol of prokaryotes.
*   **Nature of Reaction:** It is a strictly irreversible process. Because this step cannot be reversed, there is no net synthesis of [[glucose]] from [[fatty acids]] in humans.

> [!warning] Diagram Alert
> flowchart showing the conversion of pyruvate to acetyl CoA by the pyruvate dehydrogenase complex with the involvement of its five coenzymes

#### Structural Components
The PDH complex is composed of three core enzymes and requires five specific coenzymes (derived from vitamins) to function effectively.

**The Three Core Enzymes:**
1.  **E1:** Pyruvate decarboxylase (or pyruvate dehydrogenase).
2.  **E2:** Dihydrolipoyl transacetylase.
3.  **E3:** Dihydrolipoyl dehydrogenase.

**The Five Coenzymes:**
| Coenzyme | Vitamin Precursor | Associated Enzyme |
| :--- | :--- | :--- |
| Thiamine pyrophosphate (TPP) | Vitamin B1 (Thiamine) | E1 (Pyruvate decarboxylase) |
| Lipoic acid (Lipoamide) | Synthesized endogenously | E2 (Dihydrolipoyl transacetylase) |
| Coenzyme A (CoA) | Vitamin B5 (Pantothenic acid) | E2 (Dihydrolipoyl transacetylase) |
| FAD | Vitamin B2 (Riboflavin) | E3 (Dihydrolipoyl dehydrogenase) |
| NAD+ | Vitamin B3 (Niacin) | E3 (Dihydrolipoyl dehydrogenase) |

> **Mnemonic:** To remember the 5 coenzymes, use the phrase **"Tender Loving Care For Nancy"**
> *   **T** = **T**PP
> *   **L** = **L**ipoic acid
> *   **C** = **C**oenzyme A
> *   **F** = **F**AD
> *   **N** = **N**AD+

#### The Reaction and Energetics
The overall reaction catalyzed by the PDH complex is:
**Pyruvate + NAD+ + CoA â†’ Acetyl CoA + NADH + H+ + CO2**

*   **Energy Yield:** The oxidation of one molecule of pyruvate yields one molecule of [[NADH]].
*   When this NADH enters the [[electron transport chain]], it generates **2.5 ATP**. 
*   Since one molecule of glucose yields two molecules of pyruvate during glycolysis, the PDH step generates a total of **2 NADH (5 ATP)** per glucose molecule oxidized.

#### Regulation of the PDH Complex
The PDH complex is tightly regulated by both **allosteric effectors** and **covalent modifications** to meet the energy demands of the cell.

**1. Covalent Modification (Phosphorylation/Dephosphorylation)**
The complex is regulated by two regulatory enzymes: PDH kinase and PDH phosphatase.
*   **Active State:** The enzyme is *active* in its **dephosphorylated state**.
*   **Inactive State:** The enzyme is *inactive* in its **phosphorylated state**.
*   **PDH kinase:** Phosphorylates and inactivates the complex. It is activated by high-energy signals ([[Adenosine Triphosphate|ATP]], NADH, acetyl CoA) and inhibited by low-energy signals (pyruvate, NAD+, [[Adenosine Diphosphate\|ADP]], coenzyme A).
*   **PDH phosphatase:** Dephosphorylates and activates the complex. It is activated by calcium ions (especially in exercising skeletal muscle) and [[insulin]] (in adipose tissue and liver, promoting lipid synthesis).

**2. Allosteric Regulation**
| Modulator Type | Regulators |
| :--- | :--- |
| **Inhibitors (Feedback)** | Acetyl CoA, NADH, ATP |
| **Activators** | Pyruvate, NAD+, Coenzyme A, [[Adenosine monophosphate\|AMP]] |

#### Clinical and Applied Biochemistry

**1. Pyruvate Dehydrogenase Deficiency**
*   **Pathogenesis:** A congenital defect in the PDH complex (most commonly the E1 alpha subunit). Because pyruvate cannot be converted to acetyl CoA, it is alternatively shunted to lactate via [[lactate dehydrogenase]].
*   **Clinical Features:** Severe [[Metabolic Acidosis|lactic acidosis]], severe neurological disturbances, hypotonia, and developmental delay.
*   **Treatment:** Intake of a [[ketogenic diet]] (high fat, low carbohydrate) and supplementing ketogenic amino acids (like [[leucine]] and [[lysine]]). This provides an alternative source of acetyl CoA that bypasses the PDH step.

**2. [[Vitamin B1|Thiamine Deficiency]]**
*   **Pathogenesis:** Thiamine is required to form thiamine pyrophosphate (TPP), a crucial coenzyme for the E1 subunit. 
*   **Populations at Risk:** Chronic alcoholics and populations consuming polished rice.
*   **Clinical Features:** Causes a severe reduction in ATP production and accumulation of pyruvate, resulting in lactic acidosis, Wernicke-Korsakoff syndrome, and Beri-Beri.

**3. [[Arsenic Poisoning]]**
*   **Pathogenesis:** Arsenite (the trivalent form of arsenic) binds tightly to the sulfhydryl (-SH) groups of lipoic acid.
*   **Effect:** This effectively inactivates the E2 subunit of the PDH complex, halting cellular respiration and energy production, ultimately leading to neurological defects and death.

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
