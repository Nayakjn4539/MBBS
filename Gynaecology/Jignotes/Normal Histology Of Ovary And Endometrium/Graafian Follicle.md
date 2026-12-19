---
status: pending
tags: []
subject: Gynaecology
topic: Normal Histology Of Ovary And Endometrium
up: 17
---

# Graafian Follicle

The **Graafian follicle** (also known as the **tertiary follicle** or **pre-ovulatory follicle**) represents the final stage of follicular development before ovulation. It is a large, mature, fluid-filled structure within the **ovary** that contains the secondary oocyte ready for release.

---

### Structure and Histology

The Graafian follicle is characterized by its large size (approx. 20-25 mm in diameter) and specific histological layers.

#### 1. The Oocyte
*   **Secondary Oocyte:** The follicle contains a **secondary oocyte** that has completed the first meiotic division and is arrested in **metaphase II**.
*   **Zona Pellucida:** A thick, glycoprotein layer surrounding the oocyte plasma membrane. It plays a crucial role in fertilization (sperm binding).

#### 2. Follicular Fluid (Liquor Folliculi)
*   The follicle contains a single, large, fluid-filled cavity called the **antrum**.
*   The fluid is rich in **[[estrogen]]**, hyaluronic acid, and other regulatory factors secreted by granulosa cells.

#### 3. Granulosa Cells (Stratum Granulosum)
These are stratified cuboidal cells surrounding the antrum. Based on their location, they are divided into:
*   **Mural Granulosa Cells:** Form the outer wall of the follicle, resting on the basement membrane. They are highly active in steroidogenesis (converting androgens to estrogens).
*   **Cumulus Oophorus:** A mound of granulosa cells that projects into the antrum and attaches the oocyte to the follicle wall.
*   **Corona Radiata:** The innermost layer of cumulus cells directly surrounding the zona pellucida and oocyte. These cells remain attached to the oocyte after ovulation.

#### 4. Theca Layers
Surrounding the basement membrane of the granulosa cells are the thecal layers, derived from the ovarian stroma:
*   **Theca Interna:** The inner, vascularized layer containing steroid-secreting cells. These cells possess receptors for **Luteinizing Hormone (LH)** and synthesize **[[androgens]]** (androstenedione) from cholesterol.
*   **Theca Externa:** The outer fibrous connective tissue layer containing smooth muscle cells and collagen. It merges with the surrounding ovarian stroma.

> [!warning] Diagram Alert
> Cross-section of a Graafian follicle showing Theca externa, Theca interna, Basement membrane, Mural granulosa cells, Antrum, Cumulus oophorus, Corona radiata, Zona pellucida, and Secondary Oocyte

---

### Hormonal Regulation and Function

The development and function of the Graafian follicle are tightly regulated by the **Hypothalamic-Pituitary-Ovarian axis**.

| Cell Type | Receptor | Primary Hormone Action | Function |
| :--- | :--- | :--- | :--- |
| **Theca Interna** | **LH receptors** | Stimulated by **[[Luteinizing Hormone\|LH]]** | Synthesizes **androgens** (Androstenedione) from Cholesterol. |
| **Granulosa Cells** | **FSH receptors** | Stimulated by **[[Follicle-Stimulating Hormone\|FSH]]** | Aromatizes androgens (from theca cells) into **[[Cholesterol to steroid hormones\|estradiol]]** (estrogen) via the enzyme **aromatase**. Also secretes **Inhibin B**. |

*   **Two-Cell, Two-Gonadotropin Theory:** LH stimulates theca cells to produce androgens. These androgens diffuse across the basement membrane to granulosa cells, where FSH stimulates aromatase to convert them into estrogens.

---

### Life Cycle of the Graafian Follicle

#### 1. Selection and Dominance
*   From a cohort of developing antral follicles, one is selected to become the **dominant follicle** (Graafian follicle) around day 5-7 of the cycle.
*   The dominant follicle produces high levels of **estrogen** and **[[Inhibin]]**, which suppress FSH levels (negative feedback), causing other follicles to undergo **atresia**.

#### 2. Pre-Ovulatory Stage
*   Rapid growth occurs due to fluid accumulation.
*   High estrogen levels eventually trigger a positive feedback loop, leading to the **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]**.
*   **LH Surge Effects:**
    *   Resumption of meiosis I in the primary oocyte (forming the secondary oocyte and first polar body).
    *   Luteinization of granulosa cells (start producing progesterone).
    *   Expansion of the cumulus oophorus.
    *   Synthesis of proteolytic enzymes (e.g., collagenase, plasmin) to weaken the follicle wall.

#### 3. Ovulation
*   The follicle protrudes from the ovarian surface (stigma formation).
*   The wall ruptures, releasing the oocyte-cumulus complex into the peritoneal cavity (to be caught by the fallopian tube fimbriae).

#### 4. Post-Ovulation
*   The remaining theca and granulosa cells collapse and undergo luteinization to form the **[[Corpus Luteum]]**, which secretes high levels of **[[progesterone]]** to support potential implantation.

---

### Key Differences: Secondary vs. Graafian Follicle

| Feature | Secondary (Antral) Follicle | Graafian (Tertiary) Follicle |
| :--- | :--- | :--- |
| **Size** | Smaller | Largest (up to 25 mm) |
| **Antrum** | Small fluid spaces coalescing | Single large antrum |
| **Oocyte** | Primary Oocyte (until LH surge) | Secondary Oocyte (after LH surge) |
| **Cumulus Oophorus** | Present | Distinct and prominent |
| **Fate** | Growth or Atresia | Ovulation (or Atresia) |

---

### Clinical Significance

*   **Polycystic Ovarian Syndrome (PCOS):** Characterized by numerous small antral follicles ("necklace sign") arrested in development; ovulation of a Graafian follicle rarely occurs due to hormonal imbalance (high LH/FSH ratio, high androgens).
*   **Ovulation Induction**: In infertility treatments (IVF/IUI), drugs like **Clomiphene Citrate** or gonadotropins are used to stimulate the development of multiple Graafian follicles (superovulation).
*   **Follicular Cysts:** If a Graafian follicle fails to rupture, it may persist as a functional **follicular cyst**, which can cause menstrual irregularities or pelvic pain.
*   **Mittelschmerz:** Mid-cycle pelvic pain caused by the rupture of the Graafian follicle and release of fluid/blood into the peritoneal cavity.

---

### Mnemonic
**Layers of the Follicle (Outside to Inside):**
**T**he **G**irl **C**atches **Z**ebras
*   **T**heca (Externa/Interna)
*   **G**ranulosa
*   **C**umulus Oophorus / Corona Radiata
*   **Z**ona Pellucida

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
