---
status: pending
tags: []
subject: Physiology
topic: Glomerular Filtration
up: 312
---

# Role of capillary endothelium, basement membrane, and podocytes

### Glomerular Filtration Barrier
The first step in urine formation is the passive ultrafiltration of plasma from the glomerular capillaries into Bowman's space. This process is highly selective and depends on the glomerulo-capsular filtration barrier, a complex structure consisting of three distinct layers. This barrier permits the passage of water and small solutes while preventing the filtration of blood cells and large [[plasma proteins]].

> [!warning] Diagram Alert
> cross-sectional view of the glomerular filtration barrier showing the fenestrated capillary endothelium the glomerular basement membrane and the podocyte foot processes with filtration slits

#### 1. Capillary Endothelium
The innermost layer of the filtration barrier is the [[Mechanisms maintining Fluidity of Blood|endothelium]] of the glomerular capillaries.
*   **Structure:** It is a fenestrated epithelium, meaning it contains large pores or windows (fenestrae) that are approximately 70 to 100 nm in diameter.
*   **Permeability:** These fenestrations freely allow the passage of water, [[sodium]], urea, and [[glucose]]. However, they are too small to allow the passage of formed elements like red blood cells, [[Functions of Blood|white blood cells]], and [[platelets]].
*   **Charge:** The surface of the endothelial cells is coated with a thick layer of negatively charged glycoproteins (polyanions). This negative charge strongly repels anionic plasma proteins such as [[albumin]], preventing them from leaving the bloodstream.

#### 2. Glomerular Basement Membrane (GBM)
The middle layer is a non-cellular extracellular matrix sandwiched between the capillary endothelium and the podocytes.
*   **Structure:** The basement membrane consists of a dense network of collagen and proteoglycans. It lacks visible gaps or pores but acts as a highly effective microfilter.
*   **Function:** It is the primary barrier preventing the filtration of large plasma proteins. 
*   **Charge:** Like the endothelium, the glomerular basement membrane contains strongly negatively charged particles (such as heparan sulfate proteoglycans) that provide significant charge selectivity.

#### 3. Podocytes (Visceral Epithelium)
The outermost layer of the filtration barrier is formed by the visceral layer of Bowman's capsule, which is composed of highly specialized epithelial cells called podocytes.
*   **Structure:** Podocytes have a large cell body with long primary processes that branch into secondary foot processes (pedicels). These foot processes wrap around the glomerular capillaries and interdigitate with one another.
*   **Filtration Slits:** The gaps between the interdigitating foot processes are called filtration slits (approximately 25 nm wide).
*   **Filtration Slit Diaphragm:** The filtration slits are bridged by a thin, zipper-like structure called the filtration slit diaphragm. This diaphragm is composed of key structural proteins, most notably nephrin, podocin, and NEPH-1. It forms minute rectangular pores (40 × 140 Å) that act as the final sieve.
*   **Charge:** The podocytes and their filtration slits are also covered with a polyanionic coating to further repel proteins.

---

### Key Principles of Glomerular Filtration

The movement of molecules across the glomerular filtration barrier is determined by two main properties:

1.  **Size Selectivity:** 
    *   Molecules with a diameter of **< 4 nm** (e.g., [[Normal maintenance fluid and electrolyte requirements|electrolytes]], glucose, [[amino acids]]) filter freely.
    *   Molecules **> 8 nm** are almost totally excluded.
2.  **Charge Selectivity:** 
    *   Because all three layers of the filtration barrier possess strong negative charges, the passage of molecules is highly dependent on their electrical charge. 
    *   For molecules of the same size, **cationic molecules** (positively charged) filter most easily, followed by **neutral molecules**. **Anionic molecules** (negatively charged, like albumin) are highly restricted.

---

### Summary Table: Layers of the Filtration Barrier

| Layer | Anatomical Feature | Key Functional Role | Charge Property |
| :--- | :--- | :--- | :--- |
| **Capillary Endothelium** | Fenestrations (70-100 nm) | Blocks blood cells (RBCs, WBCs, platelets) | Negatively charged glycoproteins |
| **Glomerular Basement Membrane** | Acellular matrix of collagen/proteoglycans | Primary barrier to large plasma proteins | Highly negative (heparan sulfate) |
| **Podocytes** | Foot processes, Filtration slits, Nephrin | Final selective barrier via filtration slit diaphragm | Polyanionic coating |

*💡 **Mnemonic to remember the layers of the Filtration Barrier from inside (blood) to outside (urine):***
**E**very **B**arrier **P**rotects
*   **E**ndothelium (Capillary)
*   **B**asement Membrane
*   **P**odocytes

---

### [[Epinephrine#Applied Physiology|Applied Physiology]] & Clinical Correlations

*   **[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]:** A clinical condition characterized by massive [[proteinuria]] (excess protein in the urine), hypoalbuminemia, and severe [[edema]]. It occurs when the glomerular filtration barrier loses its structural integrity or its negative charge.
*   **[[Minimal Change Disease]]:** A common cause of nephrotic syndrome in children where the podocyte foot processes lose their normal interdigitating structure and become flattened (known as podocyte effacement). The loss of the polyanionic negative charge allows albumin to leak into the urine.
*   **Genetic Mutations:** Mutations in the genes coding for slit diaphragm proteins lead to severe kidney disease. For example, a mutation in the *NPHS1* gene (which codes for nephrin) leads to [[General Medicine/Jignotes/Renal/Nephrotic Syndrome#Congenital Nephrotic Syndrome|congenital nephrotic syndrome]], characterized by massive proteinuria from birth due to an absent or abnormal filtration slit diaphragm. Similarly, mutations in the *NPHS2* gene (which codes for podocin) result in steroid-resistant nephrotic syndrome.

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
