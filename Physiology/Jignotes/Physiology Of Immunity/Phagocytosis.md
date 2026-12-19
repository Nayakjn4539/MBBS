---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 490
---

# Phagocytosis

### Phagocytosis in Immunity

Phagocytosis is the process of cellular ingestion and destruction of offending agents, such as invading microorganisms, foreign particles, and necrotic tissue debris. It represents a crucial component of the body's [[innate immunity]] and inflammatory response.

#### Major Phagocytic Cells
The primary cells responsible for phagocytosis are leukocytes that belong to the [[mononuclear phagocyte system]] and granulocyte lineages:
*   **[[Leukocyte Classification#Neutrophils|Neutrophils]]**: Highly motile and act as the first line of defense against acute infections. 
*   **[[Macrophages]]**: Derived from circulating [[monocytes]], these are the second line of defense (for chronic infections) and are far more powerful than neutrophils. A single macrophage can phagocytize up to five times as many bacteria as a neutrophil and can engulf much larger particles, including necrotic tissue and entire neutrophils.

#### Selective Procedures for Phagocytosis
To prevent the accidental ingestion and destruction of normal, healthy host cells, phagocytes rely on three selective criteria:
1.  **Surface Texture**: Most natural structures in the body have smooth surfaces, which resist phagocytosis. Pathogens and dead tissues often have rough surfaces, increasing the likelihood of ingestion.
2.  **Protective Protein Coats**: Normal host cells possess protective protein coats that actively repel phagocytes. Dead tissues and foreign particles lack these protective coats.
3.  **Opsonization**: The immune system produces [[antibodies]] that target and adhere to specific bacterial membranes. The antibody then combines with the C3 product of the complement cascade. These C3 molecules attach to specific receptors on the phagocyte membrane, tagging the pathogen for destruction. 

#### Steps of Phagocytosis
The sequential mechanism of phagocytic action can be easily remembered using the mnemonic:
**C**an **M**acrophages **A**lways **I**ngest **D**ead **E**nemies?
*(Chemotaxis, Margination, Adherence, Ingestion, Digestion, Exocytosis)*

1.  **Chemotaxis**: Phagocytes are attracted to the inflamed tissue by chemical signals (cytokines and toxins). They move in a unidirectional manner toward the source, guided by a concentration gradient that is effective up to 100 µm away.
2.  **Margination and Diapedesis**: Phagocytes adhere to the endothelial lining of the capillaries and venules, then squeeze through the vessel wall spaces into the interstitial tissue.
3.  **Adherence**: The phagocyte recognizes and tightly binds to the target, a process highly accelerated by opsonization.
4.  **Ingestion (Engulfment)**: The phagocyte extends projections of its cell membrane (pseudopods) around the target. Once the edges fuse, the particle is internalized within an enclosed vesicle known as a **phagosome**.
5.  **Digestion and Killing**: 
    *   Once inside, cytoplasmic [[lysosomes]] fuse with the phagosome to form a single combined vesicle called a **phagolysosome**.
    *   The lysosomes release powerful acid hydrolases and proteolytic enzymes.
    *   Additionally, phagocytes (especially neutrophils) produce highly reactive oxidants (like superoxide, hydrogen peroxide, and hypochlorite) in a process called the respiratory burst, which is lethal to the engulfed bacteria.
6.  **[[Exocytosis]]**: After the microbe is completely digested into harmless microbial debris, the residual waste is expelled from the phagocyte via exocytosis.

> [!warning] Diagram Alert
> Flowchart of phagocytosis showing a macrophage binding to an opsonized microbe, engulfing it to form a phagosome, fusing with a lysosome to form a phagolysosome, digesting the microbe, and releasing the debris via exocytosis.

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
