---
status: pending
tags: []
  [
    Iodide_Trapping,
    Sodium_Iodide_Symporter,
    Pendrin,
    Thyroid_Hormone_Synthesis,
    NIS,
    Hyperthyroidism,
    Radioactive_Iodine_Uptake,
  ]
subject: Physiology
topic: Thyroid Gland
up: 871
---

# Iodide Trapping

### Mechanism of `Iodide Trapping

The uptake of `iodide from the blood into the thyroid follicular cells is the first and most critical step in thyroid hormone synthesis.

- **Concentration & Electrical Gradients:** The normal plasma concentration of `iodide` is approximately 0.3 Âµg/dL, while the concentration inside the active `thyroid gland` is significantly higher. Additionally, `iodide` (Iâ») is a negatively charged ion, and the resting membrane potential of the thyroid cell is -50 mV. Therefore, `iodide` must be aggressively pumped into the cell _against_ both its electrical and chemical gradients.
- **Basolateral Transport ([[Sodium-Iodide Symporter]]):** Active transport of `iodide` is mediated by the `Sodium-Iodide Symporter` (`NIS), which is located on the basolateral plasma membrane of the `thyrocytes.
- **Gradient Maintenance:** The `NIS` relies on secondary active transport, utilizing the sodium concentration gradient. A specialized [[Na+-K+ ATPase]] pump continuously pumps `Na+ back out into the interstitium to maintain the vital electrical and chemical gradients necessary for sustained `iodide` uptake.

### Apical Transport into the Follicular Lumen

Once inside the cytoplasm of the `thyroid follicular cells`, `iodide` must cross the apical membrane into the `colloid space of the [[thyroid follicle]], where organification and hormone synthesis occur.

- **[[Pendrin]]:** `Iodide` is transported out of the cell and into the follicular lumen by a highly specific chloride-iodide counter-transporter molecule known as `pendrin`.

> [!warning] Diagram Alert
> Flowchart showing the basolateral transport of Iodide from the blood via the Sodium-Iodide Symporter (NIS) driven by the Na+-K+ ATPase pump, followed by apical transport via Pendrin into the colloid lumen.

### Regulation of `Iodide Trapping`

- **`Thyroid Stimulating Hormone ([[Thyroid-Stimulating Hormone|TSH]]):** The entire process of `iodide trapping` is primarily governed by `TSH` released from the `anterior pituitary gland.
- `TSH` strongly induces the cellular expression and retention of `NIS` channels in the basolateral membrane, directly facilitating prolonged and efficient `iodide` uptake.

### Extrathyroidal `Iodide Trapping`

Other tissues in the body also express `NIS` and can transport `iodide` against a concentration gradient. However, unlike the `thyroid gland`, trapping in these extrathyroidal tissues is **not affected by `TSH`**.
These tissues include:

- [[Salivary glands]]
- `Gastric mucosa
- [[Placenta Functions|Placenta]]
- [[Ciliary body]] of the eye
- `Choroid plexus
- `Mammary glands

### Clinical Significance and Pharmacological Inhibitors

Certain drugs and environmental anions act on the `Sodium-Iodide Symporter` to inhibit `iodide trapping`. These are clinically useful in the management of[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] or experimentally significant.

| Substance                   | Mechanism of Action                            | Clinical/Physiological Relevance                                                                                              |
| :-------------------------- | :--------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------- |
| **`Perchlorate (HClO4â»)**  | Competitive/noncompetitive inhibition of `NIS` | Blocks `iodide trapping`. If an organification defect is present, administering it rapidly flushes `iodide` out of the gland. |
| **`Thiocyanate (CNSâ»)**    | Competitive inhibition of `NIS`                | Functions as an `antithyroid drug to decrease thyroid hormone synthesis.                                                      |
| **`Pertechnetate (TcO4â»)** | Competes with `iodide` for `NIS` transport     | Used clinically as a radioactive tracer (`Technetium-99m) for thyroid scanning.                                               |
| **`Nitrates**               | Competitive inhibition of `NIS`                | Blocks `iodide trapping`, decreasing overall hormone synthesis.                                                               |

_Mnemonic to remember major `NIS` inhibitors:_
**P**lease **P**rotect **T**he **N**eck!

- **P**erchlorate
- **P**ertechnetate
- **T**hiocyanate
- **N**itrates

### Diagnostic Application: `Radioactive Iodine Uptake (`RAIU)

Because of its unique ability to rapidly trap `iodide`, thyroid function and pathology can be evaluated clinically using a `Radioactive iodine uptake` (`RAIU`) scan using isotopes like **123I** or **131I**.

- **Normal `RAIU`:** Approximately 15% of the dose is taken up at 6 hours, and 25% at 24 hours.
- **`Hyperthyroidism`:** Indicated by an abnormally high `RAIU` (>60% at 24 hours). In cases of extreme chronic stimulation like [[Graves Disease|Graves' disease]], the 6-hour uptake may be extremely high while the 24-hour uptake might drop due to rapid turnover.
- *[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]:** Indicated by an abnormally low `RAIU` (<5% at 24 hours).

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
