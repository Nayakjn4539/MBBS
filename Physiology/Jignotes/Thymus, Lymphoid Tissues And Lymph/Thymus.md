---
status: pending
tags: []
subject: Physiology
topic: Thymus, Lymphoid Tissues And Lymph
up: 455
---

# Thymus

### Structure and Properties of the Thymus

The `Thymus is a `primary lymphoid organ that plays a central role in the development and maturation of [[T lymphocytes]] (T cells). It is a unique organ that undergoes significant structural changes throughout a person's life.

**General Properties and Location:**

- **Location:** Situated in the `superior mediastinum, anterior to the trachea and great vessels.
- **Weight & Age-related Changes:** At birth, it weighs approximately 10–15 grams. It continues to grow, reaching its maximum weight of 30–40 grams at puberty. After puberty, it undergoes gradual atrophy and is largely replaced by `adipose tissue in adults, leaving only a rudimentary, less cellular structure.
- **Lymphatic Supply:** Unlike [[lymph nodes]], the thymus does not receive any `afferent lymphatics; it only has efferent lymphatics.

> [!warning] Diagram Alert
> anatomical location of the thymus in the superior mediastinum and its macroscopic lobulated structure

---

### Macroscopic and Microscopic Structure

The structural organization of the `Thymus` is highly specialized to support `lymphopoiesis.

**1. Gross Anatomy:**

- Consists of right and left lobes joined together by `fibrous tissue.
- Surrounded by a dense `connective tissue capsule.
- Connective tissue septa (trabeculae) pass inward from the capsule, dividing the lobes into numerous smaller `lobules (about 2 mm in diameter).

**2. Histology of the Thymic Lobule:**
Each lobule is divided into two distinct zones: an outer, darkly staining **`Cortex** and an inner, lighter-staining **`Medulla**. The medulla of adjoining lobules is continuous throughout the gland.

| Feature                | `Cortex`                                                  | `Medulla`                                                 |
| :--------------------- | :-------------------------------------------------------- | :-------------------------------------------------------- |
| **Cellularity**        | Highly cellular and densely packed with dividing T-cells. | Less cellular, making it appear paler under a microscope. |
| **Lymphocytes**        | Contains abundant immature `thymocytes.                   | Contains fewer, more mature [[lymphocytes]].              |
| **Epithelial Cells**   | Type 1, 2, 3, and 4 `epitheliocytes (Nurse cells).        | Type 4 and 5 `epitheliocytes`.                            |
| **Special Structures** | `Haemothymic barrier (Blood-thymus barrier).              | `Hassall's corpuscles (Corpuscles of Hassall).            |

**3. Key Cellular Components:**

- **`Thymocytes`:** These are the `lymphocytes` of the thymus. `Stem cells from the `bone marrow enter the superficial cortex, divide repeatedly, and move toward the medulla as they mature.
- **`Epitheliocytes` (Epithelial Cells):** Seven types of epithelial cells provide the structural framework and functional environment for T-cell development.
  - _Type 1:_ Line the inner capsule, septa, and blood vessels to form the `haemothymic barrier` (preventing unselected antigens from reaching developing T-cells).
  - _Type 2 & 3:_ Found in the outer and middle cortex.
  - _Type 4:_ Located in the deepest parts of the cortex and medulla.
  - _Type 5:_ Surround the `Hassall's corpuscles`.
  - _Thymic Nurse Cells:_ Cortical epitheliocytes are often called `thymic nurse cells because they harbor, nourish, and eventually destroy lymphocytes that react against self-antigens.
- **`Hassall's corpuscles`:** Small, rounded, pink-staining hyaline masses found _exclusively_ in the thymic medulla. They consist of a central core of degenerating [[macrophages]] and epithelial cells surrounded by concentrically arranged `epitheliocytes`.

> [!warning] Diagram Alert
> histological cross-section of a thymic lobule showing the dense cortex, pale medulla, thymocytes, and concentric Hassall's corpuscles

---

### Functions of the Thymus

The `Thymus` is essentially the "training academy" for the adaptive immune system.

1.  **Development of [[Cellular Immunity]]:**
    - It is the primary site for the maturation and differentiation of `bone marrow`-derived pre-T cells into mature, immunocompetent `T lymphocytes`.
2.  **`Negative Selection (Immunological Tolerance):**
    - During active mitosis in the cortex, lymphocytes acquire `T-cell receptors with random mutations to recognize millions of different proteins.
    - The thymus heavily screens these cells. Any `thymocytes` that strongly react against the body's own _self-antigens_ are destroyed via [[apoptosis]] and phagocytosed by `macrophages`. This prevents [[autoimmune diseases]].
3.  **Endocrine Functions:**
    - The reticular epithelial cells of the thymus secrete specific local `Functional Organization Of The Human Body And Control Of Internal Environment essential for `lymphopoiesis`.
    - **[[Thymosin]]** and **`Thymopoietin**: Crucial for the proliferation, differentiation, and development of T-cells.
    - **`Thymic humoral factor**: Controls the multiplication of [[helper T cells]] and `suppressor T cells (cytotoxic T cells).

---

### Applied and Clinical Physiology

- **`Thymectomy Effects:** Surgical removal of the thymus (`thymectomy`) in young animals or humans leads to `lymphocytopenia (depletion of T-cells), severe immunodeficiency, increased susceptibility to infections, failure to reject transplanted organs, and suppression of delayed hypersensitivity reactions. In adults, the effects are less severe because mature T-cell populations have already seeded secondary lymphoid organs (like the [[spleen]] and `lymph nodes`).
- **[[Myasthenia Gravis]]:** An `autoimmune disease characterized by profound skeletal muscle weakness. Antibodies are produced against [[acetylcholine receptors]] at the neuromuscular junction. It is frequently associated with an enlarged thymus or a thymic tumor ([[thymoma]]). Performing a `thymectomy` often results in considerable clinical improvement for these patients.

---

### 💡 Mnemonic for the Thymus

Remember the key features with **T-H-Y-M-U-S**:

- **T** - **T**-cell maturation site (Primary lymphoid organ).
- **H** - **H**assall's corpuscles (found only in the medulla).
- **Y** - **Y**outh (Largest and most active during childhood/puberty).
- **M** - **M**ediastinum (Located in the superior mediastinum).
- **U** - **U**nique lymphatic supply (Efferent only; _no_ afferent lymphatics).
- **S** - **S**ecretes hormones (`Thymosin`, `Thymopoietin`).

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
