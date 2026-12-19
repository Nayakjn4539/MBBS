---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 308
---
# Regulation of Gluconeogenesis

[[Gluconeogenesis]] and [[glycolysis]] are reciprocally regulated so that one pathway is relatively inactive when the other is highly active. The regulation ensures that the body carefully maintains the [[Blood glucose homeostasis|blood glucose level]] during states of fasting and starvation. The regulation occurs at three main levels: allosteric regulation, hormonal regulation (covalent modification and enzyme induction/repression), and substrate availability.

#### Key Regulatory Enzymes of Gluconeogenesis
The regulation primarily targets the four key irreversible enzymes of the gluconeogenic pathway:
1. **Pyruvate carboxylase (PC)**
2. **[[Phosphoenolpyruvate carboxykinase]] (PEPCK)**
3. **Fructose-1,6-bisphosphatase (F-1,6-BPase)**
4. **Glucose-6-phosphatase (G-6-Pase)**

*(Mnemonic to remember key enzymes: **P**athway **P**roduces **F**resh **G**lucose = **P**yruvate carboxylase, **P**EPCK, **F**ructose-1,6-bisphosphatase, **G**lucose-6-phosphatase).*

---

#### 1. Allosteric Regulation (Short-Term Control)
Allosteric modifiers rapidly alter the activity of existing enzymes based on the cellular energy state.

*   **Regulation of Pyruvate Carboxylase:**
    *   **Activated by:** **Acetyl CoA**. During starvation or fasting, excessive [[lipolysis]] provides high amounts of [[fatty acids]] to the liver. The [[beta-oxidation]] of fatty acids generates excess Acetyl CoA, which allosterically activates pyruvate carboxylase, diverting [[pyruvate]] toward gluconeogenesis. 
    *   **Inhibited by:** **Adenosine Diphosphate**. A low energy state (high ADP) inhibits this ATP-consuming process.

*   **Regulation of Fructose-1,6-bisphosphatase:**
    *   **Activated by:** **[[Citrate]]** and **[[Adenosine Triphosphate|ATP]]**. High energy signals accelerate glucose production.
    *   **Inhibited by:** **Adenosine monophosphate** and **[[Fructose-2,6-bisphosphate]]**. High AMP signals low cellular energy, favoring glycolysis over gluconeogenesis. 

---

#### 2. Hormonal Regulation (Long-Term & Covalent Control)
Hormones act by either modifying the phosphorylation state of enzymes (fast) or by altering the transcription of genes encoding the enzymes (slow/adaptive).

**A. Role of [[Glucagon]] and [[Epinephrine]]**
Secreted during fasting or stress, these hormones strongly stimulate gluconeogenesis.
*   **Covalent Modification (Phosphorylation):** Glucagon binds to hepatic receptors, increasing intracellular **[[Adenylyl Cyclase-cAMP System\|cAMP]]** and activating **[[Protein Kinase|Protein Kinase A]] (PKA)**. 
    *   PKA phosphorylates the liver isozyme of **pyruvate kinase**, rendering it *inactive*. This prevents the conversion of phosphoenolpyruvate (PEP) back to pyruvate, effectively pushing PEP toward glucose synthesis.
*   **Regulation via Fructose-2,6-bisphosphate:** Glucagon-induced PKA phosphorylates the bifunctional tandem enzyme **PFK-2/FBPase-2**. Phosphorylation activates the **FBPase-2** domain and inactivates the **PFK-2** domain. This drastically *lowers* the cellular levels of **Fructose-2,6-bisphosphate** (a potent allosteric inhibitor of Fructose-1,6-bisphosphatase). The relief of this inhibition highly stimulates gluconeogenesis.
*   **Enzyme Induction:** A high glucagon-insulin ratio promotes the transcription and synthesis of key gluconeogenic enzymes (**PEPCK**, **Fructose-1,6-bisphosphatase**, and **Glucose-6-phosphatase**) through the **cAMP response element-binding protein (CREB)**.

> [!warning] Diagram Alert
> Flowchart demonstrating the reciprocal regulation of glycolysis and gluconeogenesis by the bifunctional enzyme PFK-2/FBPase-2 under the influence of Glucagon and Insulin

**B. Role of [[Insulin]]**
Secreted in the well-fed state, insulin is the primary inhibitor of gluconeogenesis.
*   It lowers intracellular **cAMP** levels by activating **phosphodiesterase**, reversing the phosphorylation cascades initiated by glucagon.
*   It represses the genetic transcription and synthesis of all four key gluconeogenic enzymes (**Pyruvate carboxylase**, **PEPCK**, **Fructose-1,6-bisphosphatase**, and **Glucose-6-phosphatase**).

**C. Role of [[Glucocorticoids]] ([[Cortisol]])**
*   **Cortisol** promotes gluconeogenesis by upregulating the transcription of **PEPCK** and **Glucose-6-phosphatase**.
*   It also induces the synthesis of **hepatic amino transferases**, which helps funnel amino groups from skeletal muscle breakdown into the gluconeogenic pathway as substrates.

---

#### 3. Substrate Availability
The rate of gluconeogenesis is highly dependent on the flow of precursor molecules from extrahepatic tissues to the liver.
*   **Glucogenic amino acids:** During prolonged fasting, muscle protein catabolism releases amino acids. **[[Alanine]]** is the major contributor, reaching the liver via the **[[Glucose-alanine cycle]] (Cahill cycle)**, where it undergoes transamination to form pyruvate.
*   **Lactate:** Released from [[Red Cells|erythrocytes]] (which lack mitochondria) and actively exercising skeletal muscle. It is transported to the liver via the **[[Cori cycle]]** to be converted back into [[glucose]].
*   **[[Glycerol]]:** Liberated from the hydrolysis of stored **[[triacylglycerols]]** in adipose tissue during lipolysis. It is phosphorylated to glycerol-3-phosphate and oxidized to dihydroxyacetone phosphate (DHAP), entering the gluconeogenic pathway.

#### Summary of Enzyme Modulators in Gluconeogenesis
| Enzyme | Activators (Inducers) | Inhibitors (Repressors) |
| :--- | :--- | :--- |
| **Pyruvate carboxylase** | Acetyl CoA, Glucagon, Cortisol | ADP, Insulin |
| **PEPCK** | Glucagon, Cortisol, Epinephrine | Insulin |
| **Fructose-1,6-bisphosphatase** | Citrate, ATP, Glucagon, Cortisol | AMP, Fructose-2,6-bisphosphate, Insulin |
| **Glucose-6-phosphatase** | Glucagon, Cortisol, Epinephrine | Insulin |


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
