---
status: pending
tags: []
subject: Anatomy
topic: Male Genitalia
up: 727
---
# Seminal Vesicle

### Gross Anatomy and Location
The seminal vesicles are paired, lobulated, and elongated sac-like glandular structures of the male reproductive system. 
*   **Dimensions & Volume:** In adults, each gland is approximately 5 to 10 cm in length and 3 to 5 cm in diameter, with an average volume of 13 ml. The right seminal vesicle is typically slightly larger than the left. Both glands tend to decrease in size with advancing age.
*   **Position:** They are situated obliquely in the lesser pelvis, lying between the fundus (base) of the urinary bladder anteriorly and the rectum posteriorly. They are directed upwards and laterally.
*   **Termination:** The lower, narrowed end of each seminal vesicle forms a short excretory duct. This duct joins the terminal dilated part (ampulla) of the ductus deferens to form the ejaculatory duct, which subsequently pierces the prostate gland to open into the prostatic urethra.

> [!warning] Diagram Alert
> sagittal and posterior views of the male pelvis showing the posterior surface of the urinary bladder, seminal vesicles, ductus deferens, and the formation of the ejaculatory duct

### Anatomical Relations
The seminal vesicles are intimately associated with several key pelvic structures.

| Aspect | Related Structures |
| :--- | :--- |
| **Anterior** | Base (fundus) of the urinary bladder and the prostate gland |
| **Posterior** | Rectum and the prostato-seminal fascia (Denonvilliers' fascia), which separates them from the rectum |
| **Superior** | Distal part of the ureter and peritoneum (rectovesical pouch) |
| **Medial** | Ampulla of the ductus deferens |
| **Lateral** | Prostatic venous plexus |

### Histology and Microscopic Structure
The wall of the seminal vesicle is composed of three distinct histological layers. A helpful way to remember the layers from inside out is the mnemonic **MMA** (**M**ucosa, **M**uscle, **A**dventitia).

1.  **Mucosa (Innermost):** 
    *   The mucosa is highly folded into a labyrinthine structure, forming numerous intricate crypts and communicating chambers that occupy most of the lumen.
    *   *Lining Epithelium:* It is lined by a pseudostratified columnar (non-ciliated) epithelium consisting of tall principal (columnar or cuboidal) cells and scattered, small, round basal cells.
    *   *Lamina Propria:* The epithelium rests on a loose connective tissue layer rich in elastic fibers and a few smooth muscle cells.
2.  **Muscle Coat (Middle):**
    *   It consists of a thin layer of smooth muscle, which is noticeably thinner than the muscle layer of the ductus deferens.
    *   It is arranged in two layers: an **I**nner **C**ircular and an **O**uter **L**ongitudinal layer (*Mnemonic:* **IC-OL**).
3.  **Adventitia (Outermost):**
    *   Composed of a thin layer of loose connective tissue containing blood vessels, lymphatics, and nerves.

### Functions and Secretions
Despite their name, the seminal vesicles are **not** reservoirs for spermatozoa (except in cases of ejaculatory duct obstruction). Their primary function is to produce and secrete seminal fluid.
*   **Contribution to Ejaculate:** Their secretions contribute at least two-thirds (approx. 60-70%) of the total seminal fluid volume.
*   **Composition:** The fluid is rich in:
    *   *Fructose:* Serves as the primary energy source for spermatozoa motility.
    *   *Prostaglandins:* Help in sperm motility and metabolism.
    *   *Coagulation Proteins:* Aid in the coagulation of semen after ejaculation.
    *   *Lipochrome Pigments:* Impart the characteristic yellowish color to the semen.
*   **Alkalinity:** The secretion is alkaline, which is crucial for neutralizing the acidic environment of the vaginal tract, thereby ensuring sperm survival.
*   **Expulsion:** During ejaculation, the smooth muscle coat contracts via sympathetic stimulation, expelling the secretions into the ejaculatory duct to mix with the sperm.

*Mnemonic for Seminal Vesicle Secretions:*
**F**ructose **P**rovides **C**olored **A**lkaline **S**emen
(**F**ructose, **P**rostaglandins, **C**oagulation proteins / lipo**C**hrome, **A**lkaline, **S**eminal fluid)

### Blood Supply and Lymphatic Drainage
*   **Arterial Supply:** The primary arterial supply is derived from the vesiculo-deferential artery (a branch of the umbilical artery) and the inferior vesical artery (which arises from the [[internal iliac artery]] or the inferior gluteal artery). The middle rectal artery also provides minor contributions.
*   **Venous Drainage:** Blood drains via the vesiculodeferential veins and the vesical venous plexus, eventually emptying into the internal iliac veins.
*   **Lymphatic Drainage:** The lymphatics primarily drain into the internal iliac lymph nodes.

### Innervation
The seminal vesicles receive autonomic innervation from the inferior hypogastric plexus:
*   **Parasympathetic (Preganglionic):** Derived from the pelvic splanchnic nerves (S2-S4).
*   **Sympathetic (Postganglionic):** Derived from T11-L2 spinal segments. Sympathetic stimulation is primarily responsible for the contraction of the smooth muscle layer during emission and ejaculation. 

### Embryological Development
*   **Origin:** The seminal vesicles develop as bilateral outpouchings (diverticula) from the lower (caudal) end of the mesonephric duct (Wolffian duct) during early fetal development.
*   **Associated Anomalies:** Because they share a common embryological origin with the ductus deferens, congenital agenesis (absence) of the seminal vesicles is highly associated with the congenital absence of the ductus deferens.

---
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
