---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 227
---
# IGF-1

### **Insulin-Like Growth Factor-1 (IGF-1) / Somatomedins**

**Insulin-like growth factor-1 (IGF-1)**, previously known as **Somatomedin C**, is a polypeptide hormone that plays a pivotal role in childhood growth and continues to have anabolic effects in adults. It serves as the primary extracellular mediator for the effects of **[[Growth Hormone]] (GH)**, which is secreted by the **Anterior Pituitary** gland.

---

#### **1. Synthesis and Source**
The production of IGF-1 is strictly dependent on the presence and binding of Growth Hormone to its target tissues via **JAK-STAT signaling** pathways. 

*   **Systemic Source (Endocrine):** The **Liver** is the major source of circulating IGF-1 in the bloodstream.
*   **Local Source (Paracrine/Autocrine):** IGF-1 is also produced locally by various other target cells (like cartilage, bone, and muscle), where it acts locally in a paracrine or autocrine manner to stimulate cellular growth and division.

> [!warning] Diagram Alert
> Flowchart demonstrating the Hypothalamus (GHRH) -> Anterior Pituitary (GH) -> Liver (IGF-1) axis and the negative feedback loop.

---

#### **2. Mechanism of Action and Receptors**
*   **Receptor Homology:** The **IGF-1 receptor** is structurally and functionally analogous to the **Insulin receptor**. 
*   **Signal Transduction:** Because of its structural similarity to the insulin receptor, the IGF-1 receptor operates primarily via direct transmembrane activation of **tyrosine protein kinase**, triggering a phosphorylation cascade that regulates various intracellular enzymes and gene expression.

---

#### **3. Physiological Actions**
While Growth Hormone has several direct metabolic actions (like anti-insulin effects), its growth-promoting and anabolic effects are mediated *indirectly* through IGF-1. 

**Key functions include:**
*   **Growth Promotion:** Stimulates hyperplasia (increase in cell number) and hypertrophy (increase in cell size) in bones, cartilage, and soft tissues.
*   **Protein Metabolism:** Promotes positive nitrogen balance by increasing cellular uptake of amino acids and enhancing **protein synthesis** (nitrogen retention).
*   **Insulin-like Metabolic Effects:** True to its name, IGF-1 mimics some actions of insulin. It promotes:
    *   **[[Lipogenesis]]** (fat synthesis).
    *   **Glucose uptake** by skeletal muscles.

| Feature | Direct Actions of GH | Indirect Actions (via IGF-1) |
| :--- | :--- | :--- |
| **Target Receptor** | GH receptor (JAK-STAT pathway) | IGF-1 receptor (Tyrosine kinase pathway) |
| **Carbohydrate Metabolism** | Decreases glucose uptake (Diabetogenic) | Increases glucose uptake (Insulin-like) |
| **Fat Metabolism** | Promotes lipolysis | Promotes lipogenesis |
| **Tissue Growth** | Triggers IGF-1 release | Direct stimulation of cell division and bone elongation |

---

#### **4. Clinical and Pharmacological Significance**

**Biomarker for GH Disorders:**
Because Growth Hormone is secreted in a pulsatile manner and has a short half-life, direct measurement of GH is often unreliable. Instead, **Serum IGF-1 levels** remain relatively stable throughout the day and serve as a reliable clinical biomarker for evaluating GH secretion.
*   **Elevated IGF-1:** Indicates **[[Acromegaly]]** or **[[Gigantism]]**.
*   **Decreased IGF-1:** Indicates **[[Growth Hormone deficiency]]** (Dwarfism).

**Pharmacotherapy Integration:**
*   **Pegvisomant:** A highly specific **GH receptor antagonist** used in the treatment of **Acromegaly**. It binds to the GH receptor and induces internalization but fails to trigger the conformational change needed for JAK-STAT signaling. Consequently, it blocks the hepatic synthesis and secretion of IGF-1. The dose of Pegvisomant is titrated clinically based on monitoring serum IGF-1 levels until they normalize.

---

**Mnemonic to remember IGF-1 Features:**
**"IGF-1 Acts Like INSULIN"**
*   **I**ndirect mediator of GH 
*   **N**itrogen retention (Anabolic)
*   **S**ynthesized in the Liver
*   **U**ptake of glucose into muscles
*   **L**ipogenesis promoter
*   **I**nsulin-receptor analogue
*   **N**ormalizes in acromegaly with Pegvisomant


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
