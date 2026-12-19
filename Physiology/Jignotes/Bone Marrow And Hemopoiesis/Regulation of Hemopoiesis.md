---
status: pending
tags: []
subject: Physiology
topic: Bone Marrow And Hemopoiesis
up: 413
---

# Regulation of Hemopoiesis

The continuous production and replacement of blood cells is tightly regulated to meet the daily demands of the body and respond to extreme situations such as hemorrhage or infection. This intricate regulation is primarily governed by [[hemopoietic growth factors]], the hematopoietic microenvironment, and essential nutritional factors.

#### 1. Hemopoietic Growth Factors (HGFs) / Cytokines
Hemopoiesis is driven by a variety of [[Cytokines|cytokines]] and glycoprotein hormones that stimulate the proliferation, differentiation, and survival of pluripotent stem cells and progenitor cells. Many of these are nonspecific (affecting multiple lineages), while others are highly specific.

*   **[[Erythropoietin]] (EPO):**
    *   *Source:* Mainly secreted by the peritubular capillary cells of the [[kidney]] (85%) and the perivenous hepatocytes of the liver (15%).
    *   *Stimuli:* [[Hypoxia]] is the primary trigger. Other stimuli include [[alkalosis]], [[androgens]], and [[catecholamines]] (via Î²-receptor action).
    *   *Mechanism:* It stimulates [[erythropoiesis]] by acting on the CFU-E (Colony-Forming Unit-Erythrocyte) and inhibiting the apoptosis of red blood cell precursors.
*   **Thrombopoietin (TPO):**
    *   *Source:* Primarily produced by the liver and kidneys.
    *   *Mechanism:* Stimulates thrombopoiesis by promoting the proliferation and maturation of megakaryocytes into [[platelets]].
*   **Colony-Stimulating Factors (CSFs):**
    *   **Granulocyte-Macrophage Colony-Stimulating Factor (GM-CSF):** Promotes the development of both granulocytes and [[monocytes]]. Clinically available as the drug [[Sargramostim]].
    *   **Granulocyte Colony-Stimulating Factor (G-CSF):** Specifically stimulates the production of [[Leukocyte Classification#Neutrophils|neutrophils]]. Clinically available as [[Filgrastim]].
    *   **Macrophage Colony-Stimulating Factor (M-CSF):** Specific for the maturation of monocytes into [[tissue macrophages]].
*   **[[Interleukins]] (ILs):**
    *   **Interleukin-3 (IL-3):** A multi-lineage growth factor that promotes the survival and growth of early hemopoietic stem cells.
    *   **Interleukin-5 (IL-5):** Specifically drives the differentiation and proliferation of [[Neutrophil Structure and Function|eosinophils]].
    *   **Interleukin-4 (IL-4) & IL-3:** Promote basophil development.
*   **Stem Cell Factor (SCF):** 
    *   Binds to the c-kit receptor and works synergistically with other interleukins to maintain the pool of pluripotent stem cells.

#### 2. The Hematopoietic Microenvironment
The physical environment of the bone marrow is crucial for regulating cell production.
*   **Marrow Stroma:** Consists of a network of sinusoidal capillaries, [[Scleroderma|fibroblasts]], adipocytes (fat cells), [[Mechanisms maintining Fluidity of Blood|endothelial cells]], and [[macrophages]].
*   These stromal cells provide direct cell-to-cell interactions via cell adhesion molecules and secrete the necessary cytokines locally to influence hemopoiesis right at the "erythroid nests" and precursor sites.

#### 3. Nutritional Factors
Adequate hemopoiesis relies heavily on the availability of specific nutrients for cellular division and hemoglobin synthesis.
*   **[[Vitamin B12]] & [[Folic Acid]]:** Essential for [[DNA Replication|DNA synthesis]] and nuclear maturation. Their deficiency impairs cell division, leading to the production of large, fragile cells known as megaloblasts, resulting in [[megaloblastic anemia]].
*   **[[Iron]]:** Crucial for the formation of [[heme]] during hemoglobin synthesis. Insufficient iron leads to microcytic hypochromic anemia.

> [!warning] Diagram Alert
> Flowchart demonstrating the interplay of hemopoietic growth factors bone marrow microenvironment and precursor cells leading to mature blood cells

#### Summary Table of Major Hemopoietic Regulators

| Growth Factor | Major Source | Target Cell / Lineage |
| :--- | :--- | :--- |
| **Erythropoietin (EPO)** | Kidney, Liver | CFU-E (Erythrocytes) |
| **Thrombopoietin (TPO)** | Liver, Kidney | Megakaryocytes (Platelets) |
| **GM-CSF** | [[T lymphocytes]], macrophages, endothelial cells | Granulocytes, Monocytes |
| **G-CSF** | Macrophages, endothelial cells | Neutrophils |
| **Interleukin-5** | T lymphocytes | Eosinophils |

> **Mnemonic for Hemopoietic Growth Factors:**
> **E**very **T**iny **C**ell **I**s **S**pecial
> **E** = **E**rythropoietin
> **T** = **T**hrombopoietin
> **C** = **C**olony-Stimulating Factors (GM-CSF, G-CSF, M-CSF)
> **I** = **I**nterleukins (IL-3, IL-5)
> **S** = **S**tem Cell Factor (SCF)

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
