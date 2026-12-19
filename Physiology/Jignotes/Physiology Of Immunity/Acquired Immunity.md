---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 488
---

# Acquired Immunity

Acquired immunity (also known as adaptive immunity) is the highly specific defense mechanism of the body that develops after exposure to a pathogen, foreign substance, or abnormal cell. It is slower to develop than innate immunity but provides long-lasting and more effective protection due to its immense specificity and immunological memory. This extraordinary specificity is achieved through genetic rearrangements that endow [[B lymphocytes]] and [[T lymphocytes]] with a vast array of receptors capable of recognizing billions of different antigens.

Acquired immunity is broadly divided into two main components: **[[Humoral immunity]]** and **[[Cellular immunity]]**.

#### Humoral Immunity
Humoral immunity is antibody-mediated and functions primarily as the major defense against extracellular bacterial infections.
*   **Mediators:** It is mediated by circulating immunoglobulin antibodies found in the gamma-globulin fraction of the plasma proteins.
*   **Cellular Origin:** These antibodies are produced by plasma cells, which are terminally differentiated B lymphocytes. 
*   **Mechanism:** When an antigen enters the body, it can bind directly to appropriate receptors on B lymphocytes, although mounting a full antibody response usually requires physical contact and chemical signaling from [[Helper T cells]].
*   **Effector Actions:** Once secreted, antibodies protect the body by directly attacking and neutralizing antigens and by activating the [[complement system]].

> **Mnemonic for Antibody Classes:** 
> Remember **GAMED** to recall the 5 types of [[immunoglobulins]]: 
> Ig**G**, Ig**A**, Ig**M**, Ig**E**, Ig**D**.

#### Cellular Immunity
Cellular immunity (or cell-mediated immunity) is mediated by T lymphocytes and does not involve the production of antibodies.
*   **Functions:** It constitutes the major defense against intracellular organisms such as viruses, fungi, and certain bacteria (e.g., the tubercle bacillus). It is also responsible for defending the body against tumors, mediating delayed allergic reactions, and orchestrating the rejection of foreign tissue transplants.
*   **Subtypes of T Cells:**
    *   **Helper T cells (CD4+ T cells):** Produce various lymphokines (e.g., IL-2) that orchestrate both the humoral and cellular immune responses.
    *   **Cytotoxic T cells (CD8+ T cells):** Act as "killer cells" that attack and destroy cells bearing the targeted antigen.
*   **Mechanism of Killing:** Cytotoxic T cells bind tightly to the targeted cell and secrete hole-forming proteins called perforins. These proteins punch round holes in the target membrane, leading to fluid influx and initiating [[apoptosis]] (programmed cell death).

#### [[Antigen Recognition]] and Processing
The lymphocyte repertoire develops initially without any exposure to foreign antigens. Once an antigen is introduced, specific recognition processes are triggered:
1.  **Antigen Presentation:** For T lymphocytes to recognize a foreign invader, the antigen must first be ingested, partially digested, and presented by [[Antigen Presenting Cells|Antigen-presenting cells]] (APCs), such as [[macrophages]] or [[dendritic cells]].
2.  **The [[Immune Synapse]]:** The APC presents a peptide fragment of the antigen on its surface complexed with a [[Major Histocompatibility Complex]] (MHC) molecule. This complex binds to the receptor of a naive T lymphocyte, forming an immune synapse.
3.  **Activation and Proliferation:** The interaction activates the CD4+ T cell to produce cytokines, notably Interleukin-2 (IL-2). IL-2 acts in an autocrine fashion to stimulate cell multiplication, forming a specific clone of cells that respond exclusively to this antigen—a process known as clonal selection.
4.  **Immune Tolerance:** During early development, lymphocyte precursors that are strongly reactive to self-antigens are deleted through a process called negative selection, which creates immune tolerance. Autoimmune diseases (e.g., type 1 diabetes mellitus or myasthenia gravis) occur when this process fails and the body mounts an immune attack against its own normal proteins.

> [!warning] Diagram Alert
> Flowchart demonstrating the development and interaction of Humoral and Cellular Immunity, showing Antigen-Presenting Cells processing an antigen, forming an immune synapse with Helper T Cells, and the subsequent activation of Cytotoxic T cells and B cells (plasma cells)

#### Types of Acquired Immunity
Acquired immune responses can be broadly classified based on how the immunity is achieved:

| Type of Immunity | Mechanism of Acquisition | Examples |
| :--- | :--- | :--- |
| **Active Acquired Immunity** | The host's own immune system generates an immune response (antibodies or T cells) following exposure to an antigen. | Natural infection recovery; vaccination. |
| **Passive Acquired Immunity** | The host receives preformed antibodies from an external source, providing immediate but temporary protection. | Intravenous (I.V.) injection of antibodies (e.g., anti-D immunization for Rh-negative mothers); maternal antibodies passed through breast milk. |

#### Comparison: Humoral vs. Cellular Immunity

| Feature | Humoral Immunity | Cellular Immunity |
| :--- | :--- | :--- |
| **Mediating Cells** | B lymphocytes (differentiate into plasma cells) | T lymphocytes (Helper T cells, Cytotoxic T cells) |
| **Primary Effector** | Circulating immunoglobulin antibodies | Perforins and direct cell-to-cell interaction |
| **Primary Target** | Extracellular pathogens (especially bacteria) | Intracellular pathogens (viruses, fungi, tubercle bacillus), tumors, transplants |
| **Antigen Recognition** | Can recognize antigens directly via B cell receptors | Requires antigen processing and presentation by APCs via Major Histocompatibility Complex (MHC) molecules |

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
