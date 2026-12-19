---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 662
---

# Vitamin B12

### **Overview of Vitamin B12**
Vitamin B12, also known as [[Vitamin B12|cobalamin]], is a water-soluble vitamin and an essential hematinic agent required for normal [[DNA Replication\|DNA synthesis]], cellular proliferation, and the maintenance of [[Signal Transmission in Myelinated Fibers\|myelin]] integrity in the [[central nervous system]]. 

**Dietary Sources and Requirements**
*   **Sources:** Synthesized exclusively by microorganisms (bacteria) present in soil or animal intestines. The primary dietary sources for humans are animal by-products such as meat, liver, eggs, and dairy products. 
*   **Daily Requirement:** The minimum daily nutritional requirement for a normal adult is extremely low, approximately 2 to 5 Âµg.
*   **Risk of Deficiency:** Strict vegetarians (vegans) are at the highest risk of dietary deficiency, though it is rare overall due to food fortification.

---

### **Absorption of Vitamin B12**

The absorption of Vitamin B12 is a highly specialized, multi-step process that heavily relies on normal gastric and intestinal physiology. 

*   **Release from Food:** Dietary Vitamin B12 is ingested as protein conjugates. It is released from food in the stomach, a process facilitated by gastric acid and pancreatic proteases. 
*   **Binding in the Stomach:** Once released, it initially binds to a salivary-binding protein. Subsequently, it binds to Intrinsic Factor, a crucial glycoprotein (molecular weight ~60,000) secreted by gastric parietal cells.
*   **Active Transport in the Intestine:** The Vitamin B12-Intrinsic Factor complex travels through the gastrointestinal tract until it reaches the terminal ileum. Here, the complex interacts with specific receptors on the mucosal cell surface and undergoes carrier-mediated [[active transport]] into the systemic circulation. 
*   **Passive Diffusion:** When administered in massive therapeutic doses (gross excess), a very small fraction (about 1%) of Vitamin B12 can be absorbed via [[simple diffusion]] across the intestinal mucosa, completely independent of Intrinsic Factor.

> **Mnemonic for Vitamin B12 Absorption:** **G-I-T**
> *   **G**astric acid & proteases free it.
> *   **I**ntrinsic factor binds it.
> *   **T**erminal ileum absorbs it.

> [!warning] Diagram Alert
> Flowchart tracing the path of Vitamin B12 from ingestion to absorption, illustrating its release by gastric acid, binding to Intrinsic Factor in the stomach, and eventual receptor-mediated endocytosis at the terminal ileum.

---

### **Transport and Distribution**

Once absorbed into the bloodstream, the distribution and cellular uptake of Vitamin B12 are tightly regulated by specific plasma transport proteins known as Transcobalamins (TcI, TcII, and TcIII).

*   **Transcobalamin II (TcII):** This is the primary transport protein responsible for delivering Vitamin B12 to rapidly dividing tissues, such as the bone marrow. Tissue uptake, storage, and proper utilization are entirely dependent on the availability of Transcobalamin II. 
*   **Tissue Distribution:** It is distributed widely throughout the body, localizing predominantly in tissues with high cellular turnover rates.
*   **Storage:** Unlike most water-soluble vitamins, Vitamin B12 is extensively stored in the body. The Liver serves as the primary reservoir, containing approximately 1 to 10 mg of Vitamin B12. These immense hepatic stores are sufficient to last for several years, explaining why clinical deficiency takes a very long time to manifest after absorption ceases.

---

### **Metabolism and Utilization**

For physiological activity, stable pharmaceutical forms like Cyanocobalamin and Hydroxocobalamin must be metabolically converted within cells into two highly active coenzymes: Methylcobalamin and 5'-Deoxyadenosylcobalamin.

| Active Coenzyme Form | Enzyme Involved | Metabolic Role & Utilization | Consequence of Deficiency |
| :--- | :--- | :--- | :--- |
| **Methylcobalamin** | Homocysteine-methionine methyltransferase | Acts as a methyl donor to convert [[One-Carbon Metabolism\|Homocysteine]] into [[Methionine]]. This reaction concurrently converts inactive Methyl-tetrahydrofolate back into active Tetrahydrofolic acid (THF), which is essential for DNA synthesis. | Leads to the "folate trap," halting DNA synthesis and causing [[Megaloblastic anemia]]. |
| **5'-Deoxyadenosylcobalamin** | Methylmalonyl-CoA mutase | Acts as an essential cofactor for the isomerization of Methylmalonyl-CoA into Succinyl-CoA. This pathway channels odd-chain fatty acids and certain amino acids into the tricarboxylic acid cycle for energy production. | Methylmalonyl-CoA accumulates, distorting normal fatty acid synthesis in neural tissue, resulting in demyelination and severe [[Inherited Peripheral Neuropathy\|peripheral neuropathy]]. |

---

### **Excretion**

*   **Biliary Excretion:** Under normal physiological conditions, small amounts of Vitamin B12 are secreted into the [[bile]] but undergo extensive [[enterohepatic circulation]], where the vitamin is reabsorbed in the intestines. This efficient recycling mechanism contributes to the long half-life of the body's stores.
*   **Renal Excretion:** Excretion in the urine is normally negligible. However, when large therapeutic doses (greater than 100 Âµg) of Cyanocobalamin or Hydroxocobalamin are administered parenterally (intramuscularly or subcutaneously), the binding capacity of Transcobalamin II and tissue binding sites becomes rapidly saturated. The excess unbound vitamin is then rapidly cleared from the plasma and excreted into the urine within 24 hours.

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
