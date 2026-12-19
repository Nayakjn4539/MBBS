---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 132
---

# Ureter Histology

### Histological Architecture of the Ureter

The [[ureter]] is a thick-walled, narrow mucomuscular tube responsible for actively transporting urine from the [[kidney]] to the [[urinary bladder]]. Its wall is classically described as having three distinct histological layers.

> [!warning] Diagram Alert
> transverse section of the ureter showing a star-shaped lumen lined by transitional epithelium, lamina propria, inner longitudinal and outer circular smooth muscle layers, and adventitia

#### 1. Mucosa (Mucous Membrane)
The innermost layer lining the luminal surface of the ureter consists of two components:
*   **[[Transitional epithelium]] (Urothelium)**: The luminal surface is lined by a specialized stratified epithelium that is typically 4 to 5 cell layers thick. The apical cells are often dome-shaped or umbrella-shaped. The epithelium acts as an osmotic barrier, protecting the underlying structures from the acidic pH and corrosive nature of urine.
*   **Lamina propria**: Situated immediately deep to the epithelium, this is a supporting layer of loose [[connective tissue]] rich in elastic fibers.
*   **Luminal Appearance**: In its resting state, the mucosa is thrown into numerous longitudinal folds, giving the lumen a characteristic and highly identifiable star-shaped appearance in a transverse section. These mucosal folds also protect against the reflux of urine when the urinary bladder is full and distended.

#### 2. Muscularis (Muscle Coat)
The middle coat consists of smooth muscle fibers separated by connective tissue. This thick muscular coat is functionally critical for generating [[peristalsis]] to actively squeeze urine downward into the bladder. The muscle arrangement varies depending on the segment of the ureter:
*   **Upper two-thirds**: The smooth muscle is arranged into two distinct layers: an **inner longitudinal layer** and an **outer circular layer**. *(Note: This is the exact reverse of the typical muscular arrangement found in the gastrointestinal tract)*. 
*   **Lower one-third**: As the ureter approaches the bladder, an additional **outer longitudinal layer** is added, making the arrangement inner longitudinal, middle circular, and outer longitudinal.

#### 3. Adventitia
The outermost layer of the ureter is the adventitia. 
*   It is composed of loose fibroelastic connective tissue.
*   This layer blends with the surrounding retroperitoneal connective tissue and embeds the supplying [[blood vessels]], lymphatics, nerves, and scattered [[adipose tissue]] (fat cells).

### Summary of Ureteric Layers

| Layer | Sub-components | Key Histological Features |
| :--- | :--- | :--- |
| **Mucosa** | Transitional epithelium | 4-5 cell layers thick; impermeable barrier. |
| | Lamina propria | Rich in elastic fibers; longitudinally folded giving a star-shaped lumen. |
| **Muscularis** | Inner longitudinal | Smooth muscle bundles. |
| | Outer circular | Present in the upper 2/3 and lower 1/3. |
| | Outer longitudinal | Present only in the lower 1/3 of the ureter. |
| **Adventitia** | Connective tissue | Loose fibroelastic tissue containing vessels, nerves, and fat. |

### Clinical Anatomy & Applied Aspects
*   **Ureteric calculus (Kidney Stone)**: Stones descending from the kidney often become impacted at normal anatomical constrictions of the ureter (e.g., pelviureteric junction, the brim of the pelvis, crossing of the ductus deferens/broad ligament, or its intravesical course). When a stone is impacted or passing, it produces severe, colicky pain radiating from the loin to the groin. It is also frequently associated with [[hematuria]] (blood in urine).
*   **Transitional cell carcinoma**: This is a common primary malignancy of the ureter and other urinary tract structures, arising directly from the malignant transformation of the lining urothelium.

> **Mnemonic for Ureter Muscle Arrangement (Upper 2/3):**
> **"ILOC"**
> **I**nner **L**ongitudinal, **O**uter **C**ircular. *(Remember, it's the reverse of the GI tract's Inner Circular, Outer Longitudinal!)*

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
